# Arsitektur

## Level 0

```mermaid
flowchart LR
  REG["Registrar DomaiNesia"] -->|"nameserver"| R53["Route 53 hosted zone"]
  R53 -->|"CNAME validation"| ACM["ACM certificate<br/>apex + wildcard"]
```

Registrar menunjuk ke nameserver Route 53. ACM memvalidasi domain lewat CNAME.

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

Satu tabel DynamoDB memakai PK/SK generik. Semua pola akses memakai GetItem atau Query. Tiap fungsi punya role sendiri.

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

Pendaftaran memakai satu TransactWriteItems: Update counter dengan kondisi `#reg < #quota` dan Put pendaftaran dengan `attribute_not_exists(PK)`. Authorizer tidak memeriksa grup, itu tugas Lambda.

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

Antrean: visibility timeout 60 detik, max receives 3. Penanda `NOTIF#<user_id>` mencegah email ganda dan dihapus jika pengiriman gagal.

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

ALB menerima HTTPS, port 80 dialihkan 301. Server hanya menerima HTTP dari security group ALB, tanpa port 22. Tidak ada subnet privat dan NAT Gateway.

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

Alarm: healthy host, DLQ, penolakan kuota, galat register, dan 4xx API. Email alarm lewat SNS.
