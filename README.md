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

## TAMPILAN APLIKASI

![Tampilan aplikasi](docs/images/05-gui-utama.png)

## CARA MENJALANKAN

1. Aktifkan MySQL di XAMPP.
2. Impor file `db_aspirasi.sql` lewat phpMyAdmin.
3. Install kebutuhan: `pip install -r requirements.txt`
4. Jalankan: `python main.py`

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

1. Encapsulation (Enkapsulasi): atribut private dan @property di `models/aspirasi.py`.
2. Inheritance (Pewarisan): Aspirasi -> AspirasiMahasiswa -> 5 kelas kategori.
3. Polymorphism (Polimorfisme): `info_status()` berbeda tiap kategori di `models/kategori.py`.
4. Abstraction (Abstraksi): `BaseDAO` di `database/base_dao.py`.

## CARA MENGUJI

| No | Langkah | Hasil yang diharapkan |
| :--- | :--- | :--- |
| 1 | Simpan dengan judul kosong | Muncul peringatan |
| 2 | Isi semua, klik Simpan | Data muncul di tabel |
| 3 | Pilih baris, ganti judul, klik Ubah | Judul berubah |
| 4 | Pilih baris, isi solusi, klik Simpan Solusi | Status Selesai |
| 5 | Pilih baris, klik Hapus | Data hilang |
| 6 | Matikan MySQL, klik Muat Ulang | Pesan error, aplikasi tetap terbuka |

---

## DOKUMENTASI PROYEK

Dokumentasi lengkap Proyek Akhir Tahap 1, meliputi struktur folder, basis data, tampilan aplikasi, dan repositori.

📄 [Lihat Dokumentasi Proyek (PDF)](docs/Dokumentasi_PPA_PBO_TAHAP_1.pdf)
