# ADR-001: Serverless API and background processing in Jakarta

Status: accepted.

## Context
Rare but spiky load, a quota that must hold, email must not slow registration, one maintainer, limited AWS credit (USD 120, budget USD 5), users in Indonesia.

## Options
| Option | Pros | Cons |
|---|---|---|
| Serverless (API Gateway, Lambda, DynamoDB, SQS) | Pay per use, no API server to patch | Cold starts, concurrency limits, tied to AWS services |
| Plain EC2 | Easy to understand, portable | Fixed cost, own patching, backup and scaling |
| ECS Fargate | Portable images, no per-request cold start | At least one task running, images and VPC to maintain |

## Decision
Serverless. DynamoDB transaction conditions enforce the quota without a custom lock, and SQS with a DLQ decouples email from registration. The frontend stays on two EC2 instances behind an ALB because the assignment requires it.

## Consequences
Good: race tests never oversold, failed messages can be redriven. Bad: account concurrency of 10, slowest register calls around 3.3 to 3.5 seconds, some 500 responses in the incident test, debugging spread across services.
