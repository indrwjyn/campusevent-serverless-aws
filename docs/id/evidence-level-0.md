# Bukti Level 0: Domain, DNS, dan sertifikat

Data sensitif ditutup kotak hitam.

**L0-01.** Hosted zone indrwjyn.my.id berhasil dibuat, berisi record NS dan SOA.

![L0-01](../../screenshots/L0-01-hosted-zone-indrwjyn-my-id-berhasil.jpg)

**L0-02.** nslookup tipe NS lewat dua resolver menampilkan keempat nameserver awsdns, artinya delegasi sudah berlaku.

![L0-02](../../screenshots/L0-02-nslookup-tipe-ns-lewat-dua-resolver.jpg)

**L0-03.** Permintaan sertifikat publik untuk indrwjyn.my.id dan *.indrwjyn.my.id dengan validasi DNS.

![L0-03](../../screenshots/L0-03-permintaan-sertifikat-publik-untuk-indrwjyn-my.jpg)

**L0-04.** Sertifikat berstatus Issued.

![L0-04](../../screenshots/L0-04-sertifikat-berstatus-issued.jpg)

**L0-05.** Validasi domain berstatus Success untuk kedua nama domain, dan tag project terpasang.

![L0-05](../../screenshots/L0-05-validasi-domain-berstatus-success-untuk-kedua.jpg)

**L0-06.** Tag project = ce-l200240003 pada hosted zone.

![L0-06](../../screenshots/L0-06-tag-project-ce-pada-hosted-zone.jpg)

**L0-07.** Pembuatan record TXT uji (uji.indrwjyn.my.id).

![L0-07](../../screenshots/L0-07-pembuatan-record-txt-uji-uji-indrwjyn.jpg)

**L0-08.** nslookup tipe TXT mengembalikan teks uji, membuktikan zona menjawab dari Route 53.

![L0-08](../../screenshots/L0-08-nslookup-tipe-txt-mengembalikan-teks-uji.jpg)

**L0-09.** Budget bulanan ce-l200240003-budget senilai USD 5.

![L0-09](../../screenshots/L0-09-budget-bulanan-ce-budget-senilai-usd.jpg)
