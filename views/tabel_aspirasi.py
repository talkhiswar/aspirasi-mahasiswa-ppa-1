"""Tabel daftar aspirasi (Treeview)."""

from tkinter import ttk


class TabelAspirasi(ttk.Frame):
    KOLOM = (
        ("id", "ID", 35), ("tanggal", "Tanggal", 95), ("nama", "Mahasiswa", 200),
        ("kategori", "Kategori", 85), ("judul", "Judul", 215),
        ("info", "Status", 230), ("solusi", "Solusi", 225),
    )

    def __init__(self, master):
        super().__init__(master)
        self.tree = ttk.Treeview(
            self, columns=[k[0] for k in self.KOLOM],
            show="headings", selectmode="browse")
        for kunci, judul, lebar in self.KOLOM:
            self.tree.heading(kunci, text=judul)
            self.tree.column(kunci, width=lebar, minwidth=40)
        self.tree.tag_configure("genap", background="#f7f4ec")
        sy = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        sx = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        self.tree.grid(row=0, column=0, sticky="nsew")
        sy.grid(row=0, column=1, sticky="ns")
        sx.grid(row=1, column=0, sticky="ew")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

    def tampilkan(self, baris):
        self.tree.delete(*self.tree.get_children())
        for nomor, (id_data, nilai) in enumerate(baris):
            self.tree.insert("", "end", iid=str(id_data), values=nilai,
                             tags=("genap",) if nomor % 2 else ())

    def id_terpilih(self):
        pilihan = self.tree.selection()
        return int(pilihan[0]) if pilihan else None
