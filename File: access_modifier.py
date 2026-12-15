# ===== Kode contoh dari modul =====
class ProgramStudi:
    def __init__(self, kode, ketua):
        self.kode = kode                # public
        self._ketua = ketua             # protected
        self.__anggaran = 500000000     # private

    # Getter protected
    def get_ketua(self):
        return self._ketua

    # Setter protected
    def set_ketua(self, nama_baru):
        if not nama_baru:
            raise ValueError("Nama ketua tidak boleh kosong.")
        self._ketua = nama_baru

    # Getter private (wajib karena __anggaran private)
    def get_anggaran(self):
        return self.__anggaran

    # Setter private
    def set_anggaran(self, nilai):
        if nilai < 0:
            raise ValueError("Anggaran tidak boleh negatif.")
        self.__anggaran = nilai

    def kurangi_anggaran(self, jumlah):
        if jumlah < 0:
            raise ValueError("Jumlah harus positif.")
        if jumlah > self.__anggaran:
            raise ValueError("Anggaran tidak mencukupi.")
        self.__anggaran -= jumlah
        return self.__anggaran


# ===== Latihan Praktikum =====
# a. Class Mahasiswa: nim & nama public, semester protected, IPK private
class Mahasiswa:
    def __init__(self, nim, nama, semester, ipk):
        self.nim = nim                  # public
        self.nama = nama                # public
        self._semester = semester       # protected
        self.__ipk = ipk                # private

    # Getter & setter semester (protected)
    def get_semester(self):
        return self._semester

    def set_semester(self, semester_baru):
        if semester_baru < 1:
            raise ValueError("Semester harus minimal 1.")
        self._semester = semester_baru

    # Getter & setter IPK (private)
    def get_ipk(self):
        return self.__ipk

    def set_ipk(self, ipk_baru):
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus antara 0.0 dan 4.0.")
        self.__ipk = ipk_baru

    def tampilkan(self):
        print("NIM      :", self.nim)
        print("Nama     :", self.nama)
        print("Semester :", self.get_semester())
        print("IPK      :", self.get_ipk())


if __name__ == "__main__":
    # ----- Contoh penggunaan dari modul -----
    print("=== Contoh ProgramStudi ===")
    ps = ProgramStudi("TI", "Pak Wayan")

    print("Kode:", ps.kode)
    print("Ketua Prodi:", ps.get_ketua())
    print("Anggaran:", ps.get_anggaran())

    ps.set_ketua("Bu Diah")
    print("Ketua Prodi (baru):", ps.get_ketua())

    ps.kurangi_anggaran(100000000)
    print("Anggaran Tersisa:", ps.get_anggaran())

    # ----- b. Buat 2 objek Mahasiswa dan tampilkan datanya -----
    print("\n=== Data Awal Mahasiswa ===")
    mhs1 = Mahasiswa("23001", "Budi", 3, 3.40)
    mhs2 = Mahasiswa("23002", "Siti", 5, 3.85)

    print("\n--- Mahasiswa 1 ---")
    mhs1.tampilkan()
    print("\n--- Mahasiswa 2 ---")
    mhs2.tampilkan()

    # ----- c. Ganti semester dan IPK -----
    print("\n=== Setelah Semester dan IPK Diganti ===")
    mhs1.set_semester(4)
    mhs1.set_ipk(3.55)
    mhs2.set_semester(6)
    mhs2.set_ipk(3.90)

    print("\n--- Mahasiswa 1 ---")
    mhs1.tampilkan()
    print("\n--- Mahasiswa 2 ---")
    mhs2.tampilkan()

    # ----- Demonstrasi perbedaan akses (untuk analisis poin d) -----
    print("\n=== Demonstrasi Akses ===")
    print("Public    (mhs1.nama)      :", mhs1.nama)
    print("Protected (mhs1._semester) :", mhs1._semester)

    try:
        print(mhs1.__ipk)
    except AttributeError as e:
        print("Private   (mhs1.__ipk)     : AttributeError ->", e)

    print("Name mangling (mhs1._Mahasiswa__ipk):", mhs1._Mahasiswa__ipk)

    try:
        mhs1.set_ipk(5.0)
    except ValueError as e:
        print("Validasi set_ipk(5.0)      :", e)