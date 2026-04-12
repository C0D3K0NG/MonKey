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

## Start here

1. Follow [Day 1](docs/day-01.md) through [Day 10](docs/day-10.md) for the beginner path.
2. Continue with [Day 11](docs/day-11.md) through [Day 21](docs/day-21.md) for the intermediate path.
3. Complete [cleanup](docs/day-20.md) when finished. AWS resources can incur charges.

Use Python 3.13+, AWS CLI v2, an AWS sandbox account, and one AWS Region.
No EC2 instance, NAT gateway, real attack, or paid third-party tool is needed.
Examples use `ap-south-1`; check service availability and pricing for your Region.
Commands work in PowerShell and bash unless a section explicitly says otherwise.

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

## 21-day roadmap

| Day | Lesson date | Section |
| --- | --- | --- |
| 01 | 23 Mar 2026 | [Project scope and architecture](docs/day-01.md) |
| 02 | 24 Mar 2026 | [Account and workstation setup](docs/day-02.md) |
| 03 | 25 Mar 2026 | [Budget and cost controls](docs/day-03.md) |
| 04 | 26 Mar 2026 | [IAM and permission boundaries](docs/day-04.md) |
| 05 | 27 Mar 2026 | [GuardDuty detector inventory](docs/day-05.md) |
| 06 | 28 Mar 2026 | [Deploy the beginner alert pipeline](docs/day-06.md) |
| 07 | 29 Mar 2026 | [Confirm email delivery](docs/day-07.md) |
| 08 | 30 Mar 2026 | [Generate sample findings](docs/day-08.md) |
| 09 | 31 Mar 2026 | [Filter findings by severity](docs/day-09.md) |
| 10 | 01 Apr 2026 | [Record the first investigation](docs/day-10.md) |
| 11 | 02 Apr 2026 | [Format findings with Python](docs/day-11.md) |
| 12 | 03 Apr 2026 | [Deploy the intermediate pipeline](docs/day-12.md) |
| 13 | 04 Apr 2026 | [Archive findings in private S3](docs/day-13.md) |
| 14 | 05 Apr 2026 | [Run local behavioral tests](docs/day-14.md) |
| 15 | 06 Apr 2026 | [Automate checks with GitHub Actions](docs/day-15.md) |
| 16 | 07 Apr 2026 | [Investigate with CloudTrail](docs/day-16.md) |
| 17 | 08 Apr 2026 | [Handle failures and retries](docs/day-17.md) |
| 18 | 09 Apr 2026 | [Troubleshoot the full pipeline](docs/day-18.md) |
| 19 | 10 Apr 2026 | [Review security and limitations](docs/day-19.md) |
| 20 | 11 Apr 2026 | [Clean up AWS resources](docs/day-20.md) |
| 21 | 12 Apr 2026 | [Publish the portfolio walkthrough](docs/day-21.md) |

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
