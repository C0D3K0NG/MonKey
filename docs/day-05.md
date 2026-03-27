# Day 05: GuardDuty detector inventory

Lesson date: 27 March 2026. Allow about 30–60 minutes.

[Previous](day-04.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-06.md)

## Why this matters

GuardDuty is regional. An existing enabled detector supplies findings to the same
regional event bus without being owned by this CloudFormation stack.

## Steps

1. Run the inventory script:

```sh
python scripts/detector.py --region ap-south-1 --profile lab
```

2. If a detector already exists, confirm it is enabled and record its ID privately.
3. If none exists, record `--create-detector true` for the deployment command.
4. For an organization-managed detector, coordinate with its owner. Do not change it.
5. Review enabled protection plans and trial/usage information in the GuardDuty console.

## Checkpoint

You know the detector ID, its status, Region, and whether the lab stack will own it. There is at most one detector per account per Region.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
