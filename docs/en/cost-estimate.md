# Monthly cost estimate (USD)

AWS Pricing Calculator, Jakarta region, 22 December 2026. An estimate, not a bill.

Per registration: 10 API requests (9 reads, 1 register), 1 notifier call, Lambda 128 MB (100 ms read, 500 ms register, 300 ms notifier), 10 DynamoDB read and 6 write units, 1 KB of new data kept 12 months. MAU is half the registrations, Cognito Essentials tier, 5 KB responses, 1 KB logs, ALB and EC2 for 730 hours. The domain was added by hand (about USD 0.06 per month).

| Service | 1,000 | 100,000 | 5,000,000 |
|---|---:|---:|---:|
| Lambda | 0.00 | 0.02 | 21.89 |
| API Gateway | 0.01 | 1.29 | 64.50 |
| DynamoDB | 0.00 | 0.91 | 45.53 |
| SQS + SNS + EventBridge | 0.26 | 2.36 | 108.24 |
| Cognito | 0.00 | 600.00 | 37,350.00 |
| ALB + 2 EC2 t3.micro + EBS + IPv4 | 53.87 | 54.39 | 59.65 |
| CloudWatch | 1.11 | 1.87 | 39.85 |
| Data transfer out | 0.00 | 0.66 | 33.00 |
| Route 53 + domain | 0.56 | 0.56 | 0.56 |
| **Total** | **55.81** | **662.06** | **37,723.22** |

Most expensive: ALB and EC2 at 1,000, Cognito at 100,000 and 5,000,000. On the Lite tier, Cognito at the largest scale would be about USD 9,510 and the total about USD 9,883 (computed from tier prices, not the calculator), but Essentials features such as passkeys and access token customization are lost.

Not included: short spikes, cross-AZ transfer, extra concurrency.

Links: [1,000](https://calculator.aws/#/estimate?id=41ee2c3cb0c2496671e59f3eb04a3ee6ff6b567c) · [100,000](https://calculator.aws/#/estimate?id=ef24bc151e3f727cf7126f2021aded6767c5f93f) · [5,000,000](https://calculator.aws/#/estimate?id=037f6c676572b8402f80550ad28f10c1d48ec0ff)
