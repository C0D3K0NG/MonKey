# Day 06: Deploy the beginner alert pipeline

Lesson date: 28 March 2026. Allow about 30–60 minutes.

[Previous](day-05.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-07.md)

## Why this matters

Infrastructure as code makes resources and permissions reviewable and repeatable. The default does not take ownership of an existing detector.

## Steps

1. Open `infra/beginner.json`. Review resources, conditions, and permissions.
2. Confirm your Region, budget, identity, and detector choice from Days 2–5.
3. Preview the change set (append `--create-detector true` only if Day 5 says so):

```sh
python scripts/deploy.py --stage beginner --region ap-south-1 --profile lab --email YOUR_EMAIL --preview
```

4. Review it in CloudFormation → Change sets. Expect the SNS topic, subscription,
   rule, topic policy, and optionally a new detector.
5. Run the same command without `--preview` to deploy. This creates billable resources.
6. Keep `CreateDetector`, stack name, and Region unchanged on later upgrades.

## Checkpoint

CloudFormation reports CREATE_COMPLETE and outputs the topic ARN and rule name. Investigate a failed stack using its Events tab before retrying.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
