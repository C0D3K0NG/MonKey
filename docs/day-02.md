# Day 02: Account and workstation setup

Lesson date: 24 March 2026. Allow about 30–60 minutes.

[Previous](day-01.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-03.md)

## Why this matters

Authentication establishes who you are; authorization controls what you can do.
Never use the root account for the lab or commit credential files.

## Steps

1. Enable MFA for the root user. Use IAM Identity Center/temporary credentials for daily work.
2. Install Git, Python 3.13+, and AWS CLI v2 from their official sites.
3. Run `aws configure sso --profile lab`, select your sandbox role, then log in.
4. Confirm the account is your sandbox before continuing:

```sh
python --version
aws --version
aws sso login --profile lab
aws sts get-caller-identity --profile lab --region ap-south-1
```

5. Do not paste the identity output or credentials into GitHub. If you use another
   temporary-credential method, replace the profile consistently in every command.

## Checkpoint

The CLI resolves to the intended sandbox account. You can explain why temporary credentials are preferable to a long-lived access key.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
