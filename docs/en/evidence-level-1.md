# Level 1 evidence: DynamoDB, Lambda, API Gateway

Sensitive data is covered with black boxes. Console and UI text is as captured.

**L1-01.** Local Level 1 tests: 17 passed, including test_list_never_uses_scan.

![L1-01](../../screenshots/L1-01-tes-lokal-level-1-17-tes.jpg)

**L1-02.** The DynamoDB table (PK and SK strings, on-demand) is Active.

![L1-02](../../screenshots/L1-02-tabel-ce-table-pk-dan-sk.jpg)

**L1-03.** The GSI1 index is Active.

![L1-03](../../screenshots/L1-03-indeks-gsi1-berstatus-active.jpg)

**L1-04.** The events role with the basic execution policy and one inline policy.

![L1-04](../../screenshots/L1-04-role-ce-events-role-dengan-dua.jpg)

**L1-05.** The inline policy: three DynamoDB actions on the table and GSI1.

![L1-05](../../screenshots/L1-05-isi-inline-policy-ce-dynamodb-access.jpg)

**L1-06.** Packaging the Lambda code with scripts/package.py on Windows.

![L1-06](../../screenshots/L1-06-pengemasan-kode-dengan-scripts-package-py.jpg)

**L1-07.** Creating the events function (Python 3.12, dedicated role, project tag).

![L1-07](../../screenshots/L1-07-pembuatan-fungsi-ce-events-python-3.jpg)

**L1-08.** Environment variables of the events function.

![L1-08](../../screenshots/L1-08-environment-variables-fungsi-events-table-name.jpg)

**L1-09.** Testing the events function: status 200 and an events_listed JSON log.

![L1-09](../../screenshots/L1-09-uji-fungsi-events-statuscode-200-dan.jpg)

**L1-10.** Testing the status function: status 200 with group name and region.

![L1-10](../../screenshots/L1-10-uji-fungsi-status-statuscode-200-dengan.jpg)

**L1-11.** HTTP API routes and their Lambda integrations.

![L1-11](../../screenshots/L1-11-konfigurasi-empat-rute-http-api-dan.jpg)

**L1-12.** Route list in API Gateway.

![L1-12](../../screenshots/L1-12-daftar-rute-pada-api-gateway.jpg)

**L1-13.** CORS settings on API Gateway.

![L1-13](../../screenshots/L1-13-pengaturan-cors-pada-api-gateway.jpg)

**L1-14.** The /status endpoint opened in a browser returns JSON.

![L1-14](../../screenshots/L1-14-endpoint-status-dibuka-dari-browser-dan.jpg)

**L1-15.** CLI identity is a role session, not the root user.

![L1-15](../../screenshots/L1-15-identitas-cli-sesi-role-accountfullaccessrole-bukan.jpg)

**L1-16.** Seeding sample data.

![L1-16](../../screenshots/L1-16-data-contoh-dimasukkan-dengan-scripts-seed.jpg)

**L1-17.** Seeded event items in DynamoDB.

![L1-17](../../screenshots/L1-17-item-kegiatan-hasil-seed-di-tabel.jpg)

**L1-18.** curl tests succeed and an unknown event returns 404.

![L1-18](../../screenshots/L1-18-uji-curl-status-events-dan-events.jpg)

**L1-19.** POST /events returns 201 for valid data and 400 for invalid data.

![L1-19](../../screenshots/L1-19-uji-post-events-data-valid-menghasilkan.jpg)

**L1-20.** JSON logs with a request_id on each line.

![L1-20](../../screenshots/L1-20-log-fungsi-berformat-json-dengan-request.jpg)

**L1-21.** Break-it exercise: the policy is left with GetItem and PutItem only.

![L1-21](../../screenshots/L1-21-policy-dirusak-hanya-getitem-dan-putitem.jpg)

**L1-22.** GET /events returns 500 after the change.

![L1-22](../../screenshots/L1-22-get-events-mengembalikan-500-setelah-policy.jpg)

**L1-23.** Logs Insights finds AccessDeniedException on dynamodb:Query.

![L1-23](../../screenshots/L1-23-logs-insights-menemukan-accessdeniedexception-pada-aksi.jpg)

**L1-24.** The policy is fixed by restoring dynamodb:Query.

![L1-24](../../screenshots/L1-24-policy-diperbaiki-dengan-mengembalikan-dynamodb-query.jpg)

**L1-25.** GET /events works again.

![L1-25](../../screenshots/L1-25-get-events-kembali-berhasil-setelah-perbaikan.jpg)
