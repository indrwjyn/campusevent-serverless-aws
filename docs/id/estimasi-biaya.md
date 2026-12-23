# Estimasi biaya bulanan (USD)

AWS Pricing Calculator, region Jakarta, 22 Desember 2026. Ini estimasi, bukan tagihan.

Asumsi per pendaftaran: 10 permintaan API (9 baca, 1 daftar), 1 pemanggilan notifier, Lambda 128 MB (100 ms baca, 500 ms register, 300 ms notifier), DynamoDB 10 unit baca dan 6 unit tulis, 1 KB data baru disimpan 12 bulan. MAU setengah jumlah pendaftaran, tier Cognito Essentials, respons 5 KB, log 1 KB, ALB dan EC2 730 jam. Domain dihitung manual (sekitar USD 0,06 per bulan).

| Layanan | 1.000 | 100.000 | 5.000.000 |
|---|---:|---:|---:|
| Lambda | 0,00 | 0,02 | 21,89 |
| API Gateway | 0,01 | 1,29 | 64,50 |
| DynamoDB | 0,00 | 0,91 | 45,53 |
| SQS + SNS + EventBridge | 0,26 | 2,36 | 108,24 |
| Cognito | 0,00 | 600,00 | 37.350,00 |
| ALB + 2 EC2 t3,micro + EBS + IPv4 | 53,87 | 54,39 | 59,65 |
| CloudWatch | 1,11 | 1,87 | 39,85 |
| Transfer data keluar | 0,00 | 0,66 | 33,00 |
| Route 53 + domain | 0,56 | 0,56 | 0,56 |
| **Total** | **55,81** | **662,06** | **37.723,22** |

Termahal: ALB dan EC2 pada 1.000, Cognito pada 100.000 dan 5.000.000. Dengan tier Lite, biaya Cognito pada skala terbesar sekitar USD 9.510 dan total sekitar USD 9.883 (dihitung dari harga tier, bukan calculator), tetapi fitur Essentials seperti passkey dan kustomisasi access token hilang.

Tidak dihitung: lonjakan sesaat, transfer antar AZ, concurrency tambahan.

Tautan: [1.000](https://calculator.aws/#/estimate?id=41ee2c3cb0c2496671e59f3eb04a3ee6ff6b567c) · [100.000](https://calculator.aws/#/estimate?id=ef24bc151e3f727cf7126f2021aded6767c5f93f) · [5.000.000](https://calculator.aws/#/estimate?id=037f6c676572b8402f80550ad28f10c1d48ec0ff)
