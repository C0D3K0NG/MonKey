# Day 12: Deploy the intermediate pipeline

Lesson date: 03 April 2026. Allow about 30–60 minutes.

[Previous](day-11.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-13.md)

## Why this matters

A serverless processor adds validation and context while avoiding server management. The function has resource-specific permissions rather than a broad managed access policy.

## Steps

1. Run `python scripts/build.py`; review `build/intermediate.json`.
2. Compare it with `infra/beginner.json`: the rule now invokes Lambda, which archives then sends email.
3. Preview the upgrade using the same stack name, Region, and detector ownership as Day 6:

```sh
python scripts/deploy.py --stage intermediate --region ap-south-1 --profile lab --email YOUR_EMAIL --preview
```

4. Append `--create-detector true` if that was your original choice. Review the change
   set, especially IAM, S3 retention, Lambda, and the replacement rule target.
5. Deploy by removing `--preview`. Do not deploy `intermediate.template.json` directly;
   its function code is a build placeholder.
6. Confirm the stack outputs and regenerate sample findings. The subject should now be formatted.

## Checkpoint

The same topic and rule remain in place, and Lambda processes a sample into a formatted email. CloudWatch logs show a processed event without dumping the raw finding.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
