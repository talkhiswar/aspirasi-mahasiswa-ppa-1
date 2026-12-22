"""Form input aspirasi."""

import tkinter as tk
from tkinter import ttk

from views.tema import EMAS, FONT, PUTIH


class FormAspirasi(ttk.Frame):
    def __init__(self, master):
        super().__init__(master, style="Kartu.TFrame", padding=14)
        self.columnconfigure((1, 3), weight=1, uniform="isian")

        self.cb_user = self._pasang("Mahasiswa", 0, 0, ttk.Combobox(self, state="readonly"))
        self.cb_kategori = self._pasang("Kategori", 0, 2, ttk.Combobox(self, state="readonly"))
        self.en_judul = self._pasang("Judul", 1, 0, ttk.Entry(self), lebar=3)
        self.tx_isi = self._pasang("Isi", 2, 0, self._kotak_teks())
        self.tx_solusi = self._pasang("Solusi", 2, 2, self._kotak_teks())

    def _kotak_teks(self):
        return tk.Text(self, height=3, width=20, wrap="word", relief="flat", font=(FONT, 10), bg=PUTIH,
                       highlightthickness=1, highlightbackground="#c8c2b4",
                       highlightcolor=EMAS, padx=6, pady=4)

    def _pasang(self, label, baris, kolom, widget, lebar=1):
        ttk.Label(self, text=label, style="Kartu.TLabel").grid(
            row=baris, column=kolom, sticky="nw", padx=(0 if kolom == 0 else 12, 8), pady=4)
        widget.grid(row=baris, column=kolom + 1, columnspan=lebar, sticky="ew", pady=4)
        return widget

    def isi_pilihan(self, mahasiswa, kategori):
        self.cb_user["values"] = mahasiswa
        self.cb_kategori["values"] = kategori

    def ambil(self):
        return {
            "user_index": self.cb_user.current(),
            "judul": self.en_judul.get(),
            "kategori": self.cb_kategori.get(),
            "isi": self.tx_isi.get("1.0", "end").strip(),
            "solusi": self.tx_solusi.get("1.0", "end").strip(),
        }

    def tampilkan(self, user_index, judul, kategori, isi, solusi):
        self.reset()
        self.cb_user.current(user_index)
        self.en_judul.insert(0, judul)
        self.cb_kategori.set(kategori)
        self.tx_isi.insert("1.0", isi)
        self.tx_solusi.insert("1.0", solusi or "")

    def reset(self):
        self.cb_user.set("")
        self.cb_kategori.set("")
        self.en_judul.delete(0, "end")
        self.tx_isi.delete("1.0", "end")
        self.tx_solusi.delete("1.0", "end")
