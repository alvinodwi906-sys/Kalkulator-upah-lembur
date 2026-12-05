
# ====================================
# KALKULATOR UPAH LEMBUR KARYAWAN
# ====================================

print("===================================")
print("   KALKULATOR UPAH LEMBUR KARYAWAN")
print("===================================")

# Input data karyawan
nama = input("Masukkan nama karyawan: ")
gaji = float(input("Masukkan gaji bulanan (Rp): "))
jam_lembur = float(input("Masukkan jumlah jam lembur: "))

# Menghitung upah per jam
upah_per_jam = gaji / 173

# Menghitung upah lembur
upah_lembur = 0

if jam_lembur <= 0:
    upah_lembur = 0

elif jam_lembur <= 1:
    upah_lembur = jam_lembur * 1.5 * upah_per_jam

else:
    upah_lembur = (1.5 * upah_per_jam) + (
        (jam_lembur - 1) * 2 * upah_per_jam
    )

# Menghitung total gaji
total_gaji = gaji + upah_lembur

# Menampilkan hasil
print("\n===================================")
print("         HASIL PERHITUNGAN")
print("===================================")

print("Nama Karyawan :", nama)
print("Gaji Bulanan  : Rp{:,.0f}".format(gaji))
print("Jam Lembur    :", jam_lembur, "jam")
print("Upah Per Jam  : Rp{:,.0f}".format(upah_per_jam))
print("Upah Lembur   : Rp{:,.0f}".format(upah_lembur))
print("-----------------------------------")
print("TOTAL GAJI    : Rp{:,.0f}".format(total_gaji))
print("===================================")

