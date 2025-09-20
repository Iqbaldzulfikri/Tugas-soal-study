# Soal: Sistem Perhitungan Nilai Rata-Rata Siswa
# Nilai contoh: matematika=85, bahasaInggris=90, ipa=78

# 1. Deklarasi variabel
matematika = 85
bahasaInggris = 90
ipa = 78

# 2. Perhitungan rata-rata
nilaiRataRata = (matematika + bahasaInggris + ipa) / 3

# 3. Tipe data dan output
print("Nilai Matematika :", matematika)
print("Nilai Bahasa Inggris :", bahasaInggris)
print("Nilai IPA :", ipa)

# tampilkan rata-rata (bentuk default)
print("Nilai Rata-Rata (default) :", nilaiRataRata)

# tampilkan rata-rata dengan format 2 desimal
print("Nilai Rata-Rata (2 desimal) :", f"{nilaiRataRata:.2f}")

# tampilkan tipe data hasil perhitungan
print("Tipe data nilaiRataRata :", type(nilaiRataRata))

# 4. Struktur kondisi (if-else) untuk status kelulusan
if nilaiRataRata >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"

print("Status Kelulusan :", status)
