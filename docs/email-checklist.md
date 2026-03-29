# Email delivery checklist

- [ ] Stack creation completed.
- [ ] SNS subscription confirmation arrived and was accepted.
- [ ] SNS console shows the subscription ARN, not PendingConfirmation.
- [ ] Topic and EventBridge rule are in the selected Region.
- [ ] Rule is enabled and the dedicated topic policy permits the EventBridge service principal.
- [ ] A direct SNS test message arrived.
- [ ] A GuardDuty sample notification arrived (Day 8).

Direct SNS publishing tests only the topic-to-inbox leg. It does not verify
GuardDuty or EventBridge. Treat confirmation URLs as private account material.
