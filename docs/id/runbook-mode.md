# Mode hemat dan mode presentasi

Prosedur ini rencana. **Belum dijalankan dan tidak dibuktikan di proyek ini.**

## Mode hemat
1. Hapus record alias `app`.
2. Hapus ALB (biaya per jam berhenti).
3. Stop `web-1` dan `web-2`. Jangan terminate. Volume EBS tetap ditagih.

## Mode presentasi
1. Start kedua EC2 dan tunggu status check.
2. Buat ulang ALB (listener 443 dengan sertifikat ACM, redirect 80, aturan `/maintenance`) ke target group.
3. Buat ulang alias `app` ke ALB baru.
4. Pastikan target healthy, `/healthz` 200, dan `/status` API normal.
5. Periksa alarm, karena alarm healthy host akan berubah selama mode hemat.
