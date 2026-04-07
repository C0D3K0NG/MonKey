# Day 16: Investigate with CloudTrail

Lesson date: 07 April 2026. Allow about 30–60 minutes.

[Previous](day-15.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-17.md)

## Why this matters

An alert is a starting point. Correlation helps distinguish an authorized change from suspicious behavior, but every source has coverage limits.

## Steps

1. Read [the correlation guide](cloudtrail-investigation.md).
2. Open CloudTrail Event history in your lab Region.
3. Find a harmless lab management operation, such as CreateStack or UpdateStack.
4. Record its timestamp, identity type, and outcome privately.
5. Explain why your synthetic finding may have no matching attack event.

## Checkpoint

You distinguish management-event history from data-plane and network telemetry, and record missing evidence honestly.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
