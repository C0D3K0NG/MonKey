# Day 17: Handle failures and retries

Lesson date: 08 April 2026. Allow about 30–60 minutes.

[Previous](day-16.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-18.md)

## Why this matters

Retries improve delivery, but they also create duplicate processing. Durable failure records make investigation possible when retries are exhausted.

## Steps

1. Read [failure handling](failure-handling.md), including the two different queue message formats.
2. Verify the function's async failure destination and EventBridge target DLQ in AWS.
3. Inspect the CloudWatch alarms and SQS retention settings.
4. Optionally run the documented invalid-event exercise in your sandbox.
5. If you run it, observe errors, retries, and the queue message. Treat these as expected lab failures.

## Checkpoint

You can explain why a successful EventBridge delivery can still lead to a failed Lambda invocation and how each failure becomes visible.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
