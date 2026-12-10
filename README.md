# MonKey — AWS Security Monitoring Lab

A beginner-to-intermediate cybersecurity project: detect, route, investigate,
and archive AWS security findings. Start with an email alert, then add Python,
private storage, failure handling, and repeatable infrastructure.

```mermaid
flowchart LR
    G[Amazon GuardDuty] --> E[EventBridge severity filter]
    E -->|Beginner| S[SNS email]
    E -->|Intermediate| L[Python Lambda]
    L --> S
    L --> B[Private S3 archive]
    E -. delivery failure .-> Q[SQS dead-letter queue]
    L -. processing failure .-> Q
    L --> C[CloudWatch logs and error alarm]
    C --> S
```


## Quick start (final repository)

Local checks need no AWS credentials or Python packages:

```sh
python -m unittest discover -s tests -v
python scripts/replay.py events/guardduty-sample.json
python scripts/build.py
```

After account setup, budget review, and detector inventory (Days 2–5):

```sh
aws sso login --profile lab
python scripts/deploy.py --stage beginner --region ap-south-1 --profile lab --email YOUR_EMAIL
```

The default reuses an existing regional GuardDuty detector. If Day 5 confirms
there is no detector, add `--create-detector true`. Record that choice and use
the same value for **every** later deployment of this stack. Confirm the SNS
subscription using the email AWS sends, then follow Day 8 to generate findings.

Upgrade the **same stack**, preserving the detector choice:

```sh
python scripts/deploy.py --stage intermediate --region ap-south-1 --profile lab --email YOUR_EMAIL
```

Append `--create-detector true` above if you used it for the beginner stack.
Never change that option casually: it changes resource ownership/lifecycle.
Deployments require IAM resource creation permissions and explicitly acknowledge
`CAPABILITY_IAM`. Review the templates before running them.

## What is included

- CloudFormation templates for two stages; the upgrade keeps the topic and rule.
- A Python Lambda that validates findings, archives JSON, and formats email alerts.
- Synthetic events, local replay, unit tests, infrastructure checks, and CI.
- 21 practical lessons, an incident worksheet, troubleshooting, and cleanup.

## Validation status and limits

Local tests and template linting are reproducible; see [validation](docs/validation.md).
An AWS deployment and real email delivery must be verified in your own account.
Sample findings exercise routing and processing; they do not demonstrate detection
of an actual intrusion. No AWS execution or screenshots are claimed by this repository.
There is no automatic containment or remediation.

Events can be delivered more than once. S3 keys are deterministic per event ID,
but duplicate email delivery is possible. Failed events can contain sensitive
metadata; restrict access to the archive, queue, logs, and subscription inbox.


## Repository history

This project was assembled retrospectively. The lesson commit author and committer
dates follow the requested 23 March–12 April 2026 lesson calendar, at noon IST.
Those dates describe the chosen learning sequence, not evidence of work or AWS
execution on those days. The GitHub push occurred when the repository was uploaded.

## AWS references

- [GuardDuty getting started](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_settingup.html)
- [Generate sample findings](https://docs.aws.amazon.com/guardduty/latest/ug/sample_findings.html)
- [EventBridge integration](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings_eventbridge.html)
- [Severity levels](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings-severity.html)
- [GuardDuty pricing](https://aws.amazon.com/guardduty/pricing/)
