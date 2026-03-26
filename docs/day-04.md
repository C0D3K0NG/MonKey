# Day 04: IAM and permission boundaries

Lesson date: 26 March 2026. Allow about 30–60 minutes.

[Previous](day-03.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-05.md)

## Why this matters

Least privilege reduces the damage a component can cause if it is misused or compromised.

## Steps

1. Read [the permission model](permissions.md).
2. Identify the deployment role versus the Lambda execution role.
3. Obtain the approved sandbox deployment permissions. Avoid attaching AdministratorAccess just to bypass an error.
4. Explain why the Lambda invoke and SQS failure policies use a rule-specific `aws:SourceArn`.
   The beginner SNS policy follows AWS's documented EventBridge service-principal
   pattern on a dedicated topic; it does not claim a rule-specific restriction.

## Checkpoint

You can name each principal and the resource it can access. You understand that CAPABILITY_IAM acknowledges role creation, rather than granting permissions.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
