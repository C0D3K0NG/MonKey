# Archive design

Lambda writes raw EventBridge events to `findings/<sha256(event-id)>.json`.
Re-delivery of the same event overwrites the same key. A finding update with a new
event ID produces a new object. This is not an immutable forensic evidence store.

The bucket enforces public-access blocking, bucket-owner ownership, encryption
at rest with SSE-S3, and HTTPS via a deny policy. Objects expire after seven days;
lifecycle deletion is asynchronous. The stack retains the bucket on deletion so
evidence is not silently destroyed. A retained bucket can continue to incur costs.

The Lambda role may only put objects below `findings/`; it cannot read or delete
them. Your operator role needs separately approved read permissions to inspect
them. Retaining evidence beyond this lab requires a reviewed retention policy,
access monitoring, and potentially Object Lock/versioning and customer-managed keys.
