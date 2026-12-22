"""Jendela utama dan event handler."""

import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

import mysql.connector

from database.aspirasi_dao import AspirasiDAO
from database.kategori_dao import KategoriDAO
from database.user_dao import UserDAO
from models.kategori import DAFTAR_KELAS, buat_aspirasi
from views.form_aspirasi import FormAspirasi
from views.tabel_aspirasi import TabelAspirasi
from views.tema import EMAS, FONT, LATAR, NAVY, PUTIH, pasang_tema

IKON = Path(__file__).resolve().parent.parent / "assets" / "icon.png"


class MainApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistem Aspirasi")
        self.geometry("1140x720")
        self.minsize(960, 660)
        if IKON.exists():
            self._ikon = tk.PhotoImage(file=str(IKON))
            self.iconphoto(True, self._ikon)
        self.aspirasi_dao = AspirasiDAO()
        self.user_dao = UserDAO()
        self.kategori_dao = KategoriDAO()
        self.users = []        # (id, nim, nama)
        self.kategori = {}     # nama -> id
        self.data = {}         # id -> baris aspirasi
        pasang_tema(self)
        self.build_widgets()
        self.muat_ulang()

    def _buat_header(self):
        header = tk.Frame(self, bg=NAVY, padx=18, pady=12)
        header.pack(fill="x")
        kiri = tk.Frame(header, bg=NAVY)
        kiri.pack(side="left")
        tk.Label(kiri, text="SISTEM ASPIRASI MAHASISWA", bg=NAVY, fg=EMAS,
                 font=(FONT, 17, "bold")).pack(anchor="w")
        tk.Label(kiri, text="STIKOM CKI Jakarta  |  Proyek Akhir PBO Tahap 1",
                 bg=NAVY, fg=PUTIH, font=(FONT, 10)).pack(anchor="w")
        tk.Label(header, justify="right", bg=NAVY, fg=PUTIH, font=(FONT, 10),
                 text="Muhammad Talkhis Al Rawi\nNIM 25110110049\nTeknik Informatika (S1)"
                 ).pack(side="right")
        tk.Frame(self, bg=EMAS, height=4).pack(fill="x")

    def _buat_kartu(self, induk, judul, warna_angka, ukuran):
        kartu = tk.Frame(induk, bg=PUTIH, highlightthickness=1,
                         highlightbackground="#ded8ca")
        kartu.pack(side="left", fill="x", expand=True, padx=4)
        tk.Frame(kartu, bg=warna_angka, width=4).pack(side="left", fill="y")
        tk.Label(kartu, text=judul, bg=PUTIH, fg=NAVY,
                 font=(FONT, 10)).pack(side="left", padx=10, pady=4)
        angka = tk.Label(kartu, text="0", bg=PUTIH, fg=NAVY,
                         font=(FONT, ukuran, "bold"))
        angka.pack(side="right", padx=10)
        return angka

    def _buat_ringkasan(self):
        atas = tk.Frame(self, bg=LATAR)
        atas.pack(fill="x", padx=12, pady=(12, 0))
        self.angka = {
            kunci: self._buat_kartu(atas, judul, warna, 17)
            for kunci, judul, warna in (
                ("total", "Total Aspirasi", NAVY), ("baru", "Status Baru", EMAS),
                ("selesai", "Status Selesai", "#2f7d4f"))
        }
        bawah = tk.Frame(self, bg=LATAR)
        bawah.pack(fill="x", padx=12, pady=(8, 0))
        self.angka_kategori = {
            nama: self._buat_kartu(bawah, nama, EMAS, 13) for nama in DAFTAR_KELAS
        }

    def build_widgets(self):
        self._buat_header()
        self._buat_ringkasan()

        self.form = FormAspirasi(self)
        self.form.pack(fill="x", padx=16, pady=10)

        tombol = ttk.Frame(self)
        tombol.pack(fill="x", padx=16)
        for teks, aksi, gaya in (
            ("Simpan", self.simpan, "Utama"), ("Ubah", self.ubah, "Utama"),
            ("Hapus", self.hapus, "Bahaya"),
            ("Simpan Solusi", self.simpan_solusi, "Emas"),
            ("Reset", self.reset, "Netral"), ("Muat Ulang", self.muat_ulang, "Netral"),
        ):
            ttk.Button(tombol, text=teks, command=aksi,
                       style=f"{gaya}.TButton").pack(side="left", padx=(0, 8))

        self.tabel = TabelAspirasi(self)
        self.tabel.pack(fill="both", expand=True, padx=16, pady=10)
        self.tabel.tree.bind("<<TreeviewSelect>>", self.pilih_baris)

    # ---------- bantuan ----------
    def _aman(self, aksi):
        """Jalankan aksi database, tampilkan pesan ramah jika gagal."""
        try:
            aksi()
            return True
        except ValueError as err:
            messagebox.showwarning("Periksa Input", str(err))
        except mysql.connector.Error as err:
            messagebox.showerror(
                "Kesalahan MySQL",
                "Gagal mengakses database.\nPastikan MySQL di XAMPP aktif dan "
                f"db_aspirasi sudah diimpor.\n\nDetail: {err}")
        return False

    def _objek_dari_form(self):
        f = self.form.ambil()
        if f["user_index"] < 0:
            raise ValueError("Pilih mahasiswa terlebih dahulu.")
        obj = buat_aspirasi(
            f["kategori"], user_id=self.users[f["user_index"]][0],
            judul=f["judul"], isi=f["isi"])
        return obj, self.kategori[f["kategori"]]

    def _id_wajib(self):
        id_data = self.tabel.id_terpilih()
        if id_data is None:
            raise ValueError("Pilih satu data di tabel terlebih dahulu.")
        return id_data

    # ---------- event ----------
    def muat_ulang(self):
        def aksi():
            self.users = self.user_dao.ambil_semua()
            self.kategori = {nama: i for i, nama in self.kategori_dao.ambil_semua()}
            self.form.isi_pilihan(
                [f"{nim} - {nama}" for _, nim, nama in self.users],
                list(self.kategori))
            self.data = {}
            baris = []
            for row in self.aspirasi_dao.ambil_semua():
                (id_data, user_id, nama, kategori, judul, isi,
                 tanggal, status, solusi) = row
                self.data[id_data] = row
                obj = buat_aspirasi(
                    kategori, user_id=user_id, judul=judul, isi=isi,
                    tanggal=tanggal, status=status, solusi=solusi)
                baris.append((id_data, (
                    id_data, tanggal, nama, kategori, judul,
                    obj.info_status(), solusi or "-")))
            self.tabel.tampilkan(baris)
            selesai = sum(1 for row in self.data.values() if row[7] == "Selesai")
            self.angka["total"]["text"] = len(self.data)
            self.angka["selesai"]["text"] = selesai
            self.angka["baru"]["text"] = len(self.data) - selesai
            for nama, label in self.angka_kategori.items():
                label["text"] = sum(1 for row in self.data.values() if row[3] == nama)

        self._aman(aksi)

    def pilih_baris(self, _event=None):
        id_data = self.tabel.id_terpilih()
        if id_data is None:
            return
        _, user_id, _, kategori, judul, isi, _, _, solusi = self.data[id_data]
        index = [u[0] for u in self.users].index(user_id)
        self.form.tampilkan(index, judul, kategori, isi, solusi)

    def _setelah_berhasil(self, pesan):
        self.reset()
        self.muat_ulang()
        messagebox.showinfo("Berhasil", pesan)

    def simpan(self):
        if self._aman(lambda: self.aspirasi_dao.tambah(self._objek_dari_form())):
            self._setelah_berhasil("Aspirasi tersimpan.")

    def ubah(self):
        def aksi():
            id_data = self._id_wajib()
            self.aspirasi_dao.ubah(id_data, self._objek_dari_form())

        if self._aman(aksi):
            self._setelah_berhasil("Aspirasi diperbarui.")

    def hapus(self):
        id_data = self.tabel.id_terpilih()
        if id_data is None:
            messagebox.showwarning("Periksa Input", "Pilih data yang akan dihapus.")
            return
        if not messagebox.askyesno("Konfirmasi", f"Hapus aspirasi ID {id_data}?"):
            return
        if self._aman(lambda: self.aspirasi_dao.hapus(id_data)):
            self._setelah_berhasil("Aspirasi dihapus.")

    def simpan_solusi(self):
        def aksi():
            id_data = self._id_wajib()
            _, user_id, _, kategori, judul, isi, tanggal, status, _ = self.data[id_data]
            obj = buat_aspirasi(
                kategori, user_id=user_id, judul=judul, isi=isi,
                tanggal=tanggal, status=status)
            obj.beri_solusi(self.form.ambil()["solusi"])
            self.aspirasi_dao.simpan_solusi(id_data, obj)

        if self._aman(aksi):
            self._setelah_berhasil("Solusi tersimpan, status menjadi Selesai.")

    def reset(self):
        self.form.reset()
        self.tabel.tree.selection_set(())
