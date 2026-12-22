"""Konfigurasi koneksi MySQL (XAMPP)."""

from contextlib import contextmanager

import mysql.connector


class DatabaseConfig:
    @staticmethod
    def get_connection():
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_aspirasi",
            charset="utf8mb4",
            collation="utf8mb4_general_ci",   # cocok dengan MariaDB XAMPP
        )

    @staticmethod
    @contextmanager
    def cursor():
        """Context manager: commit jika sukses, selalu tutup koneksi."""
        conn = DatabaseConfig.get_connection()
        try:
            cur = conn.cursor()
            try:
                yield cur
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            finally:
                cur.close()
        finally:
            conn.close()
