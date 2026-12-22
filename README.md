# Sistem Aspirasi Mahasiswa (Proyek Akhir PBO Tahap 1)

Nama: Muhammad Talkhis Al Rawi
NIM: 25110110049
Prodi: Teknik Informatika (S1), Semester 3
Kampus: STIKOM CKI Jakarta

## Struktur
    main.py          titik masuk aplikasi
    models/          class entitas (4 pilar PBO)
    database/        koneksi MySQL dan DAO
    views/           form input dan tabel
    assets/          ikon aplikasi
    db_aspirasi.sql  skema dan data awal

## Cara menjalankan
1. Buka XAMPP, klik Start pada Apache dan MySQL.
2. Buka http://localhost/phpmyadmin, pilih menu Import, pilih
   `db_aspirasi.sql`, lalu klik Go/Kirim.
3. Di terminal VS Code, dari folder proyek:

       pip install -r requirements.txt
       python main.py

Koneksi memakai user `root` tanpa password. Jika berbeda, ubah
`database/config.py`.

Jika `db_aspirasi` lama sudah ada dengan susunan kolom berbeda, hapus dulu
database itu (cadangkan jika datanya penting), lalu impor ulang.

## Cara menguji
| No | Langkah | Hasil yang diharapkan |
|----|---------|-----------------------|
| 1 | Simpan dengan judul kosong | Muncul peringatan |
| 2 | Isi semua, klik Simpan | Data muncul di tabel |
| 3 | Pilih baris, ganti judul, klik Ubah | Judul berubah |
| 4 | Pilih baris, isi solusi, klik Simpan Solusi | Status Selesai |
| 5 | Pilih baris, klik Hapus | Data hilang |
| 6 | Matikan MySQL, klik Muat Ulang | Pesan error, aplikasi tetap terbuka |

## 4 Pilar PBO
- Enkapsulasi: atribut private dan @property di `models/aspirasi.py`
- Pewarisan: Aspirasi -> AspirasiMahasiswa -> 5 kategori
- Polimorfisme: `info_status()` di `models/kategori.py`
- Abstraksi: `BaseDAO` di `database/base_dao.py`

## Git
Jalankan di folder proyek. Buat repositori kosong di GitHub lebih dulu.

    git init -b main
    git add README.md .gitignore requirements.txt db_aspirasi.sql
    git commit -m "Tambah README, requirements, dan skema database"

    git switch -c model
    git add models
    git commit -m "Tambah class model aspirasi"

    git switch -c database
    git add database
    git commit -m "Tambah koneksi MySQL dan DAO"

    git switch -c gui
    git add views assets main.py
    git commit -m "Tambah prototipe GUI Tkinter"

    git switch main
    git merge gui
    git remote add origin <URL_REPOSITORI>
    git push -u origin main model database gui
