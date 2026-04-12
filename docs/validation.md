# Validation

## Local checks

```sh
python -m unittest discover -s tests -v
python scripts/replay.py events/guardduty-sample.json
python scripts/build.py
python -m pip install -r requirements-dev.txt
cfn-lint infra/beginner.json build/intermediate.json
```

The unit suite covers severity boundaries, invalid input, account consistency,
filtering without side effects, archive-before-publish behavior, failure
propagation, safe S3 keys, subject formatting, template continuity, archive
controls, failure destinations, and runtime role scope.

The template renderer inserts `src/handler.py` as CloudFormation inline code;
there is one canonical function source. The checked-in source template is not
directly deployable. Generated build files are ignored by Git.

## AWS integration checks (operator must perform)

- [ ] Approved identity, detector ownership, and cost review completed.
- [ ] Beginner stack reaches CREATE_COMPLETE.
- [ ] Subscription confirmed; direct SNS test delivered.
- [ ] Matching GuardDuty sample delivered through EventBridge.
- [ ] Intermediate upgrade reaches UPDATE_COMPLETE.
- [ ] Formatted sample email, private S3 object, and processor log observed.
- [ ] Optional invalid-event exercise confirms failure handling.
- [ ] Cleanup verified, including retained bucket and detector ownership.

Local test success and template linting do not establish these AWS outcomes.
This repository was prepared without deploying into an AWS account.
