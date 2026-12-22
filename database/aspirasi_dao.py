"""CRUD tabel aspirasi."""

from database.base_dao import BaseDAO


class AspirasiDAO(BaseDAO):
    def tambah(self, data):
        obj, kategori_id = data
        return self._jalankan(
            "INSERT INTO aspirasi "
            "(user_id, kategori_id, judul, isi, tanggal, status) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (obj.user_id, kategori_id, obj.judul, obj.isi, obj.tanggal, obj.status),
        )

    def ambil_semua(self):
        return self._baca(
            "SELECT a.id, a.user_id, u.nama, k.nama, a.judul, a.isi, "
            "a.tanggal, a.status, a.solusi "
            "FROM aspirasi a "
            "JOIN users u ON a.user_id = u.id "
            "JOIN kategori k ON a.kategori_id = k.id "
            "ORDER BY a.id ASC"
        )

    def ubah(self, id_data, data):
        # tanggal, status, dan solusi tidak ikut diubah
        obj, kategori_id = data
        self._jalankan(
            "UPDATE aspirasi SET user_id=%s, kategori_id=%s, judul=%s, isi=%s "
            "WHERE id=%s",
            (obj.user_id, kategori_id, obj.judul, obj.isi, id_data),
        )

    def simpan_solusi(self, id_data, obj):
        self._jalankan(
            "UPDATE aspirasi SET solusi=%s, status=%s WHERE id=%s",
            (obj.solusi, obj.status, id_data),
        )

    def hapus(self, id_data):
        self._jalankan("DELETE FROM aspirasi WHERE id=%s", (id_data,))
