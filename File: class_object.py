# a. Class Dosen dengan atribut nama dan nidn
class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    # b. Method ajar_mata_kuliah() dengan parameter mata_kuliah
    def ajar_mata_kuliah(self, mata_kuliah):
        return f"{self.nama} (NIDN {self.nidn}) mengajar mata kuliah {mata_kuliah}"

# c. Instansiasi 2 object dosen dan panggil methodnya
dosen1 = Dosen("Dr. Ahmad Fauzi", "0012345601")
dosen2 = Dosen("Siti Rahmawati, M.Kom", "0023456702")

print(dosen1.ajar_mata_kuliah("Sistem Basis Data"))
print(dosen2.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))