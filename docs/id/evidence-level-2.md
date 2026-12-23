# Bukti Level 2: Cognito, pendaftaran aman, domain API

Data sensitif ditutup kotak hitam.

**L2-01.** uv run pytest -m "level1 or level2": 31 tes lulus.

![L2-01](../../screenshots/L2-01-uv-run-pytest-m-level1-or.jpg)

**L2-02.** race_test.py --local: 10 sukses, 40 ditolak, PASS.

![L2-02](../../screenshots/L2-02-race-test-lokal-pass.jpg)

**L2-03.** Dengan kondisi lumpuh, 50 pendaftaran lolos dari kuota 10: FAIL: oversold!

![L2-03](../../screenshots/L2-03-race-test-oversold.jpg)

**L2-04.** Setelah kondisi dikembalikan, race test lokal kembali PASS.

![L2-04](../../screenshots/L2-04-setelah-kondisi-dikembalikan-race-test-lokal.jpg)

**L2-05.** User pool ce-l200240003-users.

![L2-05](../../screenshots/L2-05-user-pool-ce-users.jpg)

**L2-06.** App client ce-l200240003-web tanpa client secret.

![L2-06](../../screenshots/L2-06-app-client-ce-web-tanpa-client.jpg)

**L2-07.** Authentication flows dengan ALLOW_USER_PASSWORD_AUTH dicentang.

![L2-07](../../screenshots/L2-07-authentication-flows-dengan-allow-user-password.jpg)

**L2-08.** Grup panitia dan peserta.

![L2-08](../../screenshots/L2-08-grup-panitia-dan-peserta.jpg)

**L2-09.** Pengguna uji berstatus Confirmed.

![L2-09](../../screenshots/L2-09-pengguna-uji-berstatus-confirmed.jpg)

**L2-10.** Inline policy role register pada Level 2, tanpa izin SQS.

![L2-10](../../screenshots/L2-10-inline-policy-role-register-pada-level.jpg)

**L2-11.** Role ce-l200240003-register-role dengan dua policy.

![L2-11](../../screenshots/L2-11-role-ce-register-role-dengan-dua.jpg)

**L2-12.** Fungsi events dengan REQUIRE_AUTH=true.

![L2-12](../../screenshots/L2-12-fungsi-events-dengan-require-auth-true.jpg)

**L2-13.** Authorizer ce-l200240003-cognito: issuer dari user pool dan audience berupa client ID.

![L2-13](../../screenshots/L2-13-authorizer-ce-cognito-issuer-dari-user.jpg)

**L2-14.** Authorizer terpasang pada POST /events, POST /events/{id}/register, dan GET /me/registrations. Rute GET lain tetap publik.

![L2-14](../../screenshots/L2-14-authorizer-terpasang-pada-post-events-post.jpg)

**L2-15.** Hasil uji: 401 tanpa token, 403 peserta, 201 panitia, 201 pendaftaran, 409 already_registered, dan daftar pendaftaran saya. Token hanya muncul sebagai nama variabel.

![L2-15](../../screenshots/L2-15-uji-token-401-403-201-409.jpg)

**L2-16.** race_test.py terhadap fungsi di AWS (event e-race-b8237d): 10 sukses, 40 quota_full, PASS.

![L2-16](../../screenshots/L2-16-race-test-aws-pass.jpg)

**L2-17.** Item kegiatan uji di DynamoDB: registered = 10 sama dengan quota = 10.

![L2-17](../../screenshots/L2-17-item-kegiatan-uji-di-dynamodb-registered.jpg)

**L2-18.** Logs Insights: 40 baris registration_rejected_quota cocok untuk event tersebut.

![L2-18](../../screenshots/L2-18-logs-insights-40-baris-registration-rejected.jpg)

**L2-19.** Item kegiatan uji dibersihkan setelah bukti diambil.

![L2-19](../../screenshots/L2-19-item-kegiatan-uji-dibersihkan-setelah-bukti.jpg)

**L2-20.** Pembuatan custom domain api.indrwjyn.my.id (regional, TLS 1.2, sertifikat ACM Level 0).

![L2-20](../../screenshots/L2-20-pembuatan-custom-domain-api-indrwjyn-my.jpg)

**L2-21.** Custom domain berstatus Available.

![L2-21](../../screenshots/L2-21-custom-domain-berstatus-available.jpg)

**L2-22.** Record api.indrwjyn.my.id tampil di hosted zone.

![L2-22](../../screenshots/L2-22-record-api-indrwjyn-my-id-tampil.jpg)

**L2-23.** nslookup dan curl /status lewat domain sendiri: api_level 2.

![L2-23](../../screenshots/L2-23-nslookup-dan-curl-status-lewat-domain.jpg)

**L2-24.** CORS: origin hanya https://app.indrwjyn.my.id.

![L2-24](../../screenshots/L2-24-cors-origin-hanya-https-app-indrwjyn.jpg)

**L2-25.** Throttling default stage: rate 50, burst 100.

![L2-25](../../screenshots/L2-25-throttling-default-stage-rate-50-burst.jpg)

**L2-26.** Throttling rute pendaftaran diatur lewat CLI: rate 20, burst 40.

![L2-26](../../screenshots/L2-26-throttling-rute-pendaftaran-diatur-lewat-cli.jpg)

**L2-27.** Endpoint bawaan API dinonaktifkan (Default endpoint: Disabled).

![L2-27](../../screenshots/L2-27-endpoint-bawaan-api-dinonaktifkan-default-endpoint.jpg)

**L2-28.** Pendaftaran akun dari frontend lokal: kode verifikasi dikirim ke email.

![L2-28](../../screenshots/L2-28-pendaftaran-akun-dari-frontend-lokal-kode.jpg)

**L2-29.** Pengguna sudah masuk dan berhasil mendaftar ke satu kegiatan.

![L2-29](../../screenshots/L2-29-pengguna-sudah-masuk-dan-berhasil-mendaftar.jpg)

**L2-30.** Audience diubah menjadi salah123.

![L2-30](../../screenshots/L2-30-audience-diubah-menjadi-salah123.jpg)

**L2-31.** Respons 401 Unauthorized.

![L2-31](../../screenshots/L2-31-respons-401-unauthorized.jpg)

**L2-32.** Log group register: tidak ada log baru selama authorizer rusak.

![L2-32](../../screenshots/L2-32-log-group-register-tidak-ada-log.jpg)

**L2-33.** Setelah diperbaiki, respons kembali 409 already_registered.

![L2-33](../../screenshots/L2-33-setelah-diperbaiki-respons-kembali-409-already.jpg)

**L2-34.** Allow-Headers hanya berisi content-type.

![L2-34](../../screenshots/L2-34-allow-headers-hanya-berisi-content-type.jpg)

**L2-35.** Konsol jaringan browser menampilkan CORS error pada events dan registrations.

![L2-35](../../screenshots/L2-35-konsol-jaringan-browser-menampilkan-cors-error.jpg)

**L2-36.** CORS diperbaiki: content-type dan authorization, origin hanya app.indrwjyn.my.id.

![L2-36](../../screenshots/L2-36-cors-diperbaiki-content-type-dan-authorization.jpg)
