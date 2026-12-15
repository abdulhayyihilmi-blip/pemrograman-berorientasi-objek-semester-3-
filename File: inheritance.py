
# ==================================================
# A. PRAKTIKKAN CONTOH SINGLE INHERITANCE
# ==================================================

class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        return f"Kendaraan: {self.merk} ({self.tahun})"


class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        return f"Mobil: {self.merk}, {self.jumlah_pintu} pintu ({self.tahun})"


# Instansiasi
k = Kendaraan("Yamaha", 2020)
m = Mobil("Toyota", 2022, 4)

print(k.info())
print(m.info())


# ==================================================
# B. BUAT CLASS PERSON DENGAN ATRIBUT NAMA DAN UMUR
# ==================================================

class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"


# ==================================================
# C. CLASS MAHASISWA MEWARISI PERSON, TAMBAH ATRIBUT NIM
# ==================================================

class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        # D. GUNAKAN SUPER() UNTUK INISIALISASI PARENT CLASS
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun, NIM: {self.nim}"


# ==================================================
# E. INSTANSIASI OBJEK DAN PANGGIL METHOD INFO()
# ==================================================

p = Person("Andi", 20)
mhs = Mahasiswa("Budi", 21, "202512038")

print("\nData Person:")
print(p.info())

print("\nData Mahasiswa:")
print(mhs.info())


# ==================================================
# F. CAPTURE HASIL EKSEKUSI DAN SIMPAN DI GITHUB
# ==================================================
# Bagian ini dilakukan secara manual:
# 1. Jalankan program di VS Code.
# 2. Screenshot hasil eksekusi.
# 3. Simpan file inheritance.py.
# 4. Upload file dan screenshot ke GitHub.
