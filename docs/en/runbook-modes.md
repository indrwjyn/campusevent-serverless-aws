# Saving mode and demo mode

This is a plan. **It was not run and is not proven in this project.**

## Saving mode
1. Delete the `app` alias record.
2. Delete the ALB (stops the hourly charge).
3. Stop `web-1` and `web-2`. Do not terminate. EBS volumes are still billed.

## Demo mode
1. Start both instances and wait for status checks.
2. Recreate the ALB (443 listener with the ACM certificate, port 80 redirect, `/maintenance` rule) pointing to the target group.
3. Recreate the `app` alias to the new ALB.
4. Confirm healthy targets, `/healthz` 200 and a normal API `/status`.
5. Check alarms, because the healthy host alarm changes during saving mode.
