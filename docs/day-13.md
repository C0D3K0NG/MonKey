# Day 13: Archive findings in private S3

Lesson date: 04 April 2026. Allow about 30–60 minutes.

[Previous](day-12.md) | [Roadmap](../README.md#21-day-roadmap) | [Next](day-14.md)

## Why this matters

Storage controls matter because findings can reveal your cloud inventory and activity, even when they contain no application secrets.

## Steps

1. Copy ArchiveBucket from the stack output.
2. List the lab prefix:

```sh
aws s3 ls s3://BUCKET_NAME/findings/ --region ap-south-1 --profile lab
```

3. In S3, inspect an object's encryption, content type, and synthetic event body.
4. Confirm Block Public Access is enabled and the lifecycle rule expires objects after seven days.
5. Read [archive limitations](archive.md). Do not make the bucket public to share a screenshot.

## Checkpoint

A generated sample has a corresponding private encrypted JSON object. You can explain what is retained when the stack is deleted.

## Learning notes

Record what you observed, one issue you encountered, and how you resolved it in
your private lab journal. Publish only redacted evidence from your own lab.
