# Day 01: Project scope and architecture

Lesson date: 23 March 2026. Allow about 30–60 minutes.

[Roadmap](../README.md#21-day-roadmap) | [Next](day-02.md)

## Why this matters

Monitoring is useful only when someone can understand and act on its output.
This project builds that complete feedback loop with managed AWS services.

## Steps

1. Read the architecture diagram in the README.
2. Identify the source (GuardDuty), router (EventBridge), and destination (SNS).
3. Choose a dedicated sandbox account and one Region. Record the Region privately.
4. Write a goal: “Receive and explain a sample AWS security finding by email.”
5. Create a private evidence folder outside this repository for screenshots.

## Checkpoint

Explain what each of the three beginner services does. You should also be able
to explain why a security finding is a lead for investigation rather than a
complete incident verdict. No AWS resources need to exist yet.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
