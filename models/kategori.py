"""Lima subclass kategori (pewarisan dan polimorfisme)."""

from models.aspirasi_mahasiswa import AspirasiMahasiswa


class Keluhan(AspirasiMahasiswa):
    KATEGORI = "Keluhan"
    PRIORITAS = "Tinggi"

    def info_status(self):
        return f"[!] {self.status} - Prioritas {self.PRIORITAS}"


class Saran(AspirasiMahasiswa):
    KATEGORI = "Saran"
    PRIORITAS = "Sedang"

    def info_status(self):
        return f"{self.status} - Dipertimbangkan ({self.PRIORITAS})"


class Kritik(AspirasiMahasiswa):
    KATEGORI = "Kritik"
    PRIORITAS = "Tinggi"

    def info_status(self):
        return f"{self.status} - Perlu evaluasi ({self.PRIORITAS})"


class Masukan(AspirasiMahasiswa):
    KATEGORI = "Masukan"
    PRIORITAS = "Normal"

    def info_status(self):
        return f"{self.status} - Dicatat ({self.PRIORITAS})"


class Solusi(AspirasiMahasiswa):
    KATEGORI = "Solusi"
    PRIORITAS = "Sedang"

    def info_status(self):
        return f"{self.status} - Usulan solusi ({self.PRIORITAS})"


DAFTAR_KELAS = {k.KATEGORI: k for k in (Keluhan, Saran, Kritik, Masukan, Solusi)}


def buat_aspirasi(kategori, **data):
    """Membuat objek sesuai nama kategori."""
    if kategori not in DAFTAR_KELAS:
        raise ValueError("Pilih kategori terlebih dahulu.")
    return DAFTAR_KELAS[kategori](**data)
