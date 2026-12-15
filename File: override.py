
# ==================================================
# A. CLASS BENTUK DENGAN METHOD LUAS() MENGEMBALIKAN 0
# ==================================================

class Bentuk:
    def luas(self):
        return 0


# ==================================================
# B. CLASS PERSEGI DAN LINGKARAN
#    YANG MENG-OVERRIDE METHOD LUAS()
# ==================================================

class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi


class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return 3.14 * self.jari_jari * self.jari_jari


# ==================================================
# C. DEMONSTRASI PEMANGGILAN METHOD LUAS()
#    DARI OBJEK MASING-MASING CLASS
# ==================================================

bentuk = Bentuk()
persegi = Persegi(5)
lingkaran = Lingkaran(7)

print("Luas Bentuk:", bentuk.luas())
print("Luas Persegi:", persegi.luas())
print("Luas Lingkaran:", lingkaran.luas())


# ==================================================
# D. CAPTURE HASIL EKSEKUSI DAN SIMPAN DI GITHUB
# ==================================================
# 1. Jalankan program di VS Code.
# 2. Screenshot hasil eksekusi.
# 3. Simpan file override.py.
# 4. Upload file dan screenshot ke GitHub.
