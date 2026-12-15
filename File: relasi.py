# relasi aggregation
class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor


class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = []   # agregasi: Nilai dapat berdiri sendiri

    def tambah_nilai(self, nilai):
        self.daftar_nilai.append(nilai)

    # f. Method baru: rata_rata()
    def rata_rata(self):
        if not self.daftar_nilai:
            return 0.0
        return sum(n.skor for n in self.daftar_nilai) / len(self.daftar_nilai)


class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama


class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = []   # agregasi

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)


# relasi composition
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        self.programs = []

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi


def report_program(prodi: ProgramStudi, semua_mahasiswa: list[Mahasiswa]):
    print(f"Program Studi: {prodi.nama}")
    print("Matakuliah:", ", ".join([mk.kode for mk in prodi.daftar_matakuliah]) or "-")
    print("Mahasiswa dan rata-rata nilai:")
    for m in semua_mahasiswa:
        relevan = [n for n in m.daftar_nilai
                   if any(n.kode_mk == mk.kode for mk in prodi.daftar_matakuliah)]
        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"  {m.nim} - {m.nama}: {round(avg, 2)}")
    print("-" * 40)


if __name__ == "__main__":
    # ===== Contoh dari modul =====
    print("===== CONTOH DARI MODUL =====")
    uni = Universitas("Universitas A")
    prodi_ti = uni.buat_program("Teknik Informatika")

    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")
    prodi_ti.tambah_matakuliah(mk1)
    prodi_ti.tambah_matakuliah(mk2)

    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")

    # relasi association
    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 78))
    m2.tambah_nilai(Nilai("TI101", 90))

    report_program(prodi_ti, [m1, m2])

    # ===== Latihan Praktikum =====
    print("\n===== LATIHAN PRAKTIKUM =====")

    # a. Tambahkan 2 Program Studi baru ke objek universitas yang sudah ada
    prodi_si = uni.buat_program("Sistem Informasi")
    prodi_mi = uni.buat_program("Manajemen Informatika")
    print("Program Studi di", uni.nama, ":", [p.nama for p in uni.programs])

    # b. Tambahkan minimal 2 Mata Kuliah pada masing-masing Program Studi
    prodi_si.tambah_matakuliah(MataKuliah("SI101", "Basis Data"))
    prodi_si.tambah_matakuliah(MataKuliah("SI102", "Analisis Sistem"))
    prodi_mi.tambah_matakuliah(MataKuliah("MI101", "Pemrograman Web"))
    prodi_mi.tambah_matakuliah(MataKuliah("MI102", "Jaringan Komputer"))

    # c. Buat 3 Mahasiswa, lalu tambahkan beberapa objek Nilai
    m3 = Mahasiswa("23003", "Andi")

    m1.tambah_nilai(Nilai("SI101", 80))
    m2.tambah_nilai(Nilai("SI101", 88))
    m2.tambah_nilai(Nilai("MI101", 92))
    m3.tambah_nilai(Nilai("TI101", 70))
    m3.tambah_nilai(Nilai("MI101", 86))
    m3.tambah_nilai(Nilai("MI102", 74))

    semua_mahasiswa = [m1, m2, m3]

    # d. Tampilkan daftar mata kuliah dari setiap Program Studi
    print("\n--- Daftar Mata Kuliah per Program Studi ---")
    for prodi in uni.programs:
        print(f"{prodi.nama}:")
        for mk in prodi.daftar_matakuliah:
            print(f"   {mk.kode} - {mk.nama}")

    # e. Tampilkan daftar nilai untuk setiap mahasiswa
    print("\n--- Daftar Nilai per Mahasiswa ---")
    for m in semua_mahasiswa:
        print(f"{m.nim} - {m.nama}")
        for n in m.daftar_nilai:
            print(f"   {n.kode_mk}: {n.skor}")

    # f. Tampilkan rata-rata nilai setiap mahasiswa
    print("\n--- Rata-rata Nilai per Mahasiswa ---")
    for m in semua_mahasiswa:
        print(f"{m.nama}: {m.rata_rata():.2f}")

    # g. Panggil report_program untuk setiap Program Studi
    print("\n--- Report Program Studi ---")
    for prodi in uni.programs:
        report_program(prodi, semua_mahasiswa)