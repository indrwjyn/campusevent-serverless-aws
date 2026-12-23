# Bukti Level 1: DynamoDB, Lambda, API Gateway

Data sensitif ditutup kotak hitam.

**L1-01.** Tes lokal level 1: 17 tes lulus, termasuk test_list_never_uses_scan.

![L1-01](../../screenshots/L1-01-tes-lokal-level-1-17-tes.jpg)

**L1-02.** Tabel ce-l200240003-table (PK dan SK String, on-demand) berstatus Active.

![L1-02](../../screenshots/L1-02-tabel-ce-table-pk-dan-sk.jpg)

**L1-03.** Indeks GSI1 berstatus Active.

![L1-03](../../screenshots/L1-03-indeks-gsi1-berstatus-active.jpg)

**L1-04.** Role ce-l200240003-events-role dengan dua policy (bawaan untuk log dan ce-dynamodb-access).

![L1-04](../../screenshots/L1-04-role-ce-events-role-dengan-dua.jpg)

**L1-05.** Isi inline policy ce-dynamodb-access: tiga aksi pada ARN tabel dan indeks GSI1.

![L1-05](../../screenshots/L1-05-isi-inline-policy-ce-dynamodb-access.jpg)

**L1-06.** Pengemasan kode dengan scripts/package.py: delapan berkas berada di dalam folder lambdas/ pada zip.

![L1-06](../../screenshots/L1-06-pengemasan-kode-dengan-scripts-package-py.jpg)

**L1-07.** Pembuatan fungsi ce-l200240003-events (Python 3.12, role khusus, tag project).

![L1-07](../../screenshots/L1-07-pembuatan-fungsi-ce-events-python-3.jpg)

**L1-08.** Environment variables fungsi events (TABLE_NAME dan GROUP_NAME).

![L1-08](../../screenshots/L1-08-environment-variables-fungsi-events-table-name.jpg)

**L1-09.** Uji fungsi events: statusCode 200 dan log JSON events_listed.

![L1-09](../../screenshots/L1-09-uji-fungsi-events-statuscode-200-dan.jpg)

**L1-10.** Uji fungsi status: statusCode 200 dengan nama grup l200240003 dan region ap-southeast-3.

![L1-10](../../screenshots/L1-10-uji-fungsi-status-statuscode-200-dengan.jpg)

**L1-11.** Konfigurasi empat rute HTTP API dan integrasi Lambda-nya.

![L1-11](../../screenshots/L1-11-konfigurasi-empat-rute-http-api-dan.jpg)

**L1-12.** Daftar rute pada API Gateway.

![L1-12](../../screenshots/L1-12-daftar-rute-pada-api-gateway.jpg)

**L1-13.** Pengaturan CORS pada API Gateway.

![L1-13](../../screenshots/L1-13-pengaturan-cors-pada-api-gateway.jpg)

**L1-14.** Endpoint /status dibuka dari browser dan mengembalikan JSON.

![L1-14](../../screenshots/L1-14-endpoint-status-dibuka-dari-browser-dan.jpg)

**L1-15.** Identitas CLI: sesi role AccountFullAccessRole, bukan root.

![L1-15](../../screenshots/L1-15-identitas-cli-sesi-role-accountfullaccessrole-bukan.jpg)

**L1-16.** Data contoh dimasukkan dengan scripts/seed.py.

![L1-16](../../screenshots/L1-16-data-contoh-dimasukkan-dengan-scripts-seed.jpg)

**L1-17.** Item kegiatan hasil seed di tabel DynamoDB (kolom PK, SK, GSI1PK, GSI1SK).

![L1-17](../../screenshots/L1-17-item-kegiatan-hasil-seed-di-tabel.jpg)

**L1-18.** Uji curl: /status, /events, dan /events/e-102 berhasil, kegiatan yang tidak ada mengembalikan 404.

![L1-18](../../screenshots/L1-18-uji-curl-status-events-dan-events.jpg)

**L1-19.** Uji POST /events: data valid menghasilkan 201, data tidak valid menghasilkan 400.

![L1-19](../../screenshots/L1-19-uji-post-events-data-valid-menghasilkan.jpg)

**L1-20.** Log fungsi berformat JSON dengan request_id pada tiap baris.

![L1-20](../../screenshots/L1-20-log-fungsi-berformat-json-dengan-request.jpg)

**L1-21.** Policy dirusak: hanya GetItem dan PutItem yang tersisa.

![L1-21](../../screenshots/L1-21-policy-dirusak-hanya-getitem-dan-putitem.jpg)

**L1-22.** GET /events mengembalikan 500 setelah policy dirusak.

![L1-22](../../screenshots/L1-22-get-events-mengembalikan-500-setelah-policy.jpg)

**L1-23.** Logs Insights menemukan AccessDeniedException pada aksi dynamodb:Query.

![L1-23](../../screenshots/L1-23-logs-insights-menemukan-accessdeniedexception-pada-aksi.jpg)

**L1-24.** Policy diperbaiki dengan mengembalikan dynamodb:Query.

![L1-24](../../screenshots/L1-24-policy-diperbaiki-dengan-mengembalikan-dynamodb-query.jpg)

**L1-25.** GET /events kembali berhasil setelah perbaikan.

![L1-25](../../screenshots/L1-25-get-events-kembali-berhasil-setelah-perbaikan.jpg)
