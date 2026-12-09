cat > README.md << 'EOF'

\# S3 Lambda Image Compression



A serverless, event-driven pipeline on AWS. When an image is uploaded to an

S3 bucket, a Lambda function automatically resizes and compresses it and saves

the result in a second S3 bucket. Execution is logged in CloudWatch, and an

alarm sends an email when the function fails.



\## Architecture



```mermaid

flowchart LR

&#x20;   U\[User] -->|"1 Upload image"| S\[("S3 Source Bucket")]

&#x20;   S -->|"2 S3 event trigger"| L\["Lambda: image-processor"]

&#x20;   L -->|"3 Resized image"| D\[("S3 Destination Bucket")]

&#x20;   L -->|"4 Logs"| C\["CloudWatch Logs"]

&#x20;   C -->|"5 Errors metric"| A\["CloudWatch Alarm"]

&#x20;   A -->|"6 Notify"| N\["SNS Topic"]

&#x20;   N -->|"7 Email alert"| E\["Email"]

&#x20;   I\["IAM Role"] -.->|"permissions"| L

```



\## Services used



S3, Lambda, IAM, CloudWatch (logs and alarm), SNS



\## How it works



1\. A user uploads an image to the source bucket

2\. The S3 event triggers the Lambda function

3\. Lambda resizes the image (maximum 800x800) and compresses it

4\. The processed image is saved in the destination bucket as `resized-<name>`

5\. Logs are written to CloudWatch

6\. A CloudWatch alarm on the Errors metric sends an email through SNS



\## Results



| Image | Original | Processed |

|---|---|---|

| nature.jpg | 2.0 MB | 36.1 KB |

| sun.jpg | 356.1 KB | 112.2 KB |



\## Setup steps



1\. Create two S3 buckets (source and destination) in the same region

2\. Create an IAM role with least-privilege S3 access (`iam-policy.json`) and

&#x20;  the basic Lambda logging policy

3\. Create the Lambda function (Python 3.12, x86\_64, 512 MB, 30 s timeout)

4\. Add the Pillow library as a Lambda layer

5\. Set the environment variable `DEST\_BUCKET`

6\. Add the S3 trigger on the source bucket (all object create events)

7\. Create a CloudWatch alarm on the Lambda `Errors` metric with an SNS email

8\. Upload an image and check the destination bucket and the logs



\## Security



\- Least-privilege IAM: `s3:GetObject` on the source bucket only and

&#x20; `s3:PutObject` on the destination bucket only

\- Public access is blocked on both buckets

\- Separate source and destination buckets prevent an infinite trigger loop



\## Screenshots



!\[Source bucket](screenshots/02-source-bucket.png)

!\[Destination bucket](screenshots/03-destination-bucket.png)

!\[Lambda trigger](screenshots/04-lambda-trigger.png)

!\[CloudWatch logs](screenshots/05-cloudwatch-logs.png)

!\[IAM policy](screenshots/06-iam-policy.png)

!\[CloudWatch alarm](screenshots/07-alarm.png)

!\[Alarm email](screenshots/08-alarm-email.png)



\## What I learned



\- Building event-driven, serverless architecture with S3 triggers

\- Writing least-privilege IAM policies

\- Packaging dependencies as a Lambda layer

\- Debugging with CloudWatch logs and setting up alarms with SNS

\- Why source and destination buckets must be different



\## Cleanup



Delete the buckets, Lambda function, layer, IAM role and policy, alarm,

SNS topic and log group to avoid costs.

EOF

