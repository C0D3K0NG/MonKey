# Troubleshooting

Work from the source toward the destination; verify account and Region first.

| Symptom | Check | Next step |
| --- | --- | --- |
| ExpiredToken / AccessDenied | Identity, session, approved permissions | Refresh SSO; review exact denied action with administrator |
| Detector already exists | Day 5 inventory | Use the existing enabled detector; do not delete it |
| No GuardDuty events | Detector enabled; samples generated in same Region | Inspect findings and their severity |
| No rule match | Rule state and numeric threshold | Use test-event-pattern with the fixture |
| Beginner match but no email | SNS subscription and topic policy | Confirm subscription; direct SNS test |
| Intermediate invocation denied | Lambda resource policy SourceArn | Compare with the rule ARN |
| Lambda errors | CloudWatch function logs | Inspect exception without publishing raw findings |
| S3 AccessDenied | Role scope, bucket policy, organization policies | Verify the findings prefix and explicit denies |
| Publish AccessDenied | Topic ARN and execution-role policy | Compare stack outputs to function environment |
| Queue backlog | Delivery vs processing failure format | Correct the cause before replay |
| Duplicate email | At-least-once delivery or finding updates | Compare event IDs; no deduplication is promised |
| Stack deletion leaves bucket | Retain policy | Follow Day 20; archive cleanup is manual |

CloudFormation's Events tab usually contains the first useful resource-level
error. Do not fix permission failures by making a bucket public or opening
wildcard access. Keep evidence private and redact before asking for help.
