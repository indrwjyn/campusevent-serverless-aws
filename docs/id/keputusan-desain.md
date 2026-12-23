# ADR-001: API dan proses latar secara serverless di Jakarta

Status: diterima.

## Konteks
Beban jarang tetapi melonjak, kuota tidak boleh terlampaui, email tidak boleh memperlambat pendaftaran, dikelola satu orang, kredit AWS terbatas (USD 120, budget USD 5), pengguna di Indonesia.

## Opsi
| Opsi | Kelebihan | Kekurangan |
|---|---|---|
| Serverless (API Gateway, Lambda, DynamoDB, SQS) | Biaya mengikuti pemakaian, tanpa server API yang ditambal | Cold start, batas concurrency, terikat layanan AWS |
| EC2 penuh | Mudah dipahami, portabel | Biaya tetap, patch, backup, dan scaling sendiri |
| ECS Fargate | Image portabel, tanpa cold start per permintaan | Minimal satu task menyala, ada image dan VPC yang dirawat |

## Keputusan
Serverless. Kondisi transaksi DynamoDB menjaga kuota tanpa lock buatan sendiri, SQS dengan DLQ memisahkan email dari pendaftaran. Frontend tetap di dua EC2 di belakang ALB karena diwajibkan tugas.

## Konsekuensi
Baik: race test tidak menghasilkan kursi berlebih, pesan gagal bisa diproses ulang. Buruk: concurrency akun 10, register paling lambat sekitar 3,3 sampai 3,5 detik, masih ada respons 500 pada uji insiden, pelacakan tersebar di banyak layanan.
