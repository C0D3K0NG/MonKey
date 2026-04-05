# Day 14: Run local behavioral tests

Lesson date: 05 April 2026. Allow about 30–60 minutes.

[Previous](day-13.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-15.md)

## Why this matters

Mock clients let you test important failure behavior without creating resources or sending emails.

## Steps

1. Run the local suite:

```sh
python -m unittest discover -s tests -v
```

2. Review the boundary tests for severity 4, 7, and 9, malformed events, and account mismatches.
3. Review failure tests: S3 failure must stop email; SNS failure must propagate for retry.
4. Check that the generated inline function equals the canonical Python source.
5. Explain which checks still require AWS: actual permissions, event delivery, email, and billing.

## Checkpoint

All local tests pass without AWS access or boto3. Tests assert behavior and failure paths; cloud delivery remains an integration check.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
