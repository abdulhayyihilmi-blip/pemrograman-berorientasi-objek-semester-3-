class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []

    def tambah_mahasiswa(self, mhs):
        self.mahasiswa.append(mhs)

    def daftar_mahasiswa(self):
        return [m.nama for m in self.mahasiswa]

    # a. Method baru: jumlah_mahasiswa()
    def jumlah_mahasiswa(self):
        return len(self.mahasiswa)


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama


# Contoh penggunaan dari modul
mk = MataKuliah("TI101", "Pemrograman Dasar")
m1 = Mahasiswa("23001", "Budi")
m2 = Mahasiswa("23002", "Siti")

mk.tambah_mahasiswa(m1)
mk.tambah_mahasiswa(m2)

print(mk.daftar_mahasiswa())

# b. Buat 2 mata kuliah dan 3 mahasiswa
print("\n=== Latihan Praktikum ===")
mk1 = MataKuliah("TI101", "Pemrograman Dasar")
mk2 = MataKuliah("TI102", "Sistem Basis Data")

mhs1 = Mahasiswa("23001", "Budi")
mhs2 = Mahasiswa("23002", "Siti")
mhs3 = Mahasiswa("23003", "Andi")

# Daftarkan mahasiswa ke masing-masing mata kuliah
mk1.tambah_mahasiswa(mhs1)
mk1.tambah_mahasiswa(mhs2)
mk1.tambah_mahasiswa(mhs3)

mk2.tambah_mahasiswa(mhs1)
mk2.tambah_mahasiswa(mhs3)

# c. Tampilkan daftar mahasiswa dan jumlahnya
for mk_item in (mk1, mk2):
    print(f"\nMata Kuliah : {mk_item.kode} - {mk_item.nama}")
    print("Daftar      :", mk_item.daftar_mahasiswa())
    print("Jumlah      :", mk_item.jumlah_mahasiswa())