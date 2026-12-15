import tkinter as tk
from tkinter import messagebox, ttk


# b. Class untuk objek tugas (disimpan dalam list of objects)
class Tugas:
    def __init__(self, judul, deskripsi="", selesai=False):
        self.judul = judul
        self.deskripsi = deskripsi
        self.selesai = selesai

    def status(self):
        return "Selesai" if self.selesai else "Belum"


# a. Aplikasi GUI manajemen tugas (to-do list)
class AplikasiTodo:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("650x480")

        # b. List of objects untuk menyimpan data tugas
        self.daftar_tugas = []

        # Frame input
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack()

        tk.Label(frame_input, text="Judul Tugas:").grid(row=0, column=0, sticky=tk.W)
        self.entry_judul = tk.Entry(frame_input, width=40)
        self.entry_judul.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Deskripsi:").grid(row=1, column=0, sticky=tk.W)
        self.entry_deskripsi = tk.Entry(frame_input, width=40)
        self.entry_deskripsi.grid(row=1, column=1, padx=5, pady=5)

        # Frame tombol (c. tambah, hapus, edit, tandai selesai)
        frame_tombol = tk.Frame(root, padx=10, pady=5)
        frame_tombol.pack()

        tk.Button(frame_tombol, text="Tambah", width=12,
                  command=self.tambah_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Edit", width=12,
                  command=self.edit_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Hapus", width=12,
                  command=self.hapus_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Tandai Selesai", width=14,
                  command=self.tandai_selesai).pack(side=tk.LEFT, padx=4)

        # d. Treeview untuk menampilkan tugas
        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame_tabel, columns=("No", "Judul", "Deskripsi", "Status"),
                                 show="headings")
        self.tree.heading("No", text="No")
        self.tree.heading("Judul", text="Judul")
        self.tree.heading("Deskripsi", text="Deskripsi")
        self.tree.heading("Status", text="Status")
        self.tree.column("No", width=40, anchor=tk.CENTER)
        self.tree.column("Judul", width=180)
        self.tree.column("Deskripsi", width=250)
        self.tree.column("Status", width=80, anchor=tk.CENTER)
        self.tree.tag_configure("selesai", foreground="gray")

        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(fill=tk.BOTH, expand=True)

        # Saat baris dipilih, isinya dimuat ke kolom input (untuk diedit)
        self.tree.bind("<<TreeviewSelect>>", self.muat_ke_input)

    # ---------- Fungsi bantu ----------
    def refresh_tree(self):
        """Menampilkan ulang isi list daftar_tugas ke Treeview."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        for i, tugas in enumerate(self.daftar_tugas):
            tag = ("selesai",) if tugas.selesai else ()
            self.tree.insert("", tk.END, iid=str(i),
                             values=(i + 1, tugas.judul, tugas.deskripsi, tugas.status()),
                             tags=tag)

    def kosongkan_input(self):
        self.entry_judul.delete(0, tk.END)
        self.entry_deskripsi.delete(0, tk.END)

    def indeks_terpilih(self):
        pilihan = self.tree.selection()
        return int(pilihan[0]) if pilihan else None

    def muat_ke_input(self, event=None):
        indeks = self.indeks_terpilih()
        if indeks is not None:
            tugas = self.daftar_tugas[indeks]
            self.kosongkan_input()
            self.entry_judul.insert(0, tugas.judul)
            self.entry_deskripsi.insert(0, tugas.deskripsi)

    # ---------- c. Fitur ----------
    def tambah_tugas(self):
        judul = self.entry_judul.get().strip()
        deskripsi = self.entry_deskripsi.get().strip()

        if not judul:
            messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
            return

        self.daftar_tugas.append(Tugas(judul, deskripsi))
        self.refresh_tree()
        self.kosongkan_input()

    def edit_tugas(self):
        indeks = self.indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas yang akan diedit!")
            return

        judul = self.entry_judul.get().strip()
        if not judul:
            messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
            return

        self.daftar_tugas[indeks].judul = judul
        self.daftar_tugas[indeks].deskripsi = self.entry_deskripsi.get().strip()
        self.refresh_tree()
        self.kosongkan_input()
        messagebox.showinfo("Sukses", "Tugas berhasil diedit!")

    def hapus_tugas(self):
        indeks = self.indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas yang akan dihapus!")
            return

        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus tugas ini?"):
            del self.daftar_tugas[indeks]
            self.refresh_tree()
            self.kosongkan_input()

    def tandai_selesai(self):
        indeks = self.indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas yang akan ditandai!")
            return

        tugas = self.daftar_tugas[indeks]
        tugas.selesai = not tugas.selesai  # klik lagi untuk membatalkan
        self.refresh_tree()
        self.kosongkan_input()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodo(root)
    root.mainloop()