
# ==================================================
# A. BUAT DUA CLASS BERBEDA (LAPTOP, SMARTPHONE)
#    DENGAN METHOD NYALAKAN()
# ==================================================

class Laptop:
    def nyalakan(self):
        return "Laptop menyala dan siap digunakan"


class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala dan siap digunakan"


# ==================================================
# B. BUAT FUNGSI TES_NYALA(OBJ)
#    YANG MEMANGGIL METHOD NYALAKAN()
# ==================================================

def tes_nyala(obj):
    print(obj.nyalakan())


# ==================================================
# C. DEMONSTRASI DUCK TYPING UNTUK KEDUA OBJEK
# ==================================================

laptop = Laptop()
smartphone = Smartphone()

tes_nyala(laptop)
tes_nyala(smartphone)


# ==================================================
# D. CAPTURE HASIL EKSEKUSI DAN SIMPAN DI GITHUB
# ==================================================
# 1. Jalankan program di VS Code.
# 2. Screenshot hasil eksekusi.
# 3. Simpan file duck_typing.py.
# 4. Upload file dan screenshot ke GitHub.
