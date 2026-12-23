# Break-and-fix exercises (WIB, UTC+7)

## IAM: dynamodb:Query removed (10 December)
22:47 policy changed, 22:49 `GET /events` 500, 22:52 AccessDeniedException found in Logs Insights, 23:35 action restored, 23:42 working.
Cause: the events role could no longer Query GSI1.

## Authorizer: wrong audience (13 December)
22:13 audience `salah123`, 401. 22:15 no new register logs. 22:17 restored. 22:18 requests reach Lambda again (409).
Cause: API Gateway rejects the token before the function runs.

## CORS without the Authorization header (13 December)
22:39 header removed, the browser blocks the preflight, curl still gets 200. 22:48 restored. CORS is enforced by browsers, it is not server protection.

## DLQ and redrive (16 December)
20:51 `SIMULATE_FAILURE=true`, 20:52 to 20:55 three `notification_failed`, 21:01 one message in the DLQ, 21:04 switched off, 21:05 redrive, 21:06 email arrived.

## Failover (20 December)
11:20 web-1 Stopped, 11:21 one healthy and one unused target, 11:22 back to 200 (two 502 and two 504 in total), 11:31 both healthy. Times are screenshot times.

## Quota incident (20 December)
17:32 race test, register-errors and quota-rejections alarms fire. 10 successes, 38 quota_full, 2 responses with 500. 17:42 test data removed.

## Server down incident (20 December)
14:04 web-1 stopped, 14:07 alarm, 14:18 OK.

## High load incident (22 December)
06:48 `GET /events` throttle 5/5, 06:52 60 second load test with 30 workers, 06:53:59 api-4xx alarm (80 seconds), 07:08 throttle back to 50/100.
Cause of 4xx: throttling. The cause of 143 responses with 503 was not confirmed.

## Runbook: dlq-not-empty alarm
1. Do not purge. Check the DLQ message count.
2. Search the notifier log for `notification_failed`.
3. Check `SIMULATE_FAILURE`, `TOPIC_ARN`, role permissions and the SNS subscription.
4. If the function timed out, check the `NOTIF#<user_id>` item.
5. Start DLQ redrive, confirm `notification_sent` and an empty DLQ.
