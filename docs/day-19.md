# Day 19: Review security and limitations

Lesson date: 10 April 2026. Allow about 30–60 minutes.

[Previous](day-18.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-20.md)

## Why this matters

Security includes understanding what a system does not cover. Honest limitations help reviewers assess whether it fits their environment.

## Steps

1. Complete the checklist in `SECURITY.md` against your deployed resources.
2. Inspect the Lambda role policy and explain each allowed action.
3. Confirm the S3 encryption, public-access settings, TLS policy, and expiration.
4. Review who receives email and can read the queue, archive, and logs.
5. Record one improvement for a production implementation, such as stronger evidence retention or durable deduplication.

## Checkpoint

Each checklist item has an observation or an explicit outstanding action. You can describe at least three limits of this lab.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
