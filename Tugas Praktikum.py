from datetime import date


# ===== Class Buku =====
class Buku:
    def __init__(self, judul, penulis, kode_buku, stok, lokasi_rak):
        self.judul = judul                  # public
        self.penulis = penulis              # public
        self.kode_buku = kode_buku          # public
        self._stok = stok                   # protected
        self.__lokasi_rak = lokasi_rak      # private

    # getter / setter lokasi rak
    def get_lokasi_rak(self):
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru):
        if not lokasi_baru:
            raise ValueError("Lokasi rak tidak boleh kosong.")
        self.__lokasi_rak = lokasi_baru

    def get_stok(self):
        return self._stok

    # tambah_stok, kurangi_stok
    def tambah_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah tambah stok harus positif.")
        self._stok += jumlah
        return self._stok

    def kurangi_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah kurang stok harus positif.")
        if jumlah > self._stok:
            raise ValueError("Stok tidak mencukupi.")
        self._stok -= jumlah
        return self._stok

    def info_buku(self):
        return (f"[{self.kode_buku}] {self.judul} - {self.penulis} | "
                f"Stok: {self._stok} | Rak: {self.__lokasi_rak}")


# ===== Class Peminjaman =====
class Peminjaman:
    def __init__(self, buku, tanggal_pinjam):
        self.buku = buku                    # association: Peminjaman <-> Buku
        self.kode_buku = buku.kode_buku
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = None
        self.status = "Dipinjam"

    def info_peminjaman(self):
        kembali = self.tanggal_kembali if self.tanggal_kembali else "-"
        return (f"{self.kode_buku} - {self.buku.judul} | "
                f"Pinjam: {self.tanggal_pinjam} | Kembali: {kembali} | "
                f"Status: {self.status}")


# ===== Class Anggota =====
class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=3):
        self.id_anggota = id_anggota        # public
        self.nama = nama                    # public
        self._maks_pinjam = maks_pinjam     # protected
        self.__status_aktif = True          # private
        self.daftar_peminjaman = []         # aggregation: Anggota <-> Peminjaman

    # getter / setter status
    def get_status(self):
        return self.__status_aktif

    def set_status(self, status):
        if not isinstance(status, bool):
            raise ValueError("Status harus True (aktif) atau False (nonaktif).")
        self.__status_aktif = status

    def jumlah_sedang_dipinjam(self):
        return sum(1 for p in self.daftar_peminjaman if p.status == "Dipinjam")

    def pinjam_buku(self, buku, tanggal_pinjam):
        if not self.__status_aktif:
            return f"{self.nama} tidak dapat meminjam: status anggota tidak aktif"
        if self.jumlah_sedang_dipinjam() >= self._maks_pinjam:
            return f"{self.nama} tidak dapat meminjam: batas maksimal {self._maks_pinjam} buku"
        for p in self.daftar_peminjaman:
            if p.kode_buku == buku.kode_buku and p.status == "Dipinjam":
                return f"{self.nama} sedang meminjam '{buku.judul}'"
        try:
            buku.kurangi_stok(1)
        except ValueError:
            return f"Stok buku '{buku.judul}' habis"
        self.daftar_peminjaman.append(Peminjaman(buku, tanggal_pinjam))
        return f"{self.nama} berhasil meminjam '{buku.judul}'"

    def kembalikan_buku(self, kode_buku, tanggal_kembali):
        for p in self.daftar_peminjaman:
            if p.kode_buku == kode_buku and p.status == "Dipinjam":
                p.tanggal_kembali = tanggal_kembali
                p.status = "Dikembalikan"
                p.buku.tambah_stok(1)
                return f"{self.nama} berhasil mengembalikan '{p.buku.judul}'"
        return f"{self.nama} tidak sedang meminjam buku {kode_buku}"

    def info_anggota(self):
        status = "Aktif" if self.__status_aktif else "Nonaktif"
        return (f"{self.id_anggota} - {self.nama} | Status: {status} | "
                f"Maks pinjam: {self._maks_pinjam} | "
                f"Sedang dipinjam: {self.jumlah_sedang_dipinjam()}")


# ===== Class Perpustakaan =====
class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_buku = []
        self.daftar_anggota = []

    # composition: Buku dibuat di dalam Perpustakaan
    def tambah_buku(self, judul, penulis, kode_buku, stok, lokasi_rak):
        buku = Buku(judul, penulis, kode_buku, stok, lokasi_rak)
        self.daftar_buku.append(buku)
        return buku

    def daftarkan_anggota(self, anggota):
        self.daftar_anggota.append(anggota)
        return anggota


def tampil_info_buku(perpus):
    for b in perpus.daftar_buku:
        print(b.info_buku())


def tampil_peminjaman(anggota):
    print(f"Peminjaman {anggota.nama}:")
    if not anggota.daftar_peminjaman:
        print("   (belum ada)")
    for p in anggota.daftar_peminjaman:
        print("  ", p.info_peminjaman())


if __name__ == "__main__":
    # ===== d. Instansiasi =====
    perpus = Perpustakaan("Perpustakaan STITEK")

    # 1. Buat 3 buku
    b1 = perpus.tambah_buku("Pemrograman Python", "John Doe", "B001", 5, "A-01")
    b2 = perpus.tambah_buku("Struktur Data", "Jane Doe", "B002", 3, "A-02")
    b3 = perpus.tambah_buku("Sistem Basis Data", "M. Urip", "B003", 2, "B-01")

    # 2. Buat 2 anggota
    a1 = perpus.daftarkan_anggota(Anggota("A001", "Budi"))
    a2 = perpus.daftarkan_anggota(Anggota("A002", "Siti"))

    # ===== e. Demonstrasi dengan print() =====
    print(f"===== {perpus.nama} =====")

    print("\n--- 1. Informasi Buku dan Stoknya (awal) ---")
    tampil_info_buku(perpus)

    print("\n--- 2. Informasi Anggota (awal) ---")
    for a in perpus.daftar_anggota:
        print(a.info_anggota())

    # 3. Anggota 1 pinjam 2 buku
    print("\n--- Proses Peminjaman ---")
    print(a1.pinjam_buku(b1, date(2025, 1, 10)))
    print(a1.pinjam_buku(b2, date(2025, 1, 10)))
    # 4. Anggota 2 pinjam 1 buku
    print(a2.pinjam_buku(b3, date(2025, 1, 11)))

    print("\n--- Informasi Buku setelah Peminjaman ---")
    tampil_info_buku(perpus)

    print("\n--- 3. Daftar Peminjaman Masing-masing Anggota ---")
    tampil_peminjaman(a1)
    tampil_peminjaman(a2)

    # 5. Pengembalian buku
    print("\n--- Proses Pengembalian ---")
    print(a1.kembalikan_buku("B001", date(2025, 1, 17)))

    print("\n--- Informasi Buku setelah Pengembalian ---")
    tampil_info_buku(perpus)

    print("\n--- Daftar Peminjaman setelah Pengembalian ---")
    tampil_peminjaman(a1)
    tampil_peminjaman(a2)

    print("\n--- Informasi Anggota (akhir) ---")
    for a in perpus.daftar_anggota:
        print(a.info_anggota())

    # ===== Demonstrasi Encapsulation =====
    print("\n--- Demonstrasi Encapsulation ---")
    print("Lokasi rak B001 (getter):", b1.get_lokasi_rak())
    b1.set_lokasi_rak("C-05")
    print("Lokasi rak B001 (setelah setter):", b1.get_lokasi_rak())

    try:
        print(b1.__lokasi_rak)
    except AttributeError as e:
        print("Akses langsung private -> AttributeError:", e)

    a2.set_status(False)
    print(a2.pinjam_buku(b1, date(2025, 1, 20)))
    a2.set_status(True)