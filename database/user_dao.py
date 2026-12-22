"""CRUD tabel users."""

from database.base_dao import BaseDAO


class UserDAO(BaseDAO):
    def tambah(self, data):
        nim, nama = data
        return self._jalankan(
            "INSERT INTO users (nim, nama) VALUES (%s, %s)", (nim, nama))

    def ambil_semua(self):
        return self._baca("SELECT id, nim, nama FROM users ORDER BY id")

    def ubah(self, id_data, data):
        nim, nama = data
        self._jalankan(
            "UPDATE users SET nim=%s, nama=%s WHERE id=%s",
            (nim, nama, id_data))

    def hapus(self, id_data):
        self._jalankan("DELETE FROM users WHERE id=%s", (id_data,))
