"""Normalize, archive, and notify on a GuardDuty finding. No automatic remediation."""
import hashlib
import json
import math
import os


def normalize(event):
    if not isinstance(event, dict) or event.get('source') != 'aws.guardduty' or event.get('detail-type') != 'GuardDuty Finding':
        raise ValueError('Expected a GuardDuty Finding EventBridge event')
    detail = event.get('detail')
    if not isinstance(detail, dict):
        raise ValueError('Missing finding detail')
    severity = detail.get('severity')
    if isinstance(severity, bool) or not isinstance(severity, (int, float)) or not math.isfinite(severity) or not 0 <= severity <= 10:
        raise ValueError('Severity must be a finite number from 0 to 10')
    required = {'event_id': event.get('id'), 'finding_id': detail.get('id'),
                'account': event.get('account'), 'region': event.get('region'),
                'type': detail.get('type')}
    if any(not isinstance(value, str) or not value.strip() for value in required.values()):
        raise ValueError('Missing or invalid event identity fields')
    if detail.get('accountId') not in (None, required['account']) or detail.get('region') not in (None, required['region']):
        raise ValueError('Finding account/region does not match its envelope')
    label = 'CRITICAL' if severity >= 9 else 'HIGH' if severity >= 7 else 'MEDIUM' if severity >= 4 else 'LOW'
    service = detail.get('service', {})
    if not isinstance(service, dict) or not isinstance(service.get('additionalInfo', {}), dict):
        raise ValueError('Invalid finding service metadata')
    sample = service.get('additionalInfo', {}).get('sample', False) is True
    return {**required, 'severity': severity, 'label': label, 'sample': sample,
            'title': str(detail.get('title', 'Untitled finding')),
            'description': str(detail.get('description', 'No description supplied')),
            'resource': detail.get('resource', {}),
            'updated_at': detail.get('updatedAt', event.get('time', 'unknown'))}


def format_alert(finding):
    prefix = '[SAMPLE] ' if finding['sample'] else ''
    # SNS subjects must be short and contain no line breaks/control characters.
    raw_subject = f"{prefix}MonKey {finding['label']}: {finding['type']}"
    subject = ''.join(c for c in raw_subject if c.isprintable())[:100]
    message = '\n'.join([
        f"Sample finding: {finding['sample']}",
        f"Severity: {finding['severity']} ({finding['label']})",
        f"Account: {finding['account']}", f"Region: {finding['region']}",
        f"Finding: {finding['finding_id']}", f"Event: {finding['event_id']}",
        f"Updated: {finding['updated_at']}", f"Title: {finding['title']}",
        f"Description: {finding['description'][:2000]}",
        'Resource: ' + json.dumps(finding['resource'], sort_keys=True)[:2000],
        '', 'Investigation: open GuardDuty in the stated account/Region and locate this finding.',
        'Confirm the resource owner and authorized activity; correlate CloudTrail evidence.',
        'Use docs/incident-template.md. Human review is required before containment.',
    ])
    return subject, message


def archive_key(event_id):
    # Hashing prevents untrusted event identifiers from controlling the S3 prefix.
    digest = hashlib.sha256(event_id.encode('utf-8')).hexdigest()
    return f'findings/{digest}.json'


def lambda_handler(event, context, *, clients=None):
    finding = normalize(event)
    threshold = float(os.environ.get('MINIMUM_SEVERITY', '4'))
    if not math.isfinite(threshold) or not 0 <= threshold <= 10:
        raise ValueError('Invalid MINIMUM_SEVERITY configuration')
    if finding['severity'] < threshold:
        return {'status': 'filtered'}
    if clients is None:
        import boto3  # Provided by the managed Lambda runtime; local replay needs no SDK.
        clients = {'s3': boto3.client('s3'), 'sns': boto3.client('sns')}
    bucket, topic = os.environ['ARCHIVE_BUCKET'], os.environ['TOPIC_ARN']
    key = archive_key(finding['event_id'])
    clients['s3'].put_object(Bucket=bucket, Key=key,
        Body=json.dumps(event, sort_keys=True).encode('utf-8'),
        ContentType='application/json', ServerSideEncryption='AES256')
    subject, message = format_alert(finding)
    # Archive first: a failed publish retries; duplicate emails remain possible.
    clients['sns'].publish(TopicArn=topic, Subject=subject, Message=message)
    print(json.dumps({'status': 'processed', 'event_id': finding['event_id'], 'severity': finding['severity']}))
    return {'status': 'processed', 'archive_key': key}
