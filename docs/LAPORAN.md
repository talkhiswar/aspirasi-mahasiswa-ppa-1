# Laporan Dokumentasi Proyek Akhir PBO Tahap 1
**Sistem Aspirasi Mahasiswa — STIKOM CKI Jakarta**

* **Nama Mahasiswa:** Muhammad Talkhis Al Rawi
* **NIM:** 25110110049
* **Program Studi:** Teknik Informatika (S1) — Semester 3
* **Versi PDF (Unduh Langsung):** [Dokumentasi_Proyek_Akhir_PBO_Sistem_Aspirasi.pdf](Dokumentasi_Proyek_Akhir_PBO_Sistem_Aspirasi.pdf)

---

## 1. Struktur Proyek & Kode Sumber (VS Code)
Susunan direktori modular yang memisahkan aset (`assets/`), koneksi basis data (`database/`), entitas model (`models/`), dan antarmuka pengguna (`views/`).

![Struktur Proyek VS Code](images/01-struktur-vscode.png)

---

## 2. Basis Data MySQL — Tabel `users` (phpMyAdmin)
Menyimpan data master mahasiswa yang memiliki hak akses untuk mengajukan aspirasi (terdapat 3 data mahasiswa).

![Tabel Users MySQL](images/02-db-users.png)

---

## 3. Basis Data MySQL — Tabel `kategori` (phpMyAdmin)
Menyimpan 5 klasifikasi jenis aspirasi mahasiswa: **Keluhan**, **Saran**, **Kritik**, **Masukan**, dan **Solusi**.

![Tabel Kategori MySQL](images/03-db-kategori.png)

---

## 4. Basis Data MySQL — Tabel `aspirasi` (phpMyAdmin)
Menyimpan rekaman transaksi aspirasi yang terhubung melalui *Foreign Key* ke `user_id` dan `kategori_id` beserta status penyelesaian dan solusinya.

![Tabel Aspirasi MySQL](images/04-db-aspirasi.png)

---

## 5. Antarmuka Desktop GUI Utama (Python Tkinter)
Tampilan aplikasi desktop yang menampilkan ringkasan statistik jumlah aspirasi per kategori, formulir input, tombol operasi CRUD (`Simpan`, `Ubah`, `Hapus`, `Simpan Solusi`, `Reset`, `Muat Ulang`), serta tabel daftar aspirasi.

![Antarmuka GUI Tkinter](images/05-gui-utama.png)

---

## 6. Repositori GitHub — Halaman Utama & Riwayat Commit
Bukti publikasi kode sumber secara daring pada repositori `aspirasi-mahasiswa-ppa-1` dengan 7 riwayat *commit* terstruktur.

![Halaman Utama GitHub](images/06-github-repo.png)

---

## 7. Repositori GitHub — Manajemen Branch Modular
Penerapan kontrol versi menggunakan 4 *branch* terpisah (`main`, `gui`, `database`, dan `model`) sesuai pembagian modul aplikasi.

![Manajemen Branch GitHub](images/07-github-branches.png)

---

## 8. Dokumentasi README — Identitas & Struktur Aplikasi
Bagian pembuka dokumentasi repositori yang menjelaskan identitas pengembang serta fungsi setiap direktori kode.

![README Identitas](images/08-readme-identitas.png)

---

## 9. Dokumentasi README — Implementasi 4 Pilar PBO
Pemetaan penerapan konsep Pemrograman Berorientasi Objek:
* **Enkapsulasi:** Atribut *private* dan `@property` di `models/aspirasi.py`
* **Pewarisan (*Inheritance*):** Hierarki `Aspirasi` → `AspirasiMahasiswa` → 5 kelas kategori
* **Polimorfisme:** Metode `info_status()` di `models/kategori.py`
* **Abstraksi:** Kelas abstrak `BaseDAO` di `database/base_dao.py`

![README 4 Pilar PBO](images/09-readme-pilar-pbo.png)

---

## 10. Dokumentasi README — Skenario Pengujian (Testing)
Tabel 6 skenario pengujian fungsionalitas aplikasi beserta validasi error dan penanganan koneksi database terputus.

![README Skenario Pengujian](images/10-readme-testing.png)
