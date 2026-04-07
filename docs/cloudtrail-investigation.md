# Correlating CloudTrail evidence

GuardDuty consumes supported foundational sources independently. A customer
CloudTrail trail, CloudWatch log group, or VPC Flow Logs subscription is not
required for this lab's foundational detection pipeline.

For an investigation, CloudTrail Event history provides recent management events
in the selected Region (normally the last 90 days). It does not contain every
data-plane event, operating-system event, or network packet. Data events and
longer retention require separately configured logging, with additional costs.

1. Use a sample finding to identify fields, without expecting a real supporting attack event.
2. In CloudTrail → Event history, inspect a harmless management action you performed
   (such as a CloudFormation stack operation). Filter by event name or resource.
3. Compare user identity, event time, source IP, user agent, Region, and errors.
4. Record observed evidence and missing coverage in the incident worksheet.

Synthetic GuardDuty findings do not create genuine matching attack activity in
CloudTrail. Lack of a matching event does not invalidate the sample pipeline.

[CloudTrail event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html)
