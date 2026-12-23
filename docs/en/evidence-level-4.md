# Level 4 evidence: ALB and frontend domain

Sensitive data is covered with black boxes. Console and UI text is as captured.

**L4-01.** VPC resource map with two public subnets in two AZs.

![L4-01](../../screenshots/L4-01-resource-map-vpc-dua-subnet-publik.jpg)

**L4-02.** ALB security group: ports 80 and 443 from anywhere.

![L4-02](../../screenshots/L4-02-pembuatan-alb-sg-http-80-dan.jpg)

**L4-03.** Web security group: port 80 only from the ALB group, no port 22.

![L4-03](../../screenshots/L4-03-pembuatan-web-sg-http-80-hanya.jpg)

**L4-04.** web-1 and web-2 running in different AZs.

![L4-04](../../screenshots/L4-04-web-1-dan-web-2-berstatus.jpg)

**L4-05.** Health check through Session Manager returns 200 with X-Served-By.

![L4-05](../../screenshots/L4-05-curl-localhost-healthz-lewat-session-manager.jpg)

**L4-06.** Health check settings on /healthz.

![L4-06](../../screenshots/L4-06-health-check-healthz-healthy-2-unhealthy.jpg)

**L4-07.** Both targets healthy.

![L4-07](../../screenshots/L4-07-kedua-target-berstatus-healthy.jpg)

**L4-08.** Listener 443 forwards with an ACM certificate and listener 80 redirects.

![L4-08](../../screenshots/L4-08-listener-443-meneruskan-ke-target-group.jpg)

**L4-09.** A listener rule returns a fixed 503 for /maintenance.

![L4-09](../../screenshots/L4-09-listener-rule-maintenance-mengembalikan-respons-tetap.jpg)

**L4-10.** The maintenance page.

![L4-10](../../screenshots/L4-10-halaman-maintenance-menampilkan-pesan-pemeliharaan.jpg)

**L4-11.** The app alias record in Route 53.

![L4-11](../../screenshots/L4-11-record-alias-app-indrwjyn-my-id.jpg)

**L4-12.** HTTP is redirected to HTTPS with 301.

![L4-12](../../screenshots/L4-12-akses-http-dialihkan-ke-https-dengan.jpg)

**L4-13.** Eight requests are answered alternately by both servers.

![L4-13](../../screenshots/L4-13-alb-round-robin.jpg)

**L4-14.** A participant sees the event list.

![L4-14](../../screenshots/L4-14-pengguna-peserta1-sudah-masuk-dan-melihat.jpg)

**L4-15.** A registration succeeds through the public frontend.

![L4-15](../../screenshots/L4-15-pendaftaran-lomba-karya-tulis-ilmiah-berhasil.jpg)

**L4-16.** The confirmation email (link with address hidden).

![L4-16](../../screenshots/L4-16-email-konfirmasi-pendaftaran-diterima-tautan-berisi.jpg)

**L4-17.** Failover exercise: web-1 Stopped and web-2 Running.

![L4-17](../../screenshots/L4-17-web-1-stopped-dan-web-2.jpg)

**L4-18.** Target group during the outage: one healthy and one unused.

![L4-18](../../screenshots/L4-18-target-group-saat-gangguan-1-healthy.jpg)

**L4-19.** curl loop during the outage shows two 502 and two 504 responses.

![L4-19](../../screenshots/L4-19-failover-curl-loop.jpg)

**L4-20.** web-1 started again and both targets healthy.

![L4-20](../../screenshots/L4-20-web-1-dinyalakan-lagi-dan-kedua.jpg)

**L4-21.** The page footer shows which server answered.

![L4-21](../../screenshots/L4-21-footer-halaman-menampilkan-nama-server-yang.jpg)
