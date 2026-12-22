"""AspirasiMahasiswa mewarisi Aspirasi (pewarisan)."""

from models.aspirasi import Aspirasi


class AspirasiMahasiswa(Aspirasi):
    KATEGORI = "Umum"
    PRIORITAS = "Normal"

    def __init__(self, user_id, judul, isi, tanggal=None,
                 status="Baru", solusi=None):
        super().__init__(judul, isi, tanggal, status, solusi)
        self.__user_id = user_id

    @property
    def user_id(self):
        return self.__user_id

    def info_status(self):
        return f"{self.status} - Prioritas {self.PRIORITAS}"
