
class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # B. Method __len__ untuk panjang nama
    def __len__(self):
        return len(self.nama)

    # C. Method __eq__ untuk membandingkan nilai
    def __eq__(self, other):
        return self.nilai == other.nilai


# A. Contoh penggunaan kode dari modul
m1 = Mahasiswa("Pouster", 80)
m2 = Mahasiswa("Ahmad", 90)

print(m1)
print(m2)

if m2 > m1:
    print(f"{m2.nama} memiliki nilai lebih tinggi")

print("Total nilai:", m1 + m2)
print("Nilai Ahmad x 2 =", m2 * 2)


# B. Menguji method __len__
print("\nB. Panjang nama mahasiswa")
print("Panjang nama Ahmad:", len(m2))


# C. Menguji method __eq__
m3 = Mahasiswa("Budi", 80)

print("\nC. Perbandingan nilai mahasiswa")
print("Nilai m1 dan m2 sama:", m1 == m2)
print("Nilai m1 dan m3 sama:", m1 == m3)


# D. Membuat minimal 2 objek dan menguji semua operasi
list_mahasiswa = [m1, m2, m3]

print("\nD. Representasi string")
for m in list_mahasiswa:
    print(m)

print("\nD. Perbandingan kesetaraan menggunakan ==")
print(m1 == m2)
print(m1 == m3)

print("\nD. Operasi matematika")
print("m1 + m2 =", m1 + m2)
print("m1 * 2 =", m1 * 2)

print("\nD. Sorting mahasiswa berdasarkan nilai")
hasil_sort = sorted(list_mahasiswa, key=lambda x: x.nilai)

for m in hasil_sort:
    print(m)


# E. Capture hasil eksekusi dan simpan di GitHub
