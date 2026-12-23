# Architecture

## Level 0

```mermaid
flowchart LR
  REG["Registrar DomaiNesia"] -->|"nameserver"| R53["Route 53 hosted zone"]
  R53 -->|"CNAME validation"| ACM["ACM certificate<br/>apex + wildcard"]
```

The registrar points to the Route 53 nameservers. ACM validates the domain through a CNAME.

## Level 1

```mermaid
flowchart LR
  C["Client"] --> API["API Gateway HTTP API"]
  API -->|"/events"| E["Lambda events"]
  API -->|"/status"| S["Lambda status"]
  E --> DB[("DynamoDB + GSI1")]
  E --> L["CloudWatch Logs"]
  S --> L
```

One DynamoDB table with generic PK/SK. Every access pattern uses GetItem or Query. Each function has its own role.

## Level 2

```mermaid
flowchart LR
  B["Browser / curl"] -->|"login"| COG["Cognito user pool"]
  B -->|"Bearer JWT"| API["API Gateway + JWT authorizer<br/>api.indrwjyn.my.id"]
  API --> E["Lambda events"]
  API --> REG["Lambda register"]
  API --> S["Lambda status"]
  E --> DB[("DynamoDB")]
  REG -->|"TransactWriteItems"| DB
```

Registration is one TransactWriteItems: a counter Update with `#reg < #quota` and a registration Put with `attribute_not_exists(PK)`. The authorizer does not check groups, the Lambda does.

## Level 3

```mermaid
flowchart LR
  REG["Lambda register"] --> Q["SQS registrations"]
  Q -->|"batch 5"| N["Lambda notifier"]
  Q -->|"3 failed receives"| DLQ["SQS DLQ"]
  N --> DB[("DynamoDB NOTIF marker")]
  N --> SNS["SNS notifications"]
  SCH["EventBridge Scheduler"] --> REM["Lambda reminder"]
  REM --> SNS
  SNS --> M["Email"]
```

Queue: 60 second visibility timeout, max receives 3. A `NOTIF#<user_id>` marker prevents duplicate email and is removed if sending fails.

## Level 4

```mermaid
flowchart LR
  B["Browser"] -->|"app.indrwjyn.my.id"| ALB["ALB<br/>80 to 443, /maintenance 503"]
  subgraph VPC["VPC 10.0.0.0/16"]
    ALB --> W1["web-1 Nginx<br/>AZ 3a"]
    ALB --> W2["web-2 Nginx<br/>AZ 3b"]
  end
  B -->|"fetch"| API["api.indrwjyn.my.id<br/>API Gateway"]
```

The ALB terminates HTTPS and redirects port 80 with 301. Servers accept HTTP only from the ALB security group, no port 22. No private subnet and no NAT Gateway.

## Level 5

```mermaid
flowchart LR
  SVC["Lambda, API Gateway, ALB, DynamoDB, SQS"] --> LOG["CloudWatch Logs"]
  SVC --> MET["CloudWatch Metrics"]
  LOG --> LI["Logs Insights"]
  LOG -->|"metric filter"| MET
  MET --> DASH["Dashboard"]
  MET --> AL["Alarms"] --> SNS["SNS email"]
```

Alarms: healthy hosts, DLQ, quota rejections, register errors and API 4xx. Alarm email goes through SNS.
