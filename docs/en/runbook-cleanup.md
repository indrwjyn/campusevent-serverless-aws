# Resource cleanup

**Not run yet.** Do this only after grading is finished.

1. Route 53: the `app` and `api` records.
2. EventBridge Scheduler: remaining schedules and the auto-created role.
3. ALB, listeners, target group, then terminate EC2 (check EBS volumes are gone).
4. API Gateway custom domain and API.
5. SQS trigger, five Lambdas, queue and DLQ, SNS topics `notifications` and `alarms`.
6. Cognito user pool, DynamoDB table.
7. Alarms, dashboard, metric filters, log groups.
8. Security groups, subnets, route table, internet gateway, VPC.
9. IAM roles created for the project.
10. ACM and the hosted zone if the domain is no longer used.
11. Check Billing a few days later.
