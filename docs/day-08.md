# Day 08: Generate sample findings

Lesson date: 30 March 2026. Allow about 30–60 minutes.

[Previous](day-07.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-09.md)

## Why this matters

Sample findings safely exercise integrations. GuardDuty detection effectiveness requires a separate, authorized validation exercise.

## Steps

1. In the GuardDuty console, choose Settings → Generate sample findings.
   This produces synthetic findings; it does not launch an attack.
2. Alternatively, copy the detector ID from Day 5 and run:

```sh
aws guardduty create-sample-findings --detector-id DETECTOR_ID --region ap-south-1 --profile lab
```

3. Allow time for delivery; inspect the finding's severity and the rule threshold.
4. Compare the delivered JSON with `events/guardduty-sample.json`. The fixture is
   fictional and abbreviated; AWS sample findings contain additional fields.
5. Save a redacted screenshot privately. Do not publish real account IDs or IP addresses.

## Checkpoint

At least one sample at or above the threshold reaches the confirmed email address. Save its timestamp and type in your lab journal.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
