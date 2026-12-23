🇮🇩 Bahasa Indonesia | [🇬🇧 English](README.en.md)

# CampusEvent: Pendaftaran Kegiatan Kampus Serverless di AWS

CampusEvent adalah proyek belajar mata kuliah Cloud Computing: sistem pendaftaran kegiatan kampus di AWS region Jakarta dengan API Gateway, Lambda, DynamoDB, Cognito, SQS, SNS, EventBridge Scheduler, serta frontend statis di dua EC2 di belakang Application Load Balancer. Ini bukan konfigurasi produksi.

Kode Lambda, frontend, panduan, dan rubrik milik dosen dan tidak disalin ke repo ini. Sumbernya: [tif1344/2026-tugas2-serverless-campus-events](https://github.com/tif1344/2026-tugas2-serverless-campus-events). Repo ini berisi dokumentasi pengerjaan, bukti, dan skrip pendukung saya.

## Masalah yang diselesaikan

Pendaftaran kegiatan kampus sepi hampir sepanjang waktu lalu melonjak saat dibuka. Kuota tidak boleh terlampaui walaupun banyak orang mendaftar bersamaan, dan pengiriman email tidak boleh memperlambat atau menggagalkan pendaftaran.

## Arsitektur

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

Rincian per level ada di [docs/id/arsitektur.md](docs/id/arsitektur.md).

## Resource per level

| Level | Resource utama (awalan `ce-l200240003-`) |
|---|---|
| 0 | Domain indrwjyn.my.id, Route 53 hosted zone, sertifikat ACM, budget USD 5 |
| 1 | DynamoDB `table` + GSI1, Lambda `events` dan `status`, HTTP API `api` |
| 2 | Cognito `users`, app client `web`, JWT authorizer, Lambda `register`, `api.indrwjyn.my.id` |
| 3 | SQS `registrations` + DLQ, SNS `notifications`, Lambda `notifier` dan `reminder`, EventBridge Scheduler |
| 4 | VPC, dua subnet publik, 2 EC2 t3.micro, ALB, target group, `app.indrwjyn.my.id` |
| 5 | Alarm CloudWatch, metric filter, dashboard, query Logs Insights, SNS `alarms` |

## Ringkasan hasil

- Race test di AWS, 50 permintaan serentak dengan kuota 10: tepat 10 pendaftar, 40 ditolak `quota_full` ([bukti](screenshots/L2-16-race-test-aws-pass.jpg)). Skrip uji memakai retry adaptif.
- Pada uji lain (insiden alarm): 10 sukses, 38 `quota_full`, 2 respons 500, tetap tanpa kursi berlebih ([bukti](screenshots/L5-11-race-test-dua-500.jpg)).
- Tes lokal: 42 lulus ([bukti](screenshots/L3-01-uv-run-pytest-42-tes-lulus.jpg)).
- Latihan DLQ: pesan gagal 3 kali masuk DLQ, diproses ulang dengan redrive, email tiba ([bukti](screenshots/L3-25-tugas-redrive-berstatus-successfully-completed.jpg)).
- Latihan failover: 4 respons non-200 (dua 502, dua 504) saat satu server dihentikan ([bukti](screenshots/L4-19-failover-curl-loop.jpg)).
- Load test: 8.288 permintaan, 7.979 dijawab 429, 166 dijawab 200, 143 dijawab 503. Penyebab 503 belum dipastikan ([bukti](screenshots/L5-17-load-test-hasil.jpg)).

## Bukti per level

### Level 0

Delegasi DNS ke Route 53 sudah berlaku.

![Delegasi DNS ke Route 53 sudah berlaku.](screenshots/L0-02-nslookup-tipe-ns-lewat-dua-resolver.jpg)

Sertifikat ACM berstatus Issued.

![Sertifikat ACM berstatus Issued.](screenshots/L0-04-sertifikat-berstatus-issued.jpg)

[Galeri lengkap Level 0](docs/id/evidence-level-0.md)

### Level 1

Tes lokal: 17 lulus.

![Tes lokal: 17 lulus.](screenshots/L1-01-tes-lokal-level-1-17-tes.jpg)

Logs Insights menemukan AccessDeniedException saat latihan.

![Logs Insights menemukan AccessDeniedException saat latihan.](screenshots/L1-23-logs-insights-menemukan-accessdeniedexception-pada-aksi.jpg)

[Galeri lengkap Level 1](docs/id/evidence-level-1.md)

### Level 2

JWT authorizer pada rute terlindungi.

![JWT authorizer pada rute terlindungi.](screenshots/L2-14-authorizer-terpasang-pada-post-events-post.jpg)

Eksperimen: kondisi kuota dilumpuhkan, kursi terjual berlebih.

![Eksperimen: kondisi kuota dilumpuhkan, kursi terjual berlebih.](screenshots/L2-03-race-test-oversold.jpg)

Race test di AWS: 10 sukses, 40 ditolak.

![Race test di AWS: 10 sukses, 40 ditolak.](screenshots/L2-16-race-test-aws-pass.jpg)

[Galeri lengkap Level 2](docs/id/evidence-level-2.md)

### Level 3

DLQ berisi 1 pesan saat latihan.

![DLQ berisi 1 pesan saat latihan.](screenshots/L3-04-dlq-ce-registrations-dlq-berisi-1.jpg)

Email pengingat tiba sesuai jadwal.

![Email pengingat tiba sesuai jadwal.](screenshots/L3-18-email-pengingat-tiba-pukul-17-50.jpg)

[Galeri lengkap Level 3](docs/id/evidence-level-3.md)

### Level 4

ALB membagi permintaan ke dua server.

![ALB membagi permintaan ke dua server.](screenshots/L4-13-alb-round-robin.jpg)

Saat web-1 mati: 1 target healthy, 1 unused.

![Saat web-1 mati: 1 target healthy, 1 unused.](screenshots/L4-18-target-group-saat-gangguan-1-healthy.jpg)

[Galeri lengkap Level 4](docs/id/evidence-level-4.md)

### Level 5

Empat alarm utama berstatus OK.

![Empat alarm utama berstatus OK.](screenshots/L5-04-empat-alarm-utama-aktif-dan-berstatus.jpg)

Satu request_id terlacak dari register sampai notifier.

![Satu request_id terlacak dari register sampai notifier.](screenshots/L5-10-hasil-query-4-satu-request-id.jpg)

[Galeri lengkap Level 5](docs/id/evidence-level-5.md)


## Kendala nyata dan penanganannya

| Kendala | Penyebab | Penanganan |
|---|---|---|
| Sid IAM dengan garis bawah ditolak konsol | Sid tidak boleh memakai garis bawah | Sid ditulis tanpa garis bawah |
| Race test pertama gagal `TooManyRequestsException` | Batas concurrency Lambda akun baru hanya 10 | Retry adaptif di skrip uji. Kuota akun tidak dinaikkan |
| Respons 500 `TransactionCanceledException` saat beban serentak | Hampir pasti TransactionConflict. Alasannya tidak dilihat di log | Belum diperbaiki di kode. Usulan: retry dengan jeda acak dan catat CancellationReasons |
| `GET /events` 500 pada latihan IAM | `dynamodb:Query` sengaja dihapus | Ditemukan dalam 5 menit lewat Logs Insights, pulih penuh 55 menit kemudian (termasuk jeda pengerjaan) |
| Perintah `zip` tidak ada di Windows | Skrip bawaan memakai `zip` | [scripts/package.py](scripts/package.py) |
| Load test menghasilkan 143 respons 503 | Belum dipastikan | Belum ditangani. Usulan: alarm 5xx |
| Role EventBridge Scheduler tidak memuat nama kelompok | Dibuat otomatis oleh konsol | Dicatat sebagai keterbatasan |

## Batasan

- Resource dibuat manual lewat konsol dan CLI, belum ada IaC.
- Email lewat langganan SNS, bukan email pribadi per peserta (butuh layanan seperti Amazon SES).
- Jadwal pengingat dibuat manual, belum otomatis saat kegiatan dibuat.
- Kegagalan kirim ke antrean (`queue_send_failed`) hanya dibuktikan lewat tes lokal, tidak dibuktikan di AWS.
- Estimasi biaya berasal dari AWS Pricing Calculator, bukan tagihan.
- Auto Scaling Group, AWS WAF, dan CI/CD tidak dibuktikan di proyek ini.

## Dokumentasi

[Arsitektur](docs/id/arsitektur.md) · [Keputusan desain](docs/id/keputusan-desain.md) · [Estimasi biaya](docs/id/estimasi-biaya.md) · [Rusakkan lalu perbaiki](docs/id/latihan-rusakkan.md) · [Kendala](docs/id/kendala.md) · [Mode hemat dan presentasi](docs/id/runbook-mode.md) · [Pembersihan](docs/id/runbook-pembersihan.md) · [Laporan PDF](report/Laporan-CampusEvent-l200240003.pdf)

## Struktur repo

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

## Catatan keamanan

- Tidak ada kata sandi, token, atau access key di repo. CLI memakai `aws login` dengan kredensial sementara.
- ID akun, ARN, ID user pool, ID app client, ID API, dan alamat email disensor pada bukti. Periksa ulang sebelum memakai gambar mana pun.
- Pengguna uji memakai domain contoh `contoh.id`.

## Referensi

- AWS: [Target group health checks](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html)
- AWS: [TargetHealth API](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_TargetHealth.html)
- AWS: [Verify JWTs with an ALB](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-verify-jwt.html)
- AWS: [DynamoDB transactions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html)
- AWS: [CloudWatch alarms and missing data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-missing-data.html)
- AWS: [CloudWatch metrics for SQS](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-available-cloudwatch-metrics.html)
- [RFC 7519: JSON Web Token](https://www.rfc-editor.org/rfc/rfc7519)
- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)

## Penulis

Raden Bagus Indra Wijaya Nugraha, Teknik Informatika, Universitas Muhammadiyah Surakarta. Lisensi MIT berlaku untuk tulisan dan skrip saya, bukan materi dosen.
