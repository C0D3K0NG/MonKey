# Permission model

The deployment identity and Lambda execution role are different identities.

| Principal | Needs | Scope |
| --- | --- | --- |
| Lab operator / CloudFormation execution | Create/update/delete stack resources and pass the Lambda role | Sandbox and approved resource paths |
| EventBridge (beginner) | SNS Publish | Dedicated lab topic; AWS-documented service-principal policy |
| EventBridge (intermediate) | Lambda invoke | Function permission restricted to this rule ARN |
| EventBridge failure delivery | SQS SendMessage | Queue policy restricted to this rule ARN |
| Lambda | SNS Publish | Lab topic only |
| Lambda | S3 PutObject | `findings/*` in lab bucket only |
| Lambda | Logs CreateLogStream / PutLogEvents | Lab function log group only |
| Lambda failure destination | SQS SendMessage | Lab queue only |

Deployment is privileged because the stack creates IAM roles. Ask your sandbox
administrator for an approved deployment role; no universal administrator policy
is supplied. A role that can create/pass arbitrary roles can escalate privileges.
Use an organization-approved permissions boundary if your account requires one;
the templates must be adapted with that boundary ARN before deployment.

The stack may create GuardDuty's service-linked role on first enablement. Existing
organization-managed detectors should be reused and never disabled by this lab.
