# Day 07: Confirm email delivery

Lesson date: 29 March 2026. Allow about 30–60 minutes.

[Previous](day-06.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-08.md)

## Why this matters

An unconfirmed subscription silently breaks the human response path even if upstream resources are healthy.

## Steps

1. Open the AWS subscription confirmation email and confirm it.
2. In SNS → Subscriptions, check that the status is confirmed.
3. Copy the TopicArn from the stack output, and replace TOPIC_ARN below:

```sh
aws sns publish --topic-arn TOPIC_ARN --subject "MonKey delivery test" --message "Synthetic lab notification" --region ap-south-1 --profile lab
```

4. Check spam/quarantine if it does not arrive. Complete [the checklist](email-checklist.md).

## Checkpoint

The direct SNS test reaches your inbox. Do not claim the complete security pipeline works until a GuardDuty finding also arrives.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
