# Level 2 evidence: Cognito, safe registration, API domain

Sensitive data is covered with black boxes. Console and UI text is as captured.

**L2-01.** Local tests for Level 1 and 2: 31 passed.

![L2-01](../../screenshots/L2-01-uv-run-pytest-m-level1-or.jpg)

**L2-02.** Local race test: 10 succeed, 40 rejected, PASS.

![L2-02](../../screenshots/L2-02-race-test-lokal-pass.jpg)

**L2-03.** With the quota condition deliberately disabled, 50 registrations pass a quota of 10 (oversold).

![L2-03](../../screenshots/L2-03-race-test-oversold.jpg)

**L2-04.** After restoring the condition the local race test passes again.

![L2-04](../../screenshots/L2-04-setelah-kondisi-dikembalikan-race-test-lokal.jpg)

**L2-05.** The Cognito user pool.

![L2-05](../../screenshots/L2-05-user-pool-ce-users.jpg)

**L2-06.** The app client without a client secret.

![L2-06](../../screenshots/L2-06-app-client-ce-web-tanpa-client.jpg)

**L2-07.** ALLOW_USER_PASSWORD_AUTH enabled in authentication flows.

![L2-07](../../screenshots/L2-07-authentication-flows-dengan-allow-user-password.jpg)

**L2-08.** The panitia (organizer) and peserta (participant) groups.

![L2-08](../../screenshots/L2-08-grup-panitia-dan-peserta.jpg)

**L2-09.** Test users in Confirmed state.

![L2-09](../../screenshots/L2-09-pengguna-uji-berstatus-confirmed.jpg)

**L2-10.** Inline policy of the register role at Level 2, without SQS permissions.

![L2-10](../../screenshots/L2-10-inline-policy-role-register-pada-level.jpg)

**L2-11.** The register role with two policies.

![L2-11](../../screenshots/L2-11-role-ce-register-role-dengan-dua.jpg)

**L2-12.** The events function with REQUIRE_AUTH=true.

![L2-12](../../screenshots/L2-12-fungsi-events-dengan-require-auth-true.jpg)

**L2-13.** JWT authorizer with the user pool as issuer and the client ID as audience.

![L2-13](../../screenshots/L2-13-authorizer-ce-cognito-issuer-dari-user.jpg)

**L2-14.** Authorizer attached to the three protected routes while other GET routes stay public.

![L2-14](../../screenshots/L2-14-authorizer-terpasang-pada-post-events-post.jpg)

**L2-15.** Results: 401 without token, 403 for a participant, 201 for an organizer, 201 registration, 409 already_registered.

![L2-15](../../screenshots/L2-15-uji-token-401-403-201-409.jpg)

**L2-16.** Race test against AWS: 10 succeed, 40 quota_full, PASS.

![L2-16](../../screenshots/L2-16-race-test-aws-pass.jpg)

**L2-17.** The test event item in DynamoDB: registered equals quota at 10.

![L2-17](../../screenshots/L2-17-item-kegiatan-uji-di-dynamodb-registered.jpg)

**L2-18.** Logs Insights: 40 registration_rejected_quota lines for that event.

![L2-18](../../screenshots/L2-18-logs-insights-40-baris-registration-rejected.jpg)

**L2-19.** Cleaning up the test data.

![L2-19](../../screenshots/L2-19-item-kegiatan-uji-dibersihkan-setelah-bukti.jpg)

**L2-20.** Creating the custom API domain (regional, TLS 1.2).

![L2-20](../../screenshots/L2-20-pembuatan-custom-domain-api-indrwjyn-my.jpg)

**L2-21.** The custom domain is Available.

![L2-21](../../screenshots/L2-21-custom-domain-berstatus-available.jpg)

**L2-22.** The api record in the hosted zone.

![L2-22](../../screenshots/L2-22-record-api-indrwjyn-my-id-tampil.jpg)

**L2-23.** nslookup and curl of /status through the custom domain show api_level 2.

![L2-23](../../screenshots/L2-23-nslookup-dan-curl-status-lewat-domain.jpg)

**L2-24.** CORS allows only the app origin.

![L2-24](../../screenshots/L2-24-cors-origin-hanya-https-app-indrwjyn.jpg)

**L2-25.** Default stage throttling: rate 50, burst 100.

![L2-25](../../screenshots/L2-25-throttling-default-stage-rate-50-burst.jpg)

**L2-26.** Registration route throttling set from the CLI: rate 20, burst 40.

![L2-26](../../screenshots/L2-26-throttling-rute-pendaftaran-diatur-lewat-cli.jpg)

**L2-27.** The default API endpoint is disabled.

![L2-27](../../screenshots/L2-27-endpoint-bawaan-api-dinonaktifkan-default-endpoint.jpg)

**L2-28.** Sign-up from the local frontend sends a verification code.

![L2-28](../../screenshots/L2-28-pendaftaran-akun-dari-frontend-lokal-kode.jpg)

**L2-29.** A signed-in user registers for an event.

![L2-29](../../screenshots/L2-29-pengguna-sudah-masuk-dan-berhasil-mendaftar.jpg)

**L2-30.** Break-it exercise: the audience is changed to a wrong value.

![L2-30](../../screenshots/L2-30-audience-diubah-menjadi-salah123.jpg)

**L2-31.** The request returns 401 Unauthorized.

![L2-31](../../screenshots/L2-31-respons-401-unauthorized.jpg)

**L2-32.** The register log group shows no new logs while the authorizer is broken.

![L2-32](../../screenshots/L2-32-log-group-register-tidak-ada-log.jpg)

**L2-33.** After the fix the response is 409 already_registered again.

![L2-33](../../screenshots/L2-33-setelah-diperbaiki-respons-kembali-409-already.jpg)

**L2-34.** Break-it exercise: Allow-Headers only contains content-type.

![L2-34](../../screenshots/L2-34-allow-headers-hanya-berisi-content-type.jpg)

**L2-35.** The browser network panel shows CORS errors.

![L2-35](../../screenshots/L2-35-konsol-jaringan-browser-menampilkan-cors-error.jpg)

**L2-36.** CORS fixed by allowing content-type and authorization.

![L2-36](../../screenshots/L2-36-cors-diperbaiki-content-type-dan-authorization.jpg)
