# ===== Custom Exception =====
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass


# (b) dilempar jika umur < 5
class UmurTerlaluMudaError(UmurTidakValidError):
    """Umur di bawah batas minimum (5 tahun)."""
    pass


# (c) dilempar jika umur > 100
class UmurTerlaluTuaError(UmurTidakValidError):
    """Umur di atas batas maksimum (100 tahun)."""
    pass


# (e) dilempar jika umur < 18 saat daftar akun
class AkunTidakDiizinkanError(Exception):
    """Umur belum memenuhi syarat untuk membuat akun."""
    pass


def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:                                        # (b)
        raise UmurTerlaluMudaError("Umur terlalu muda, minimal 5 tahun.")
    if umur > 150:
        raise UmurTidakValidError("Umur terlalu besar, periksa kembali input.")
    if umur > 100:                                      # (c)
        raise UmurTerlaluTuaError("Umur terlalu tua, maksimal 100 tahun.")
    return umur


# (e) fungsi daftar_akun
def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError(
            "Akun tidak diizinkan, umur minimal 18 tahun.")
    return f"Akun berhasil didaftarkan untuk umur {umur} tahun."


if __name__ == "__main__":
    # (d) ulangi input sampai valid
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except UmurTerlaluMudaError as e:
            print("Error (muda):", e)
        except UmurTerlaluTuaError as e:
            print("Error (tua):", e)
        except UmurTidakValidError as e:
            print("Error:", e)
        else:
            print("Umur berhasil disimpan:", umur)
            break

    # (e) coba daftar akun
    try:
        print(daftar_akun(umur))
    except AkunTidakDiizinkanError as e:
        print("Pendaftaran gagal:", e)