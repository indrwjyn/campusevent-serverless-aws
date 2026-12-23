# Bukti Level 3: SQS, SNS, EventBridge

Data sensitif ditutup kotak hitam.

**L3-01.** uv run pytest: 42 tes lulus, termasuk tes level 3.

![L3-01](../../screenshots/L3-01-uv-run-pytest-42-tes-lulus.jpg)

**L3-02.** Antrean utama dengan visibility timeout 60 detik.

![L3-02](../../screenshots/L3-02-antrean-utama-dengan-visibility-timeout-60.jpg)

**L3-03.** Dead-letter queue aktif dengan maximum receives 3.

![L3-03](../../screenshots/L3-03-dead-letter-queue-aktif-dengan-maximum.jpg)

**L3-04.** DLQ ce-l200240003-registrations-dlq (berisi 1 pesan saat latihan).

![L3-04](../../screenshots/L3-04-dlq-ce-registrations-dlq-berisi-1.jpg)

**L3-05.** Langganan email pada topik SNS berstatus Confirmed (alamat disamarkan).

![L3-05](../../screenshots/L3-05-langganan-email-pada-topik-sns-berstatus.jpg)

**L3-06.** Ringkasan policy ce-notifier-access: DynamoDB, SNS, dan SQS pada resource spesifik.

![L3-06](../../screenshots/L3-06-ringkasan-policy-ce-notifier-access-dynamodb.jpg)

**L3-07.** Policy reminder: GetItem dan Query pada tabel, sns:Publish pada satu topik.

![L3-07](../../screenshots/L3-07-policy-reminder-getitem-dan-query-pada.jpg)

**L3-08.** Role register ditambah izin tulis ke antrean registrations (sqs:SendMessage).

![L3-08](../../screenshots/L3-08-role-register-ditambah-izin-tulis-ke.jpg)

**L3-09.** Environment variables notifier.

![L3-09](../../screenshots/L3-09-environment-variables-notifier.jpg)

**L3-10.** Trigger SQS dengan batch size 5 dan Report batch item failures.

![L3-10](../../screenshots/L3-10-trigger-sqs-dengan-batch-size-5.jpg)

**L3-11.** Fungsi register dengan QUEUE_URL.

![L3-11](../../screenshots/L3-11-fungsi-register-dengan-queue-url.jpg)

**L3-12.** /status menampilkan api_level 3 dengan queue true.

![L3-12](../../screenshots/L3-12-status-menampilkan-api-level-3-dengan.jpg)

**L3-13.** Email Pendaftaran dikonfirmasi (bagian berisi alamat email dipotong).

![L3-13](../../screenshots/L3-13-email-pendaftaran-dikonfirmasi-bagian-berisi-alamat.jpg)

**L3-14.** Logs Insights pada notifier: satu catatan notification_sent cocok.

![L3-14](../../screenshots/L3-14-logs-insights-pada-notifier-satu-catatan.jpg)

**L3-15.** Target jadwal: fungsi reminder dengan payload event_id e-102.

![L3-15](../../screenshots/L3-15-target-jadwal-fungsi-reminder-dengan-payload.jpg)

**L3-16.** Ringkasan jadwal sekali jalan pukul 17:50 WIB, action after completion DELETE.

![L3-16](../../screenshots/L3-16-ringkasan-jadwal-sekali-jalan-pukul-17.jpg)

**L3-17.** Jadwal ce-l200240003-reminder-e-102 berstatus Enabled sebelum berjalan.

![L3-17](../../screenshots/L3-17-jadwal-ce-reminder-e-102-berstatus.jpg)

**L3-18.** Email pengingat tiba pukul 17:50 dengan jumlah peserta terdaftar 2.

![L3-18](../../screenshots/L3-18-email-pengingat-tiba-pukul-17-50.jpg)

**L3-19.** Logs Insights pada reminder: satu catatan reminder_sent cocok.

![L3-19](../../screenshots/L3-19-logs-insights-pada-reminder-satu-catatan.jpg)

**L3-20.** Daftar jadwal kosong setelah jadwal selesai dan terhapus otomatis.

![L3-20](../../screenshots/L3-20-daftar-jadwal-kosong-setelah-jadwal-selesai.jpg)

**L3-21.** Sakelar latihan SIMULATE_FAILURE=true.

![L3-21](../../screenshots/L3-21-sakelar-latihan-simulate-failure-true.jpg)

**L3-22.** Query log notification_failed.

![L3-22](../../screenshots/L3-22-query-log-notification-failed.jpg)

**L3-23.** Tiga baris notification_failed (RuntimeError).

![L3-23](../../screenshots/L3-23-tiga-baris-notification-failed-runtimeerror.jpg)

**L3-24.** Pengaturan DLQ redrive ke antrean sumber.

![L3-24](../../screenshots/L3-24-pengaturan-dlq-redrive-ke-antrean-sumber.jpg)

**L3-25.** Tugas redrive berstatus Successfully completed.

![L3-25](../../screenshots/L3-25-tugas-redrive-berstatus-successfully-completed.jpg)

**L3-26.** DLQ kembali kosong.

![L3-26](../../screenshots/L3-26-dlq-kembali-kosong.jpg)

**L3-27.** Email konfirmasi Lomba Karya Tulis Ilmiah tiba setelah redrive (alamat dipotong).

![L3-27](../../screenshots/L3-27-email-konfirmasi-lomba-karya-tulis-ilmiah.jpg)

**L3-28.** Log notification_sent untuk e-103.

![L3-28](../../screenshots/L3-28-log-notification-sent-untuk-e-103.jpg)
