"""Warna dan gaya tampilan (tema biru tua dan emas)."""

from tkinter import ttk

NAVY = "#0f1f3d"
EMAS = "#c9a227"
LATAR = "#f4f1ea"
PUTIH = "#ffffff"
TEKS = "#1d2433"
FONT = "Segoe UI"


def pasang_tema(root):
    root.configure(bg=LATAR)
    g = ttk.Style(root)
    g.theme_use("clam")
    g.configure(".", font=(FONT, 10), background=LATAR, foreground=TEKS)

    g.configure("Kartu.TFrame", background=PUTIH)
    g.configure("Kartu.TLabel", background=PUTIH, foreground=NAVY, font=(FONT, 10, "bold"))
    g.configure("TEntry", fieldbackground=PUTIH, padding=4)
    g.configure("TCombobox", fieldbackground=PUTIH, padding=4)
    g.map("TCombobox", fieldbackground=[("readonly", PUTIH)])

    for nama, warna, aktif, huruf in (
        ("Utama", NAVY, "#1d3766", PUTIH),
        ("Emas", EMAS, "#b08d1c", NAVY),
        ("Bahaya", "#9b2c2c", "#7f2020", PUTIH),
        ("Netral", "#e3ded2", "#d5cebd", NAVY),
    ):
        g.configure(f"{nama}.TButton", background=warna, foreground=huruf,
                    bordercolor=warna, lightcolor=warna, darkcolor=warna,
                    font=(FONT, 10, "bold"), padding=(14, 7))
        g.map(f"{nama}.TButton", background=[("active", aktif)])

    g.configure("Treeview", rowheight=28, background=PUTIH, fieldbackground=PUTIH)
    g.configure("Treeview.Heading", background=NAVY, foreground=EMAS,
                font=(FONT, 10, "bold"), padding=6)
    g.configure("Treeview.Heading", relief="flat", bordercolor=NAVY,
                lightcolor=NAVY, darkcolor=NAVY)
    g.configure("Treeview", bordercolor="#ded8ca", lightcolor=PUTIH, darkcolor=PUTIH)
    g.configure("TScrollbar", background="#e3ded2", troughcolor=LATAR,
                bordercolor=LATAR, lightcolor="#e3ded2", darkcolor="#e3ded2")
    g.map("Treeview.Heading", background=[("active", NAVY)])
    g.map("Treeview", background=[("selected", EMAS)], foreground=[("selected", NAVY)])
