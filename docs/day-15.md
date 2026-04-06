# Day 15: Automate checks with GitHub Actions

Lesson date: 06 April 2026. Allow about 30–60 minutes.

[Previous](day-14.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-16.md)

## Why this matters

CI makes review repeatable and catches errors before they become cloud changes. Deployment authorization belongs in a separate, reviewed process.

## Steps

1. Open `.github/workflows/checks.yml` and identify each check.
2. Confirm the workflow grants read-only contents permission and receives no AWS secrets.
3. Reproduce the infrastructure check locally:

```sh
python -m pip install -r requirements-dev.txt
python scripts/build.py
cfn-lint infra/beginner.json build/intermediate.json
```

4. After a push, open GitHub → Actions → Project checks and review the logs.
5. Do not add AWS keys to make CI pass; this workflow intentionally performs no deployment.

## Checkpoint

Local linting passes and GitHub can run tests without cloud credentials. An Actions result is evidence only after you observe its actual status.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
