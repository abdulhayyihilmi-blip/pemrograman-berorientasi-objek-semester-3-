class ManajerInventori:
    def __init__(self):
        # Inventori disimpan dalam dictionary: {nama_barang: stok}
        self.inventori = {}

    # a & b. Menambah barang / menambah stok
    def tambah_barang(self, nama, jumlah):
        if jumlah <= 0:
            return "Jumlah tambah harus positif"
        if nama in self.inventori:
            self.inventori[nama] += jumlah
            return f"Stok {nama} bertambah {jumlah}. Stok sekarang: {self.inventori[nama]}"
        self.inventori[nama] = jumlah
        return f"Barang baru {nama} ditambahkan dengan stok {jumlah}"

    # a & b. Menghapus barang / mengurangi stok
    def hapus_barang(self, nama, jumlah=None):
        if nama not in self.inventori:
            return f"Barang {nama} tidak ditemukan"

        # Jika jumlah tidak diisi, hapus barang sepenuhnya
        if jumlah is None:
            del self.inventori[nama]
            return f"Barang {nama} dihapus dari inventori"

        if jumlah <= 0:
            return "Jumlah kurang harus positif"
        if jumlah > self.inventori[nama]:
            return f"Stok {nama} tidak mencukupi (stok: {self.inventori[nama]})"

        self.inventori[nama] -= jumlah
        if self.inventori[nama] == 0:
            del self.inventori[nama]
            return f"Stok {nama} habis, barang dihapus dari inventori"
        return f"Stok {nama} berkurang {jumlah}. Stok sekarang: {self.inventori[nama]}"

    # a. Melihat seluruh inventori
    def lihat_inventori(self):
        if not self.inventori:
            return "Inventori kosong"
        hasil = "=== Daftar Inventori ===\n"
        for no, (nama, stok) in enumerate(self.inventori.items(), start=1):
            hasil += f"{no}. {nama}: {stok}\n"
        return hasil.rstrip()


# c. Demonstrasi semua method
inv = ManajerInventori()

print("--- Lihat inventori awal ---")
print(inv.lihat_inventori())

print("\n--- Tambah barang ---")
print(inv.tambah_barang("Laptop", 10))
print(inv.tambah_barang("Mouse", 25))
print(inv.tambah_barang("Keyboard", 15))

print("\n--- Tambah stok barang yang sudah ada ---")
print(inv.tambah_barang("Mouse", 5))

print("\n--- Lihat inventori ---")
print(inv.lihat_inventori())

print("\n--- Kurangi stok ---")
print(inv.hapus_barang("Laptop", 3))
print(inv.hapus_barang("Mouse", 100))

print("\n--- Hapus barang sepenuhnya ---")
print(inv.hapus_barang("Keyboard"))
print(inv.hapus_barang("Monitor"))

print("\n--- Lihat inventori akhir ---")
print(inv.lihat_inventori())
