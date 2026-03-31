# Day 09: Filter findings by severity

Lesson date: 31 March 2026. Allow about 30–60 minutes.

[Previous](day-08.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-10.md)

## Why this matters

Filtering reduces noise but creates a visibility tradeoff. Production thresholds should reflect your investigation capacity and risk model.

## Steps

1. Read the numeric severity filter in `events/pattern.json` (threshold 4).
2. Test it against the local fixture without generating a threat:

```sh
aws events test-event-pattern --event-pattern file://events/pattern.json --event file://events/guardduty-sample.json --region ap-south-1 --profile lab
```

3. Make a temporary copy of the event outside Git and set severity to 2. The pattern should not match.
4. Boundaries: 1–3.9 low; 4–6.9 medium; 7–8.9 high; 9–10 critical.
5. To change the deployed threshold, redeploy with `--minimum-severity 7`, preserving
   the stack name, email, Region, and detector choice. Change it back to 4 for this lab.

## Checkpoint

The severity-5 fixture matches and severity 2 does not. Explain that low findings are filtered out, not proven harmless.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
