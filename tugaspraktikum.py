
import tkinter as tk
from tkinter import ttk, messagebox, filedialog


# ==================================================
# 1A. CLASS MAHASISWA: ATRIBUT NIM, NAMA, JURUSAN, IPK
# ==================================================
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    # 1B. METHOD info DAN update_ipk
    def info(self):
        return f"{self.nim} | {self.nama} | {self.jurusan} | {self.ipk}"

    def update_ipk(self, ipk):
        self.ipk = ipk


# ==================================================
# 2A. COLLECTION: DICTIONARY DENGAN NIM SEBAGAI KEY
# 5A. IMPLEMENTASI OOP
# 5B. MENGGUNAKAN TKINTER UNTUK GUI
# ==================================================
class ManajemenMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("850x600")

        self.data_mahasiswa = {}

        self.nim = tk.StringVar()
        self.nama = tk.StringVar()
        self.jurusan = tk.StringVar()
        self.ipk = tk.StringVar()
        self.cari = tk.StringVar()
        self.filter_jurusan = tk.StringVar(value="Semua")

        self.buat_gui()

    # ==================================================
    # 3A. FRAME INPUT DATA MAHASISWA
    # ==================================================
    def buat_gui(self):
        frame_input = ttk.LabelFrame(
            self.root, text="Input Data Mahasiswa"
        )
        frame_input.pack(fill="x", padx=10, pady=10)

        ttk.Label(frame_input, text="NIM").grid(
            row=0, column=0, padx=5, pady=5
        )
        ttk.Entry(frame_input, textvariable=self.nim).grid(
            row=0, column=1, padx=5, pady=5
        )

        ttk.Label(frame_input, text="Nama").grid(
            row=1, column=0, padx=5, pady=5
        )
        ttk.Entry(frame_input, textvariable=self.nama).grid(
            row=1, column=1, padx=5, pady=5
        )

        ttk.Label(frame_input, text="Jurusan").grid(
            row=0, column=2, padx=5, pady=5
        )
        ttk.Entry(frame_input, textvariable=self.jurusan).grid(
            row=0, column=3, padx=5, pady=5
        )

        ttk.Label(frame_input, text="IPK").grid(
            row=1, column=2, padx=5, pady=5
        )
        ttk.Entry(frame_input, textvariable=self.ipk).grid(
            row=1, column=3, padx=5, pady=5
        )

        # 3B. TOMBOL CRUD
        frame_tombol = ttk.Frame(self.root)
        frame_tombol.pack(pady=5)

        ttk.Button(
            frame_tombol, text="Tambah",
            command=self.tambah
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            frame_tombol, text="Update",
            command=self.update
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            frame_tombol, text="Hapus",
            command=self.hapus
        ).grid(row=0, column=2, padx=5)

        ttk.Button(
            frame_tombol, text="Bersihkan",
            command=self.bersihkan
        ).grid(row=0, column=3, padx=5)

        # 3C. TREEVIEW UNTUK MENAMPILKAN DATA MAHASISWA
        frame_tabel = ttk.LabelFrame(
            self.root, text="Daftar Mahasiswa"
        )
        frame_tabel.pack(
            fill="both", expand=True, padx=10, pady=10
        )

        kolom = ("nim", "nama", "jurusan", "ipk")

        self.tabel = ttk.Treeview(
            frame_tabel, columns=kolom, show="headings"
        )

        self.tabel.heading("nim", text="NIM")
        self.tabel.heading("nama", text="Nama")
        self.tabel.heading("jurusan", text="Jurusan")
        self.tabel.heading("ipk", text="IPK")

        self.tabel.column("nim", width=150)
        self.tabel.column("nama", width=200)
        self.tabel.column("jurusan", width=200)
        self.tabel.column("ipk", width=100)

        self.tabel.pack(fill="both", expand=True)

        self.tabel.bind(
            "<<TreeviewSelect>>", self.pilih_data
        )

        # 3D. FITUR PENCARIAN BERDASARKAN NIM ATAU NAMA
        frame_cari = ttk.LabelFrame(
            self.root, text="Pencarian dan Filter"
        )
        frame_cari.pack(fill="x", padx=10, pady=5)

        ttk.Label(
            frame_cari, text="Cari NIM / Nama"
        ).grid(row=0, column=0, padx=5, pady=5)

        ttk.Entry(
            frame_cari, textvariable=self.cari
        ).grid(row=0, column=1, padx=5, pady=5)

        ttk.Button(
            frame_cari, text="Cari",
            command=self.cari_mahasiswa
        ).grid(row=0, column=2, padx=5)

        # 3E. FITUR FILTER BERDASARKAN JURUSAN
        ttk.Label(
            frame_cari, text="Filter Jurusan"
        ).grid(row=0, column=3, padx=5, pady=5)

        self.combo_jurusan = ttk.Combobox(
            frame_cari,
            textvariable=self.filter_jurusan,
            values=["Semua"],
            state="readonly"
        )
        self.combo_jurusan.grid(
            row=0, column=4, padx=5, pady=5
        )

        self.combo_jurusan.bind(
            "<<ComboboxSelected>>", self.filter_data
        )

        ttk.Button(
            frame_cari, text="Tampilkan Semua",
            command=self.tampilkan_semua
        ).grid(row=0, column=5, padx=5)

        # 4A, 4B, 4C. FITUR TAMBAHAN
        frame_tambahan = ttk.Frame(self.root)
        frame_tambahan.pack(pady=10)

        ttk.Button(
            frame_tambahan, text="Rata-rata IPK",
            command=self.rata_ipk
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            frame_tambahan, text="IPK Tertinggi",
            command=self.ipk_tertinggi
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            frame_tambahan, text="Ekspor TXT",
            command=self.ekspor
        ).grid(row=0, column=2, padx=5)

    # ==================================================
    # 2B. FUNGSI CRUD: TAMBAH, HAPUS, CARI, TAMPILKAN
    # ==================================================

    # CREATE: TAMBAH MAHASISWA
    def tambah(self):
        hasil = self.validasi()

        if hasil is None:
            return

        nim, nama, jurusan, ipk = hasil

        if nim in self.data_mahasiswa:
            messagebox.showerror(
                "Error", "NIM sudah terdaftar!"
            )
            return

        mahasiswa = Mahasiswa(nim, nama, jurusan, ipk)
        self.data_mahasiswa[nim] = mahasiswa

        self.tampilkan_semua()
        self.bersihkan()

        messagebox.showinfo(
            "Sukses", "Data mahasiswa berhasil ditambahkan!"
        )

    # UPDATE: MENGUBAH IPK
    def update(self):
        nim = self.nim.get().strip()

        if nim not in self.data_mahasiswa:
            messagebox.showerror(
                "Error", "Pilih mahasiswa terlebih dahulu!"
            )
            return

        try:
            ipk = float(self.ipk.get())
        except ValueError:
            messagebox.showerror(
                "Error", "IPK harus berupa angka!"
            )
            return

        if ipk < 0 or ipk > 4:
            messagebox.showerror(
                "Error", "IPK harus antara 0 sampai 4!"
            )
            return

        self.data_mahasiswa[nim].update_ipk(ipk)
        self.tampilkan_semua()

        messagebox.showinfo(
            "Sukses", "IPK berhasil diperbarui!"
        )

    # DELETE: HAPUS MAHASISWA
    def hapus(self):
        nim = self.nim.get().strip()

        if nim not in self.data_mahasiswa:
            messagebox.showerror(
                "Error", "Pilih mahasiswa terlebih dahulu!"
            )
            return

        if messagebox.askyesno(
            "Konfirmasi", "Yakin ingin menghapus data?"
        ):
            del self.data_mahasiswa[nim]

            self.tampilkan_semua()
            self.bersihkan()

            messagebox.showinfo(
                "Sukses", "Data mahasiswa berhasil dihapus!"
            )

    # READ: TAMPILKAN SEMUA MAHASISWA
    def tampilkan_semua(self):
        self.tabel.delete(*self.tabel.get_children())

        for m in self.data_mahasiswa.values():
            self.tabel.insert(
                "", "end",
                values=(
                    m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"
                )
            )

        jurusan = sorted(set(
            m.jurusan for m in self.data_mahasiswa.values()
        ))

        self.combo_jurusan["values"] = ["Semua"] + jurusan

        if self.filter_jurusan.get() not in ["Semua"] + jurusan:
            self.filter_jurusan.set("Semua")

    # ==================================================
    # 5D. VALIDASI INPUT
    # ==================================================
    def validasi(self):
        nim = self.nim.get().strip()
        nama = self.nama.get().strip()
        jurusan = self.jurusan.get().strip()
        ipk = self.ipk.get().strip()

        if not nim or not nama or not jurusan or not ipk:
            messagebox.showwarning(
                "Peringatan", "Semua data harus diisi!"
            )
            return None

        try:
            nilai_ipk = float(ipk)
        except ValueError:
            messagebox.showerror(
                "Error", "IPK harus berupa angka!"
            )
            return None

        if nilai_ipk < 0 or nilai_ipk > 4:
            messagebox.showerror(
                "Error", "IPK harus antara 0 sampai 4!"
            )
            return None

        return nim, nama, jurusan, nilai_ipk

    # MEMILIH DATA DARI TABEL
    def pilih_data(self, event):
        pilihan = self.tabel.selection()

        if pilihan:
            data = self.tabel.item(pilihan[0], "values")

            self.nim.set(data[0])
            self.nama.set(data[1])
            self.jurusan.set(data[2])
            self.ipk.set(data[3])

    # 3D. PENCARIAN BERDASARKAN NIM ATAU NAMA
    def cari_mahasiswa(self):
        keyword = self.cari.get().strip().lower()

        self.tabel.delete(*self.tabel.get_children())

        for m in self.data_mahasiswa.values():
            if (
                keyword in m.nim.lower()
                or keyword in m.nama.lower()
            ):
                self.tabel.insert(
                    "", "end",
                    values=(
                        m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"
                    )
                )

    # 3E. FILTER BERDASARKAN JURUSAN
    def filter_data(self, event=None):
        jurusan = self.filter_jurusan.get()

        self.tabel.delete(*self.tabel.get_children())

        for m in self.data_mahasiswa.values():
            if jurusan == "Semua" or m.jurusan == jurusan:
                self.tabel.insert(
                    "", "end",
                    values=(
                        m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"
                    )
                )

    # 4A. MENGHITUNG RATA-RATA IPK SEMUA MAHASISWA
    def rata_ipk(self):
        if not self.data_mahasiswa:
            messagebox.showwarning(
                "Peringatan", "Belum ada data mahasiswa!"
            )
            return

        total = sum(
            m.ipk for m in self.data_mahasiswa.values()
        )

        rata = total / len(self.data_mahasiswa)

        messagebox.showinfo(
            "Rata-rata IPK",
            f"Rata-rata IPK mahasiswa: {rata:.2f}"
        )

    # 4B. MENAMPILKAN MAHASISWA DENGAN IPK TERTINGGI
    def ipk_tertinggi(self):
        if not self.data_mahasiswa:
            messagebox.showwarning(
                "Peringatan", "Belum ada data mahasiswa!"
            )
            return

        tertinggi = max(
            self.data_mahasiswa.values(),
            key=lambda m: m.ipk
        )

        messagebox.showinfo(
            "IPK Tertinggi",
            f"NIM: {tertinggi.nim}\n"
            f"Nama: {tertinggi.nama}\n"
            f"Jurusan: {tertinggi.jurusan}\n"
            f"IPK: {tertinggi.ipk:.2f}"
        )

    # 4C. EKSPOR DATA KE FILE TEKS
    def ekspor(self):
        if not self.data_mahasiswa:
            messagebox.showwarning(
                "Peringatan", "Tidak ada data untuk diekspor!"
            )
            return

        lokasi = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text File", "*.txt")],
            title="Simpan Data Mahasiswa"
        )

        if not lokasi:
            return

        try:
            with open(lokasi, "w", encoding="utf-8") as file:
                file.write("DATA MAHASISWA\n")
                file.write("=" * 50 + "\n")

                for m in self.data_mahasiswa.values():
                    file.write(m.info() + "\n")

            messagebox.showinfo(
                "Sukses", "Data berhasil diekspor ke file TXT!"
            )

        except OSError as e:
            messagebox.showerror(
                "Error", f"Gagal menyimpan file: {e}"
            )

    # MEMBERSIHKAN FORM INPUT
    def bersihkan(self):
        self.nim.set("")
        self.nama.set("")
        self.jurusan.set("")
        self.ipk.set("")
        self.cari.set("")


# ==================================================
# 5C. KODE TERSTRUKTUR DAN MUDAH DIBACA
# PROGRAM UTAMA
# ==================================================
if __name__ == "__main__":
    root = tk.Tk()
    app = ManajemenMahasiswa(root)
    root.mainloop()
