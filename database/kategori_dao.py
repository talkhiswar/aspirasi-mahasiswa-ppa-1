"""CRUD tabel kategori."""

from database.base_dao import BaseDAO


class KategoriDAO(BaseDAO):
    def tambah(self, data):
        return self._jalankan(
            "INSERT INTO kategori (nama) VALUES (%s)", (data,))

    def ambil_semua(self):
        return self._baca("SELECT id, nama FROM kategori ORDER BY id")

    def ubah(self, id_data, data):
        self._jalankan(
            "UPDATE kategori SET nama=%s WHERE id=%s", (data, id_data))

    def hapus(self, id_data):
        self._jalankan("DELETE FROM kategori WHERE id=%s", (id_data,))
