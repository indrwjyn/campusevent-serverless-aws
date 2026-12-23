# Pembersihan resource

**Belum dijalankan.** Lakukan hanya setelah penilaian selesai.

1. Route 53: record `app` dan `api`.
2. EventBridge Scheduler: jadwal tersisa dan role otomatisnya.
3. ALB, listener, target group, lalu terminate EC2 (cek volume EBS terhapus).
4. API Gateway custom domain dan API.
5. Trigger SQS, lima Lambda, antrean dan DLQ, topik SNS `notifications` dan `alarms`.
6. Cognito user pool, tabel DynamoDB.
7. Alarm, dashboard, metric filter, log group.
8. Security group, subnet, route table, internet gateway, VPC.
9. Role IAM buatan proyek.
10. ACM dan hosted zone jika domain tidak dipakai lagi.
11. Cek halaman Billing beberapa hari kemudian.
