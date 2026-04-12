# Portfolio walkthrough

Use this outline after performing your own AWS verification.

## Problem and approach

Explain how a GuardDuty finding becomes an email that a person can investigate.
Show the beginner architecture, then the intermediate changes and their purpose.

## Demonstration checklist

1. Describe account setup, budget, and detector ownership without revealing identifiers.
2. Show a synthetic finding, rule threshold, formatted notification, and private archive object.
3. Walk through one incident worksheet, clearly marked as a sample exercise.
4. Run local tests and show the observed CI result.
5. Explain failure routing, retries, and possible duplicate notifications.
6. Show the security review and cleanup outcome.

Keep account IDs, real finding bodies, personal email, source IP addresses,
confirmation URLs, and credentials out of public screenshots.

## Resume wording (after you deploy and verify it)

“Built an AWS security monitoring lab using GuardDuty, EventBridge, Lambda, SNS,
and private S3 storage; provisioned infrastructure with CloudFormation and tested
event validation, severity filtering, and failure handling.”

Describe results you actually measured. Do not invent incident counts, detection
accuracy, latency improvements, or AWS deployment success from local tests alone.

## Extension ideas

- Add durable deduplication with a carefully designed DynamoDB state machine.
- Add an approved long-term CloudTrail logging strategy and query workflow.
- Add multi-account governance after mastering the single-account version.
- Add reviewed incident-response approvals before any containment automation.
