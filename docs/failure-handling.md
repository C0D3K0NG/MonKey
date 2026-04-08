# Failure handling and delivery semantics

Two independent stages can fail:

1. **EventBridge cannot deliver to Lambda.** Its target policy retries delivery
   (up to two retries within one hour here); exhausted events go to the SQS DLQ.
2. **Lambda accepts the event but processing fails.** Async invocation allows one
   additional attempt within one hour here; the failure destination sends an
   invocation record to the same queue. This body differs from an EventBridge DLQ event.

CloudWatch alarms notify the lab topic on Lambda errors and visible queue backlog.
Alarms send notifications on state changes, not once per failed event. An error
alarm does not necessarily mean an event has exhausted all retries.

Queue messages expire after four days. Inspect promptly. For a processing failure,
extract `requestPayload` from the destination record; for an EventBridge delivery
failure, inspect the original event and message attributes. Never blindly replay
an SQS envelope into the function as though it were a GuardDuty event.

The function archives first and publishes second. A publish failure preserves
the archive and retries, but duplicate notifications can occur. SNS success means
SNS accepted a message; it does not prove a human read the email. This lab has no
exactly-once guarantee, permanent deduplication, or automatic remediation.

Safe optional sandbox exercise: invoke the function asynchronously with `{"source":"invalid"}`
using the Lambda console Test feature configured for async invocation via CLI:

```sh
aws lambda invoke --function-name FUNCTION_NAME --invocation-type Event --payload fileb://events/invalid.json --region ap-south-1 --profile lab build/invoke-result.json
```

`events/invalid.json` is a deliberately malformed test. Expect Lambda errors,
then a failure destination record after retries. Investigate the queue privately;
do not delete its messages until you have recorded the outcome. No IAM policy
changes or public resources are required for this exercise.
