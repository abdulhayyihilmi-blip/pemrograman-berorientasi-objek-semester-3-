# a. Membuat class Buku dengan atribut: judul, penulis, tahun
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"{self.judul} (Penulis: {self.penulis}) - Tahun: {self.tahun}"


# b. Membuat list yang berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Bumi Manusia", "Pramoedya Ananta Toer", 1980),
    Buku("Sang Pemimpi", "Andrea Hirata", 2006),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Anak Semua Bangsa", "Pramoedya Ananta Toer", 1980),
]


# c. Fungsi untuk mencari buku berdasarkan penulis
def cari_buku_by_penulis(daftar, penulis):
    hasil = []
    for buku in daftar:
        if penulis.lower() in buku.penulis.lower():
            hasil.append(buku)
    return hasil


# Menampilkan seluruh daftar buku
print("=== Daftar Buku ===")
for buku in daftar_buku:
    print(buku.info())

# d. Menampilkan hasil pencarian
penulis_dicari = "Andrea Hirata"
print(f"\n=== Hasil Pencarian Buku dengan Penulis: {penulis_dicari} ===")
hasil_pencarian = cari_buku_by_penulis(daftar_buku, penulis_dicari)

if hasil_pencarian:
    for buku in hasil_pencarian:
        print(buku.info())
else:
    print("Buku tidak ditemukan.")