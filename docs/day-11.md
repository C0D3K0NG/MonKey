# Day 11: Format findings with Python

Lesson date: 02 April 2026. Allow about 30–60 minutes.

[Previous](day-10.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-12.md)

## Why this matters

Separating pure parsing from cloud side effects makes the code easier to test and lets you learn event processing without deploying first.

## Steps

1. Read `src/handler.py`: normalization, formatting, then AWS side effects.
2. Run the local preview (no AWS calls):

```sh
python scripts/replay.py events/guardduty-sample.json
```

3. Identify the finding ID, severity, sample marker, and affected instance.
4. Explain why metadata is logged sparingly and the raw event is stored privately.
5. Note that archiving the same event again overwrites the same S3 key; email is not deduplicated.

## Checkpoint

The subject begins with [SAMPLE], and the body includes investigation guidance. No AWS credentials or external packages are required for replay.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
