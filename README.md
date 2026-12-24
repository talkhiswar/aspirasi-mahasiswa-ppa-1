# SISTEM ASPIRASI MAHASISWA

<strong>STIKOM CKI Jakarta</strong> | Proyek Akhir Pemrograman Berorientasi Objek (Tahap 1)

Aplikasi Sistem Aspirasi Mahasiswa merupakan aplikasi desktop untuk membantu mahasiswa menyampaikan aspirasi berupa keluhan, saran, kritik, masukan, dan solusi.

## FITUR UTAMA

- Input aspirasi mahasiswa.
- Mengelola data aspirasi (Simpan, Ubah, dan Hapus).
- Memilih kategori aspirasi.
- Menyimpan solusi aspirasi.
- Melihat status aspirasi.
- Menampilkan rekap data aspirasi.

## IDENTITAS PROYEK

| Keterangan | Informasi |
|---|---|
| Nama | Muhammad Talkhis Al Rawi |
| NIM | 25110110049 |
| Program Studi | Teknik Informatika (S1) |
| Kampus | STIKOM CKI Jakarta |
| Mata Kuliah | Pemrograman Berorientasi Objek |
| Proyek | Proyek Akhir PBO Tahap 1 |

## STRUKTUR PROYEK

```text
Sistem-Aspirasi-Mahasiswa/
├── models/
├── database/
├── views/
├── assets/
│   └── css/
│       └── style.scss
├── main.py
├── db_aspirasi.sql
├── requirements.txt
├── README.md
├── _config.yml
└── docs/Dokumentasi_PPA_PBO_TAHAP_1.pdf
```

## DOKUMENTASI

[📄 Lihat Dokumentasi PPA PBO Tahap 1](docs/Dokumentasi_PPA_PBO_TAHAP_1.pdf)

## CARA MENGUJI

| No | Langkah | Hasil yang diharapkan |
|---|---|---|
| 1 | Simpan dengan judul kosong | Muncul peringatan |
| 2 | Isi semua, klik Simpan | Data muncul di tabel |
| 3 | Pilih baris, ganti judul, klik Ubah | Judul berubah |
| 4 | Pilih baris, isi solusi, klik Simpan Solusi | Status Selesai |
| 5 | Pilih baris, klik Hapus | Data hilang |
| 6 | Matikan MySQL, klik Muat Ulang | Pesan error, aplikasi tetap terbuka |

---

© 2026 Sistem Aspirasi Mahasiswa · STIKOM CKI Jakarta