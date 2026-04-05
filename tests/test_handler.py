import copy
import json
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from handler import archive_key, format_alert, lambda_handler, normalize

class HandlerTests(unittest.TestCase):
    def setUp(self):
        self.event = json.loads((ROOT / 'events' / 'guardduty-sample.json').read_text())
        self.clients = {'s3': Mock(), 'sns': Mock()}
        self.env = patch.dict(os.environ, {'MINIMUM_SEVERITY':'4','ARCHIVE_BUCKET':'lab-private','TOPIC_ARN':'arn:aws:sns:ap-south-1:123456789012:lab'})
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_severity_boundaries(self):
        for severity, label in [(0,'LOW'),(3.9,'LOW'),(4,'MEDIUM'),(6.9,'MEDIUM'),(7,'HIGH'),(8.9,'HIGH'),(9,'CRITICAL'),(10,'CRITICAL')]:
            with self.subTest(severity=severity):
                self.event['detail']['severity'] = severity
                self.assertEqual(normalize(self.event)['label'], label)

    def test_invalid_events_do_not_call_aws(self):
        invalid = [None, {}, {**self.event, 'source':'other'}, {**self.event, 'detail':None},
                   {**self.event, 'id':''}, {**self.event, 'detail-type':'other'},
                   {**self.event, 'detail':{**self.event['detail'], 'service':None}}]
        for severity in [True, '7', -1, 11, float('nan'), float('inf'), None]:
            event = copy.deepcopy(self.event)
            event['detail']['severity'] = severity
            invalid.append(event)
        for event in invalid:
            with self.subTest(event=event):
                with self.assertRaises(ValueError):
                    lambda_handler(event, None, clients=self.clients)
        self.clients['s3'].put_object.assert_not_called()
        self.clients['sns'].publish.assert_not_called()

    def test_filtered_event_has_no_side_effects(self):
        self.event['detail']['severity'] = 2
        self.assertEqual(lambda_handler(self.event, None, clients=self.clients), {'status':'filtered'})
        self.clients['s3'].put_object.assert_not_called()
        self.clients['sns'].publish.assert_not_called()

    def test_archive_precedes_publish(self):
        calls = Mock()
        calls.attach_mock(self.clients['s3'], 's3')
        calls.attach_mock(self.clients['sns'], 'sns')
        result = lambda_handler(self.event, None, clients=self.clients)
        self.assertEqual(result['status'], 'processed')
        self.assertEqual([c[0] for c in calls.mock_calls], ['s3.put_object', 'sns.publish'])
        stored = self.clients['s3'].put_object.call_args.kwargs
        self.assertEqual(json.loads(stored['Body']), self.event)
        self.assertEqual(stored['ServerSideEncryption'], 'AES256')
        self.assertTrue(stored['Key'].startswith('findings/'))
        self.assertIn('[SAMPLE]', self.clients['sns'].publish.call_args.kwargs['Subject'])

    def test_archive_failure_prevents_email(self):
        self.clients['s3'].put_object.side_effect = RuntimeError('storage denied')
        with self.assertRaises(RuntimeError):
            lambda_handler(self.event, None, clients=self.clients)
        self.clients['sns'].publish.assert_not_called()

    def test_publish_failure_propagates_for_retry(self):
        self.clients['sns'].publish.side_effect = RuntimeError('delivery denied')
        with self.assertRaises(RuntimeError):
            lambda_handler(self.event, None, clients=self.clients)
        self.clients['s3'].put_object.assert_called_once()

    def test_archive_key_safe_and_deterministic(self):
        self.assertEqual(archive_key('../same'), archive_key('../same'))
        self.assertNotEqual(archive_key('a'), archive_key('b'))
        self.assertNotIn('..', archive_key('../same'))

    def test_subject_strips_controls_and_truncates(self):
        self.event['detail']['type'] = 'x\n\r\t' * 100
        subject, body = format_alert(normalize(self.event))
        self.assertLessEqual(len(subject), 100)
        self.assertTrue(subject.isprintable())
        self.assertIn('Human review', body)

    def test_account_mismatch_rejected(self):
        self.event['detail']['accountId'] = '000000000000'
        with self.assertRaises(ValueError):
            normalize(self.event)

    def test_invalid_configuration_fails(self):
        with patch.dict(os.environ, {'MINIMUM_SEVERITY':'nan'}):
            with self.assertRaises(ValueError):
                lambda_handler(self.event, None, clients=self.clients)

if __name__ == '__main__':
    unittest.main()
