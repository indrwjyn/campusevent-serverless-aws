# Level 5 evidence: Observability

Sensitive data is covered with black boxes. Console and UI text is as captured.

**L5-01.** Alarm topic email subscription confirmed.

![L5-01](../../screenshots/L5-01-langganan-email-topik-ce-alarms-terkonfirmasi.jpg)

**L5-02.** The quota-rejections metric filter.

![L5-02](../../screenshots/L5-02-metric-filter-quota-rejections.jpg)

**L5-03.** The notifier-errors metric filter.

![L5-03](../../screenshots/L5-03-metric-filter-notifier-errors.jpg)

**L5-04.** The four main alarms in OK state.

![L5-04](../../screenshots/L5-04-empat-alarm-utama-aktif-dan-berstatus.jpg)

**L5-05.** Configuring the fifth alarm on API Gateway 4xx.

![L5-05](../../screenshots/L5-05-konfigurasi-alarm-kelima-pada-metrik-4xx.jpg)

**L5-06.** The CloudWatch dashboard.

![L5-06](../../screenshots/L5-06-dashboard-alb-lambda-api-gateway-dynamodb.jpg)

**L5-07.** Query 1: most frequent errors.

![L5-07](../../screenshots/L5-07-hasil-query-1.jpg)

**L5-08.** Query 2: slowest requests.

![L5-08](../../screenshots/L5-08-hasil-query-2.jpg)

**L5-09.** Query 3: registrants per event.

![L5-09](../../screenshots/L5-09-hasil-query-3.jpg)

**L5-10.** Query 4: one request_id traced from register to notifier.

![L5-10](../../screenshots/L5-10-hasil-query-4-satu-request-id.jpg)

**L5-11.** Race test with 10 successes, 38 quota_full and 2 errors 500, with no oversold seat.

![L5-11](../../screenshots/L5-11-race-test-dua-500.jpg)

**L5-12.** Alarm emails for quota rejections and register errors.

![L5-12](../../screenshots/L5-12-email-alarm-quota-rejections-dan-register.jpg)

**L5-13.** Two alarms in alarm state.

![L5-13](../../screenshots/L5-13-dua-alarm-berstatus-in-alarm.jpg)

**L5-14.** Graph and history of the quota-rejections alarm.

![L5-14](../../screenshots/L5-14-grafik-dan-riwayat-alarm-quota-rejections.jpg)

**L5-15.** Email of the healthy hosts alarm.

![L5-15](../../screenshots/L5-15-email-alarm-alb-healthy-hosts.jpg)

**L5-16.** The alarm returns to OK.

![L5-16](../../screenshots/L5-16-alarm-kembali-ok.jpg)

**L5-17.** Load test output and the earlier 5/5 throttle setting.

![L5-17](../../screenshots/L5-17-load-test-hasil.jpg)

**L5-18.** Five alarms with api-4xx in alarm state.

![L5-18](../../screenshots/L5-18-lima-alarm-api-4xx-berstatus-in.jpg)

**L5-19.** Graph and history of the api-4xx alarm (UTC).

![L5-19](../../screenshots/L5-19-grafik-dan-riwayat-alarm-api-4xx.jpg)

**L5-20.** Email of the api-4xx alarm.

![L5-20](../../screenshots/L5-20-email-alarm-api-4xx.jpg)

**L5-21.** Dashboard during the load test shows the spike in count and 4xx.

![L5-21](../../screenshots/L5-21-dashboard-pada-rentang-load-test-memperlihatkan.jpg)

**L5-22.** Requests served by the events function per minute: 45 and 121.

![L5-22](../../screenshots/L5-22-jumlah-permintaan-yang-dilayani-fungsi-events.jpg)

**L5-23.** Throttle restored and GET /events returns 200.

![L5-23](../../screenshots/L5-23-throttle-dikembalikan-dan-get-events-menjawab.jpg)
