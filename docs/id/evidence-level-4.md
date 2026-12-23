# Bukti Level 4: ALB dan domain frontend

Data sensitif ditutup kotak hitam.

**L4-01.** Resource map VPC: dua subnet publik di ap-southeast-3a dan 3b, route table publik, dan internet gateway.

![L4-01](../../screenshots/L4-01-resource-map-vpc-dua-subnet-publik.jpg)

**L4-02.** Pembuatan alb-sg: HTTP 80 dan HTTPS 443 dari mana saja.

![L4-02](../../screenshots/L4-02-pembuatan-alb-sg-http-80-dan.jpg)

**L4-03.** Pembuatan web-sg: HTTP 80 hanya dari sumber alb-sg, tanpa aturan port 22.

![L4-03](../../screenshots/L4-03-pembuatan-web-sg-http-80-hanya.jpg)

**L4-04.** web-1 dan web-2 berstatus Running di dua AZ berbeda.

![L4-04](../../screenshots/L4-04-web-1-dan-web-2-berstatus.jpg)

**L4-05.** curl localhost/healthz lewat Session Manager mengembalikan 200 dengan header X-Served-By.

![L4-05](../../screenshots/L4-05-curl-localhost-healthz-lewat-session-manager.jpg)

**L4-06.** Health check /healthz: healthy 2, unhealthy 2, timeout 5 detik, interval 10 detik.

![L4-06](../../screenshots/L4-06-health-check-healthz-healthy-2-unhealthy.jpg)

**L4-07.** Kedua target berstatus healthy.

![L4-07](../../screenshots/L4-07-kedua-target-berstatus-healthy.jpg)

**L4-08.** Listener 443 meneruskan ke target group dengan sertifikat ACM, listener 80 redirect 301.

![L4-08](../../screenshots/L4-08-listener-443-meneruskan-ke-target-group.jpg)

**L4-09.** Listener rule /maintenance mengembalikan respons tetap 503.

![L4-09](../../screenshots/L4-09-listener-rule-maintenance-mengembalikan-respons-tetap.jpg)

**L4-10.** Halaman /maintenance menampilkan pesan pemeliharaan.

![L4-10](../../screenshots/L4-10-halaman-maintenance-menampilkan-pesan-pemeliharaan.jpg)

**L4-11.** Record alias app.indrwjyn.my.id di Route 53.

![L4-11](../../screenshots/L4-11-record-alias-app-indrwjyn-my-id.jpg)

**L4-12.** Akses HTTP dialihkan ke HTTPS dengan status 301.

![L4-12](../../screenshots/L4-12-akses-http-dialihkan-ke-https-dengan.jpg)

**L4-13.** Delapan permintaan ke /healthz dijawab bergantian oleh ip-10-0-1-66 dan ip-10-0-2-113.

![L4-13](../../screenshots/L4-13-alb-round-robin.jpg)

**L4-14.** Pengguna peserta1 sudah masuk dan melihat daftar kegiatan.

![L4-14](../../screenshots/L4-14-pengguna-peserta1-sudah-masuk-dan-melihat.jpg)

**L4-15.** Pendaftaran Lomba Karya Tulis Ilmiah berhasil.

![L4-15](../../screenshots/L4-15-pendaftaran-lomba-karya-tulis-ilmiah-berhasil.jpg)

**L4-16.** Email konfirmasi pendaftaran diterima (tautan berisi alamat email disamarkan).

![L4-16](../../screenshots/L4-16-email-konfirmasi-pendaftaran-diterima-tautan-berisi.jpg)

**L4-17.** web-1 Stopped dan web-2 Running.

![L4-17](../../screenshots/L4-17-web-1-stopped-dan-web-2.jpg)

**L4-18.** Target group saat gangguan: 1 healthy dan 1 unused.

![L4-18](../../screenshots/L4-18-target-group-saat-gangguan-1-healthy.jpg)

**L4-19.** Loop curl selama gangguan, terlihat dua 502 dan dua 504.

![L4-19](../../screenshots/L4-19-failover-curl-loop.jpg)

**L4-20.** web-1 dinyalakan lagi dan kedua target kembali healthy.

![L4-20](../../screenshots/L4-20-web-1-dinyalakan-lagi-dan-kedua.jpg)

**L4-21.** Footer halaman menampilkan nama server yang melayani.

![L4-21](../../screenshots/L4-21-footer-halaman-menampilkan-nama-server-yang.jpg)
