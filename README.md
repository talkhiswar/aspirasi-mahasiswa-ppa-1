# SISTEM ASPIRASI MAHASISWA

STIKOM CKI Jakarta | Proyek Akhir Pemrograman Berorientasi Objek (Tahap 1)

Aplikasi Sistem Aspirasi Mahasiswa merupakan aplikasi desktop untuk membantu mahasiswa menyampaikan aspirasi berupa keluhan, saran, kritik, masukan, dan solusi.

## FITUR UTAMA

- Input aspirasi mahasiswa
- Mengelola data aspirasi (Simpan, Ubah, dan Hapus)
- Memilih kategori aspirasi
- Menyimpan solusi aspirasi
- Melihat status aspirasi
- Menampilkan rekap data aspirasi

## IDENTITAS PROYEK

| Keterangan | Informasi |
| :--- | :--- |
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

## PENERAPAN 4 PILAR PBO

1. Encapsulation (Enkapsulasi): Membungkus atribut dan data aspirasi mahasiswa menggunakan access modifier serta metode getter dan setter agar keamanan dan integritas data terjaga.
2. Inheritance (Pewarisan): Mewariskan atribut dan perilaku umum dari kelas induk (parent class) ke kelas turunan (child class) sehingga struktur kode lebih efisien dan tidak berulang.
3. Polymorphism (Polimorfisme): Memungkinkan objek atau metode yang sama memiliki perilaku berbeda sesuai kebutuhan pengolahan kategori atau status aspirasi.
4. Abstraction (Abstraksi): Menyembunyikan detail kompleksitas pemrosesan data dan koneksi basis data di balik antarmuka yang sederhana bagi pengguna.
