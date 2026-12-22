"""Kontrak CRUD (abstraksi)."""

from abc import ABC, abstractmethod

from database.config import DatabaseConfig


class BaseDAO(ABC):
    @abstractmethod
    def tambah(self, data):
        pass

    @abstractmethod
    def ambil_semua(self):
        pass

    @abstractmethod
    def ubah(self, id_data, data):
        pass

    @abstractmethod
    def hapus(self, id_data):
        pass

    def _jalankan(self, sql, values=()):
        with DatabaseConfig.cursor() as cur:
            cur.execute(sql, values)
            return cur.lastrowid

    def _baca(self, sql, values=()):
        with DatabaseConfig.cursor() as cur:
            cur.execute(sql, values)
            return cur.fetchall()
