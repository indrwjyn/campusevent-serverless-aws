# Real issues and how they were handled

| Issue | Cause | Handling |
|---|---|---|
| Console rejected an IAM Sid with underscores | Underscores are not allowed there | Wrote the Sid without underscores |
| First race test failed with `TooManyRequestsException` | Lambda concurrency limit of a new account was 10 | Adaptive retries in the test script. The quota was not raised |
| 500 `TransactionCanceledException` under concurrency | Almost certainly TransactionConflict. The reason was not seen in logs | Not fixed in code. Proposal: retry with jitter and log CancellationReasons |
| `GET /events` returned 500 in the IAM exercise | `dynamodb:Query` removed on purpose | Found in 5 minutes with Logs Insights, fully restored 55 minutes after the break (includes idle time) |
| No `zip` command on Windows | The starter script relies on `zip` | [scripts/package.py](../../scripts/package.py) |
| 143 responses with 503 in the load test | Not confirmed | Not handled. Proposal: a 5xx alarm |
| EventBridge Scheduler role name lacks the group name | Auto-created by the console | Recorded as a limitation |
