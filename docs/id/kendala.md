# Kendala nyata dan penanganannya

| Kendala | Penyebab | Penanganan |
|---|---|---|
| Sid IAM dengan garis bawah ditolak konsol | Sid tidak boleh memakai garis bawah | Sid ditulis tanpa garis bawah |
| Race test pertama gagal `TooManyRequestsException` | Batas concurrency Lambda akun baru hanya 10 | Retry adaptif di skrip uji. Kuota akun tidak dinaikkan |
| Respons 500 `TransactionCanceledException` saat beban serentak | Hampir pasti TransactionConflict. Alasannya tidak dilihat di log | Belum diperbaiki di kode. Usulan: retry dengan jeda acak dan catat CancellationReasons |
| `GET /events` 500 pada latihan IAM | `dynamodb:Query` sengaja dihapus | Ditemukan dalam 5 menit lewat Logs Insights, pulih penuh 55 menit kemudian (termasuk jeda pengerjaan) |
| Perintah `zip` tidak ada di Windows | Skrip bawaan memakai `zip` | [scripts/package.py](../../scripts/package.py) |
| Load test menghasilkan 143 respons 503 | Belum dipastikan | Belum ditangani. Usulan: alarm 5xx |
| Role EventBridge Scheduler tidak memuat nama kelompok | Dibuat otomatis oleh konsol | Dicatat sebagai keterbatasan |
