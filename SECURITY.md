# Security scope and reporting

This repository is an educational monitoring lab for an AWS account you control.
It contains synthetic fixtures, not credentials or evidence of a real attack.
Do not submit secrets, customer data, full finding exports, or account details
in public issues. If a secret was exposed, revoke it before discussing the issue.

## Review checklist

- [ ] MFA enabled and temporary operator credentials used.
- [ ] One approved sandbox account/Region; budget and usage reviewed.
- [ ] Existing organization security controls preserved.
- [ ] Detector ownership recorded and unchanged across stack updates.
- [ ] Runtime permissions scoped to lab resources; no administrator execution role.
- [ ] S3 public access blocked, encryption and TLS enforced.
- [ ] SNS recipients authorized to receive finding metadata.
- [ ] Logs, queue, and archive access restricted; retention reviewed.
- [ ] Synthetic findings clearly labeled and real evidence redacted.
- [ ] Retry semantics and duplicate email risk understood.
- [ ] Retained bucket cleanup scheduled by the operator.

## Limits

This is not a complete SOC, immutable evidence vault, compliance certification,
or guarantee of detection/response. No automated resource isolation, credential
revocation, or other containment is included. Human review is required.
The runtime-provided boto3 SDK is used for inline CloudFormation simplicity;
production deployments should review dependency pinning and release practices.
GitHub workflow actions use major release tags; consider full SHA pinning as part
of a production supply-chain policy.
