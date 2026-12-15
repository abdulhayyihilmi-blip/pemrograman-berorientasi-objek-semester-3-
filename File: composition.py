
# ==================================================
# A. BUAT CLASS PENULIS DENGAN ATRIBUT NAMA
# ==================================================

class Penulis:
    def __init__(self, nama):
        self.nama = nama


# ==================================================
# B. BUAT CLASS BUKU YANG MEMILIKI PENULIS (COMPOSITION)
# ==================================================

class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Composition

    def info(self):
        return f"Buku: {self.judul}, Penulis: {self.penulis.nama}"


# ==================================================
# C. DEMONSTRASIKAN CARA MENGAKSES DATA PENULIS
#    DARI OBJEK BUKU
# ==================================================

penulis = Penulis("Andrea Hirata")
buku = Buku("Laskar Pelangi", penulis)

print("Judul Buku:", buku.judul)
print("Nama Penulis:", buku.penulis.nama)
print(buku.info())


# ==================================================
# D. CAPTURE HASIL EKSEKUSI DAN SIMPAN DI GITHUB
# ==================================================
# 1. Jalankan program di VS Code.
# 2. Screenshot hasil eksekusi.
# 3. Simpan file composition.py.
# 4. Upload file dan screenshot ke GitHub.
