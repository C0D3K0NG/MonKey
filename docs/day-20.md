# Day 20: Clean up AWS resources

Lesson date: 11 April 2026. Allow about 30–60 minutes.

[Previous](day-19.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-21.md)

## Why this matters

A cloud project is complete only when its lifecycle is understood, including the resources that survive stack deletion.

## Steps

1. Read [cleanup](cleanup.md) completely before executing any deletion.
2. Confirm the account, Region, stack name, bucket name, and detector ownership.
3. Export the evidence you need, delete the stack, and clean up the retained lab bucket.
4. Check for remaining manually created resources and later billing entries.
5. Mark each resource as deleted, retained intentionally, or owned by someone else.

## Checkpoint

The lab stack is deleted, its retained bucket is handled explicitly, and shared detectors have not been altered.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
