"""Class dasar Aspirasi (enkapsulasi)."""

from datetime import date


class Aspirasi:
    def __init__(self, judul, isi, tanggal=None, status="Baru", solusi=None):
        self.judul = judul          # lewat setter agar tervalidasi
        self.isi = isi
        self.__tanggal = tanggal or date.today()
        self.__status = status
        self.__solusi = solusi

    @property
    def judul(self):
        return self.__judul

    @judul.setter
    def judul(self, nilai):
        nilai = nilai.strip()
        if not nilai:
            raise ValueError("Judul tidak boleh kosong.")
        if len(nilai) > 100:
            raise ValueError("Judul maksimal 100 karakter.")
        self.__judul = nilai

    @property
    def isi(self):
        return self.__isi

    @isi.setter
    def isi(self, nilai):
        nilai = nilai.strip()
        if not nilai:
            raise ValueError("Isi aspirasi tidak boleh kosong.")
        self.__isi = nilai

    @property
    def tanggal(self):
        return self.__tanggal

    @property
    def status(self):
        return self.__status

    @property
    def solusi(self):
        return self.__solusi

    def beri_solusi(self, teks):
        teks = teks.strip()
        if not teks:
            raise ValueError("Solusi tidak boleh kosong.")
        self.__solusi = teks
        self.__status = "Selesai"

    def info_status(self):
        return f"{self.status}"
