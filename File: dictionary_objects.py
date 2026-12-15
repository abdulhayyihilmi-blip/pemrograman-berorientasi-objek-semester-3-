# a. Membuat class Pelanggan dengan atribut: id_pelanggan, nama, email
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"{self.nama} ({self.email})"


# b. Membuat dictionary yang menyimpan objek pelanggan dengan id sebagai key
daftar_pelanggan = {
    "C001": Pelanggan("C001", "Ahmad", "ahmad@email.com"),
    "C002": Pelanggan("C002", "Budi", "budi@email.com"),
    "C003": Pelanggan("C003", "Citra", "citra@email.com"),
}


# c. Fungsi untuk menambah, menghapus, dan mencari pelanggan
def tambah_pelanggan(daftar, id_pelanggan, nama, email):
    if id_pelanggan in daftar:
        print(f"Gagal menambah: ID {id_pelanggan} sudah terdaftar.")
    else:
        daftar[id_pelanggan] = Pelanggan(id_pelanggan, nama, email)
        print(f"Pelanggan {nama} berhasil ditambahkan.")


def hapus_pelanggan(daftar, id_pelanggan):
    if id_pelanggan in daftar:
        nama = daftar[id_pelanggan].nama
        del daftar[id_pelanggan]
        print(f"Pelanggan {nama} (ID: {id_pelanggan}) berhasil dihapus.")
    else:
        print(f"Gagal menghapus: ID {id_pelanggan} tidak ditemukan.")


def cari_pelanggan(daftar, id_pelanggan):
    if id_pelanggan in daftar:
        print(f"Pelanggan ditemukan: {daftar[id_pelanggan].info()}")
    else:
        print(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")


# d. Menampilkan seluruh daftar pelanggan
def tampilkan_semua(daftar):
    print("=== Daftar Pelanggan ===")
    if not daftar:
        print("(kosong)")
    for id_pelanggan, pelanggan in daftar.items():
        print(f"{id_pelanggan}: {pelanggan.info()}")


# Pengujian
tampilkan_semua(daftar_pelanggan)

print("\n--- Tambah pelanggan ---")
tambah_pelanggan(daftar_pelanggan, "C004", "Dewi", "dewi@email.com")
tambah_pelanggan(daftar_pelanggan, "C001", "Eko", "eko@email.com")  # ID duplikat

print("\n--- Cari pelanggan ---")
cari_pelanggan(daftar_pelanggan, "C002")
cari_pelanggan(daftar_pelanggan, "C999")

print("\n--- Hapus pelanggan ---")
hapus_pelanggan(daftar_pelanggan, "C003")
hapus_pelanggan(daftar_pelanggan, "C999")

print()
tampilkan_semua(daftar_pelanggan)