[🇮🇩 Bahasa Indonesia](README.md) | 🇬🇧 English

# CampusEvent: Serverless Campus Event Registration on AWS

CampusEvent is a learning project for a Cloud Computing course: a campus event registration system in the AWS Jakarta region using API Gateway, Lambda, DynamoDB, Cognito, SQS, SNS, EventBridge Scheduler, and a static frontend on two EC2 instances behind an Application Load Balancer. It is not a production configuration.

The Lambda code, frontend, guides and rubric belong to the lecturer and are not copied here. Source: [tif1344/2026-tugas2-serverless-campus-events](https://github.com/tif1344/2026-tugas2-serverless-campus-events). This repo holds my documentation, evidence and helper scripts.

## Problem

Event registration is quiet most of the time and spikes when it opens. The quota must hold even when many people register at once, and sending email must not slow down or break registration.

## Architecture

```mermaid
flowchart LR
  U["Browser"] -->|"app."| ALB["ALB + 2 EC2 Nginx"]
  U -->|"login"| COG["Cognito"]
  U -->|"api. + JWT"| API["API Gateway"]
  API --> FN["Lambda events / register / status"]
  FN --> DB[("DynamoDB")]
  FN --> Q["SQS + DLQ"]
  Q --> N["Lambda notifier"]
  N --> SNS["SNS email"]
  SCH["EventBridge Scheduler"] --> REM["Lambda reminder"] --> SNS
```

Per-level details: [docs/en/architecture.md](docs/en/architecture.md).

## Resources per level

| Level | Main resources (prefix `ce-l200240003-`) |
|---|---|
| 0 | Domain indrwjyn.my.id, Route 53 hosted zone, ACM certificate, USD 5 budget |
| 1 | DynamoDB `table` + GSI1, Lambda `events` and `status`, HTTP API `api` |
| 2 | Cognito `users`, app client `web`, JWT authorizer, Lambda `register`, `api.indrwjyn.my.id` |
| 3 | SQS `registrations` + DLQ, SNS `notifications`, Lambda `notifier` and `reminder`, EventBridge Scheduler |
| 4 | VPC, two public subnets, 2 EC2 t3.micro, ALB, target group, `app.indrwjyn.my.id` |
| 5 | CloudWatch alarms, metric filters, dashboard, Logs Insights queries, SNS `alarms` |

## Results

- Race test on AWS, 50 concurrent requests with a quota of 10: exactly 10 registered, 40 rejected with `quota_full` ([evidence](screenshots/L2-16-race-test-aws-pass.jpg)). The test script used adaptive retries.
- In another run (alarm incident): 10 successes, 38 `quota_full`, 2 responses with 500, still no oversold seat ([evidence](screenshots/L5-11-race-test-dua-500.jpg)).
- Local tests: 42 passed ([evidence](screenshots/L3-01-uv-run-pytest-42-tes-lulus.jpg)).
- DLQ exercise: a message failed 3 times, moved to the DLQ, was redriven, and the email arrived ([evidence](screenshots/L3-25-tugas-redrive-berstatus-successfully-completed.jpg)).
- Failover exercise: 4 non-200 responses (two 502, two 504) while one server was stopped ([evidence](screenshots/L4-19-failover-curl-loop.jpg)).
- Load test: 8,288 requests, 7,979 got 429, 166 got 200, 143 got 503. The cause of the 503s was not confirmed ([evidence](screenshots/L5-17-load-test-hasil.jpg)).

## Evidence per level

Screenshots show console and UI text as captured.

### Level 0

DNS delegation to Route 53 is live.

![DNS delegation to Route 53 is live.](screenshots/L0-02-nslookup-tipe-ns-lewat-dua-resolver.jpg)

The ACM certificate is Issued.

![The ACM certificate is Issued.](screenshots/L0-04-sertifikat-berstatus-issued.jpg)

[Full gallery Level 0](docs/en/evidence-level-0.md)

### Level 1

Local tests: 17 passed.

![Local tests: 17 passed.](screenshots/L1-01-tes-lokal-level-1-17-tes.jpg)

Logs Insights finds AccessDeniedException during the exercise.

![Logs Insights finds AccessDeniedException during the exercise.](screenshots/L1-23-logs-insights-menemukan-accessdeniedexception-pada-aksi.jpg)

[Full gallery Level 1](docs/en/evidence-level-1.md)

### Level 2

JWT authorizer on the protected routes.

![JWT authorizer on the protected routes.](screenshots/L2-14-authorizer-terpasang-pada-post-events-post.jpg)

Experiment: quota condition disabled, seats get oversold.

![Experiment: quota condition disabled, seats get oversold.](screenshots/L2-03-race-test-oversold.jpg)

Race test on AWS: 10 succeed, 40 rejected.

![Race test on AWS: 10 succeed, 40 rejected.](screenshots/L2-16-race-test-aws-pass.jpg)

[Full gallery Level 2](docs/en/evidence-level-2.md)

### Level 3

The DLQ holds 1 message during the exercise.

![The DLQ holds 1 message during the exercise.](screenshots/L3-04-dlq-ce-registrations-dlq-berisi-1.jpg)

The reminder email arrives on schedule.

![The reminder email arrives on schedule.](screenshots/L3-18-email-pengingat-tiba-pukul-17-50.jpg)

[Full gallery Level 3](docs/en/evidence-level-3.md)

### Level 4

The ALB spreads requests across two servers.

![The ALB spreads requests across two servers.](screenshots/L4-13-alb-round-robin.jpg)

With web-1 stopped: 1 healthy target, 1 unused.

![With web-1 stopped: 1 healthy target, 1 unused.](screenshots/L4-18-target-group-saat-gangguan-1-healthy.jpg)

[Full gallery Level 4](docs/en/evidence-level-4.md)

### Level 5

The four main alarms are OK.

![The four main alarms are OK.](screenshots/L5-04-empat-alarm-utama-aktif-dan-berstatus.jpg)

One request_id traced from register to notifier.

![One request_id traced from register to notifier.](screenshots/L5-10-hasil-query-4-satu-request-id.jpg)

[Full gallery Level 5](docs/en/evidence-level-5.md)


## Real issues and how they were handled

| Issue | Cause | Handling |
|---|---|---|
| Console rejected an IAM Sid with underscores | Underscores are not allowed there | Wrote the Sid without underscores |
| First race test failed with `TooManyRequestsException` | Lambda concurrency limit of a new account was 10 | Adaptive retries in the test script. The quota was not raised |
| 500 `TransactionCanceledException` under concurrency | Almost certainly TransactionConflict. The reason was not seen in logs | Not fixed in code. Proposal: retry with jitter and log CancellationReasons |
| `GET /events` returned 500 in the IAM exercise | `dynamodb:Query` removed on purpose | Found in 5 minutes with Logs Insights, fully restored 55 minutes after the break (includes idle time) |
| No `zip` command on Windows | The starter script relies on `zip` | [scripts/package.py](scripts/package.py) |
| 143 responses with 503 in the load test | Not confirmed | Not handled. Proposal: a 5xx alarm |
| EventBridge Scheduler role name lacks the group name | Auto-created by the console | Recorded as a limitation |

## Limitations

- Resources were created by hand in the console and CLI. There is no IaC.
- Email uses SNS subscriptions, not per-participant email (that needs a service such as Amazon SES).
- The reminder schedule was created manually.
- A failed queue send (`queue_send_failed`) is shown only by local tests, not proven on AWS.
- Cost figures come from AWS Pricing Calculator, not from a bill.
- Auto Scaling Group, AWS WAF and CI/CD are not proven in this project.

## Documentation

[Architecture](docs/en/architecture.md) · [Design decisions](docs/en/design-decisions.md) · [Cost estimate](docs/en/cost-estimate.md) · [Break and fix](docs/en/break-fix.md) · [Issues](docs/en/issues.md) · [Saving and demo modes](docs/en/runbook-modes.md) · [Cleanup](docs/en/runbook-cleanup.md) · [PDF report (Indonesian)](report/Laporan-CampusEvent-l200240003.pdf)

## Repository layout

```
campusevent-serverless-aws/
├── README.md, README.en.md
├── docs/id/, docs/en/
├── diagrams/      Mermaid + PNG
├── screenshots/   142 (L<level>-<no>-<name>.jpg)
├── scripts/
├── report/        PDF
└── .gitignore, .gitattributes, LICENSE
```

## Security notes

- No passwords, tokens or access keys are stored. The CLI uses `aws login` with temporary credentials.
- Account ID, ARNs, user pool ID, app client ID, API IDs and email addresses are masked in the evidence. Check again before reusing any image.
- Test users use the placeholder domain `contoh.id`.

## References

- AWS: [Target group health checks](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html)
- AWS: [TargetHealth API](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_TargetHealth.html)
- AWS: [Verify JWTs with an ALB](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-verify-jwt.html)
- AWS: [DynamoDB transactions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html)
- AWS: [CloudWatch alarms and missing data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html)
- AWS: [CloudWatch metrics for SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-available-cloudwatch-metrics.html)
- [RFC 7519: JSON Web Token](https://www.rfc-editor.org/rfc/rfc7519)
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)

## Author

Raden Bagus Indra Wijaya Nugraha, Informatics Engineering, Universitas Muhammadiyah Surakarta. The MIT license covers my writing and scripts, not the lecturer's material.
