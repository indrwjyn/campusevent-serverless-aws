# Level 0 evidence: Domain, DNS and certificate

Sensitive data is covered with black boxes. Console and UI text is as captured.

**L0-01.** Route 53 hosted zone for indrwjyn.my.id with NS and SOA records.

![L0-01](../../screenshots/L0-01-hosted-zone-indrwjyn-my-id-berhasil.jpg)

**L0-02.** nslookup on two resolvers returns the four awsdns nameservers, so delegation is live.

![L0-02](../../screenshots/L0-02-nslookup-tipe-ns-lewat-dua-resolver.jpg)

**L0-03.** Requesting a public certificate for the apex and wildcard names with DNS validation.

![L0-03](../../screenshots/L0-03-permintaan-sertifikat-publik-untuk-indrwjyn-my.jpg)

**L0-04.** The certificate is Issued.

![L0-04](../../screenshots/L0-04-sertifikat-berstatus-issued.jpg)

**L0-05.** Both domain names validated, with the project tag attached.

![L0-05](../../screenshots/L0-05-validasi-domain-berstatus-success-untuk-kedua.jpg)

**L0-06.** The project tag on the hosted zone.

![L0-06](../../screenshots/L0-06-tag-project-ce-pada-hosted-zone.jpg)

**L0-07.** Creating a TXT test record.

![L0-07](../../screenshots/L0-07-pembuatan-record-txt-uji-uji-indrwjyn.jpg)

**L0-08.** nslookup returns the TXT value, proving the zone answers from Route 53.

![L0-08](../../screenshots/L0-08-nslookup-tipe-txt-mengembalikan-teks-uji.jpg)

**L0-09.** A monthly AWS budget of USD 5.

![L0-09](../../screenshots/L0-09-budget-bulanan-ce-budget-senilai-usd.jpg)
