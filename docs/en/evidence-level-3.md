# Level 3 evidence: SQS, SNS, EventBridge

Sensitive data is covered with black boxes. Console and UI text is as captured.

**L3-01.** All tests: 42 passed, including Level 3.

![L3-01](../../screenshots/L3-01-uv-run-pytest-42-tes-lulus.jpg)

**L3-02.** Main queue with a 60 second visibility timeout.

![L3-02](../../screenshots/L3-02-antrean-utama-dengan-visibility-timeout-60.jpg)

**L3-03.** Dead-letter queue with maximum receives of 3.

![L3-03](../../screenshots/L3-03-dead-letter-queue-aktif-dengan-maximum.jpg)

**L3-04.** The DLQ holding one message during the exercise.

![L3-04](../../screenshots/L3-04-dlq-ce-registrations-dlq-berisi-1.jpg)

**L3-05.** The SNS email subscription is Confirmed.

![L3-05](../../screenshots/L3-05-langganan-email-pada-topik-sns-berstatus.jpg)

**L3-06.** Policy summary of the notifier role on specific resources.

![L3-06](../../screenshots/L3-06-ringkasan-policy-ce-notifier-access-dynamodb.jpg)

**L3-07.** Policy of the reminder role.

![L3-07](../../screenshots/L3-07-policy-reminder-getitem-dan-query-pada.jpg)

**L3-08.** sqs:SendMessage added to the register role.

![L3-08](../../screenshots/L3-08-role-register-ditambah-izin-tulis-ke.jpg)

**L3-09.** Environment variables of the notifier.

![L3-09](../../screenshots/L3-09-environment-variables-notifier.jpg)

**L3-10.** SQS trigger with batch size 5 and partial batch failure reporting.

![L3-10](../../screenshots/L3-10-trigger-sqs-dengan-batch-size-5.jpg)

**L3-11.** The register function with QUEUE_URL.

![L3-11](../../screenshots/L3-11-fungsi-register-dengan-queue-url.jpg)

**L3-12.** /status shows api_level 3 with queue enabled.

![L3-12](../../screenshots/L3-12-status-menampilkan-api-level-3-dengan.jpg)

**L3-13.** The registration confirmation email (address hidden).

![L3-13](../../screenshots/L3-13-email-pendaftaran-dikonfirmasi-bagian-berisi-alamat.jpg)

**L3-14.** Logs Insights on the notifier: one notification_sent record.

![L3-14](../../screenshots/L3-14-logs-insights-pada-notifier-satu-catatan.jpg)

**L3-15.** Schedule target: the reminder function with an event_id payload.

![L3-15](../../screenshots/L3-15-target-jadwal-fungsi-reminder-dengan-payload.jpg)

**L3-16.** One-time schedule summary with deletion after completion.

![L3-16](../../screenshots/L3-16-ringkasan-jadwal-sekali-jalan-pukul-17.jpg)

**L3-17.** The schedule is Enabled before it runs.

![L3-17](../../screenshots/L3-17-jadwal-ce-reminder-e-102-berstatus.jpg)

**L3-18.** The reminder email arrives with the number of registrants.

![L3-18](../../screenshots/L3-18-email-pengingat-tiba-pukul-17-50.jpg)

**L3-19.** Logs Insights on the reminder: one reminder_sent record.

![L3-19](../../screenshots/L3-19-logs-insights-pada-reminder-satu-catatan.jpg)

**L3-20.** The schedule list is empty after the schedule finished.

![L3-20](../../screenshots/L3-20-daftar-jadwal-kosong-setelah-jadwal-selesai.jpg)

**L3-21.** Exercise switch SIMULATE_FAILURE=true.

![L3-21](../../screenshots/L3-21-sakelar-latihan-simulate-failure-true.jpg)

**L3-22.** Query for notification_failed.

![L3-22](../../screenshots/L3-22-query-log-notification-failed.jpg)

**L3-23.** Three notification_failed lines.

![L3-23](../../screenshots/L3-23-tiga-baris-notification-failed-runtimeerror.jpg)

**L3-24.** Configuring DLQ redrive to the source queue.

![L3-24](../../screenshots/L3-24-pengaturan-dlq-redrive-ke-antrean-sumber.jpg)

**L3-25.** The redrive task completed successfully.

![L3-25](../../screenshots/L3-25-tugas-redrive-berstatus-successfully-completed.jpg)

**L3-26.** The DLQ is empty again.

![L3-26](../../screenshots/L3-26-dlq-kembali-kosong.jpg)

**L3-27.** The confirmation email arrives after redrive (address hidden).

![L3-27](../../screenshots/L3-27-email-konfirmasi-lomba-karya-tulis-ilmiah.jpg)

**L3-28.** notification_sent log after redrive.

![L3-28](../../screenshots/L3-28-log-notification-sent-untuk-e-103.jpg)
