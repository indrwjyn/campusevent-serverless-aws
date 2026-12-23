# Latihan rusakkan lalu perbaiki (WIB)

## IAM: dynamodb:Query dihapus (10 Desember)
22:47 policy diubah, 22:49 `GET /events` 500, 22:52 AccessDeniedException ditemukan di Logs Insights, 23:35 aksi dikembalikan, 23:42 berhasil.
Penyebab: role fungsi events tidak lagi boleh Query pada GSI1.

## Authorizer: audience salah (13 Desember)
22:13 audience `salah123`, 401. 22:15 tidak ada log baru di register. 22:17 dikembalikan. 22:18 sampai ke Lambda lagi (409).
Penyebab: API Gateway menolak token sebelum fungsi dipanggil.

## CORS tanpa header Authorization (13 Desember)
22:39 header dihapus, browser memblokir preflight, curl tetap 200. 22:48 dikembalikan. CORS ditegakkan browser, bukan pengaman server.

## DLQ dan redrive (16 Desember)
20:51 `SIMULATE_FAILURE=true`, 20:52 sampai 20:55 tiga `notification_failed`, 21:01 DLQ 1 pesan, 21:04 dimatikan, 21:05 redrive, 21:06 email tiba.

## Failover (20 Desember)
11:20 web-1 Stopped, 11:21 target 1 healthy dan 1 unused, 11:22 kembali 200 (total dua 502 dan dua 504), 11:31 dua target healthy. Jam adalah jam screenshot.

## Insiden kuota habis (20 Desember)
17:32 race test, alarm register-errors dan quota-rejections aktif. 10 sukses, 38 quota_full, 2 respons 500. 17:42 data uji dibersihkan.

## Insiden server mati (20 Desember)
14:04 web-1 dihentikan, 14:07 alarm, 14:18 OK.

## Insiden beban tinggi (22 Desember)
06:48 throttle `GET /events` 5/5, 06:52 load test 60 detik 30 worker, 06:53:59 alarm api-4xx (80 detik), 07:08 throttle kembali 50/100.
Penyebab 4xx: throttle. Penyebab 143 respons 503 belum dipastikan.

## Runbook alarm dlq-not-empty
1. Jangan Purge. Lihat jumlah pesan di DLQ.
2. Cari `notification_failed` di log notifier.
3. Cek `SIMULATE_FAILURE`, `TOPIC_ARN`, izin role, dan status langganan SNS.
4. Jika fungsi sempat timeout, cek item `NOTIF#<user_id>`.
5. Start DLQ redrive, pastikan `notification_sent` dan DLQ 0.
