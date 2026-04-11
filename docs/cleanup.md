# Cleanup checklist

Use the exact account, Region, and stack name you deployed. These commands
delete lab infrastructure. Export any evidence you need first, privately.

1. Confirm identity with `aws sts get-caller-identity --profile lab`.
2. Record the intermediate stack's ArchiveBucket output **before** deleting the stack:

```sh
aws cloudformation describe-stacks --stack-name monkey-security-lab --region ap-south-1 --profile lab --query "Stacks[0].Outputs" --no-cli-pager
```

3. Delete the lab stack and wait:

```sh
aws cloudformation delete-stack --stack-name monkey-security-lab --region ap-south-1 --profile lab
aws cloudformation wait stack-delete-complete --stack-name monkey-security-lab --region ap-south-1 --profile lab
```

4. The intermediate archive bucket is retained. After verifying BUCKET_NAME is
   the exact lab bucket and exporting needed evidence, delete its contents and bucket:

```sh
aws s3 rm s3://BUCKET_NAME/findings/ --recursive --region ap-south-1 --profile lab
aws s3 rb s3://BUCKET_NAME --region ap-south-1 --profile lab
```

Only the `findings/` prefix is emptied. If the bucket contains other objects,
investigate them before deleting anything else. No force deletion is used.

5. Confirm the Lambda, rule, topic, queue, log group, and alarms are gone.
6. If `CreateDetector=true`, the stack owned the detector and deletes it. Check
   GuardDuty afterward for remaining protection plans/resources and billing.
   If `CreateDetector=false`, the existing detector remains enabled and can keep
   incurring charges; it belongs to its existing owner. Do not disable shared controls.
7. Review any manually created resources and preview change sets separately.
8. Check Billing later because usage reporting can lag. Keep the budget if useful.

Retained buckets can continue charging until emptied/deleted. SNS confirmation
links and local private evidence remain sensitive after infrastructure cleanup.
