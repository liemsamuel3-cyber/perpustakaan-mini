# Aplikasi Perpustakaan Mini
# Python + Tkinter + SQLite
# Fitur: tambah, lihat, ubah, hapus data buku

import sqlite3
from tkinter import *
from tkinter import ttk
from tkinter import messagebox

# ---------- koneksi database ----------
koneksi = sqlite3.connect("perpustakaan.db")
kursor = koneksi.cursor()
kursor.execute("""CREATE TABLE IF NOT EXISTS buku (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    judul TEXT,
    pengarang TEXT,
    tahun TEXT,
    stok TEXT)""")
koneksi.commit()

# id buku yang sedang dipilih di tabel
id_dipilih = None


# ---------- fungsi-fungsi ----------
def tampil_data():
    # hapus dulu isi tabel, lalu isi lagi dari database
    for baris in tabel.get_children():
        tabel.delete(baris)
    kata = "%" + e_cari.get() + "%"
    kursor.execute("SELECT * FROM buku WHERE judul LIKE ? OR pengarang LIKE ?", (kata, kata))
    for data in kursor.fetchall():
        tabel.insert("", END, values=data)


def kosongkan():
    global id_dipilih
    id_dipilih = None
    e_judul.delete(0, END)
    e_pengarang.delete(0, END)
    e_tahun.delete(0, END)
    e_stok.delete(0, END)


def tambah():
    judul = e_judul.get()
    pengarang = e_pengarang.get()
    tahun = e_tahun.get()
    stok = e_stok.get()

    if judul == "" or pengarang == "":
        messagebox.showwarning("Peringatan", "Judul dan pengarang harus diisi!")
        return

    kursor.execute("INSERT INTO buku (judul, pengarang, tahun, stok) VALUES (?, ?, ?, ?)",
                   (judul, pengarang, tahun, stok))
    koneksi.commit()
    messagebox.showinfo("Info", "Data berhasil ditambahkan")
    kosongkan()
    tampil_data()


def pilih_data(event):
    global id_dipilih
    terpilih = tabel.focus()
    isi = tabel.item(terpilih, "values")
    if isi == "":
        return
    id_dipilih = isi[0]
    kosongkan()
    id_dipilih = isi[0]
    e_judul.insert(0, isi[1])
    e_pengarang.insert(0, isi[2])
    e_tahun.insert(0, isi[3])
    e_stok.insert(0, isi[4])


def ubah():
    if id_dipilih is None:
        messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
        return

    kursor.execute("UPDATE buku SET judul=?, pengarang=?, tahun=?, stok=? WHERE id=?",
                   (e_judul.get(), e_pengarang.get(), e_tahun.get(), e_stok.get(), id_dipilih))
    koneksi.commit()
    messagebox.showinfo("Info", "Data berhasil diubah")
    kosongkan()
    tampil_data()


def hapus():
    if id_dipilih is None:
        messagebox.showwarning("Peringatan", "Pilih data di tabel dulu!")
        return

    jawab = messagebox.askyesno("Konfirmasi", "Yakin mau hapus data ini?")
    if jawab:
        kursor.execute("DELETE FROM buku WHERE id=?", (id_dipilih,))
        koneksi.commit()
        kosongkan()
        tampil_data()


# ---------- tampilan (GUI) ----------
root = Tk()
root.title("Perpustakaan Mini")
root.geometry("700x450")

Label(root, text="APLIKASI PERPUSTAKAAN MINI", font=("Arial", 14, "bold")).pack(pady=10)

# form input
form = Frame(root)
form.pack()

Label(form, text="Judul").grid(row=0, column=0, padx=5, pady=5, sticky=W)
e_judul = Entry(form, width=30)
e_judul.grid(row=0, column=1, padx=5, pady=5)

Label(form, text="Pengarang").grid(row=0, column=2, padx=5, pady=5, sticky=W)
e_pengarang = Entry(form, width=30)
e_pengarang.grid(row=0, column=3, padx=5, pady=5)

Label(form, text="Tahun").grid(row=1, column=0, padx=5, pady=5, sticky=W)
e_tahun = Entry(form, width=30)
e_tahun.grid(row=1, column=1, padx=5, pady=5)

Label(form, text="Stok").grid(row=1, column=2, padx=5, pady=5, sticky=W)
e_stok = Entry(form, width=30)
e_stok.grid(row=1, column=3, padx=5, pady=5)

# tombol
frame_tombol = Frame(root)
frame_tombol.pack(pady=8)
Button(frame_tombol, text="Tambah", width=10, command=tambah).grid(row=0, column=0, padx=5)
Button(frame_tombol, text="Ubah", width=10, command=ubah).grid(row=0, column=1, padx=5)
Button(frame_tombol, text="Hapus", width=10, command=hapus).grid(row=0, column=2, padx=5)
Button(frame_tombol, text="Bersihkan", width=10, command=kosongkan).grid(row=0, column=3, padx=5)

# kolom cari
frame_cari = Frame(root)
frame_cari.pack()
Label(frame_cari, text="Cari:").grid(row=0, column=0)
e_cari = Entry(frame_cari, width=30)
e_cari.grid(row=0, column=1, padx=5)
e_cari.bind("<KeyRelease>", lambda event: tampil_data())

# tabel data
tabel = ttk.Treeview(root, columns=("id", "judul", "pengarang", "tahun", "stok"), show="headings")
tabel.heading("id", text="ID")
tabel.heading("judul", text="Judul")
tabel.heading("pengarang", text="Pengarang")
tabel.heading("tahun", text="Tahun")
tabel.heading("stok", text="Stok")
tabel.column("id", width=40)
tabel.column("judul", width=230)
tabel.column("pengarang", width=170)
tabel.column("tahun", width=70)
tabel.column("stok", width=60)
tabel.pack(fill=BOTH, expand=True, padx=10, pady=10)
tabel.bind("<ButtonRelease-1>", pilih_data)

tampil_data()
root.mainloop()