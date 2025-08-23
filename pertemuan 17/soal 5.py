# Membuat tuple hari (Senin sampai Minggu)
hari = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu")

# Membuat tuple angka_ganjil dengan satu elemen
# Penting: kalau hanya 1 elemen, harus ada koma di belakang angkanya!
angka_ganjil = (7,)

# Cetak tuple dan tipe datanya
print("Tuple hari:", hari)
print("Tipe hari:", type(hari))

print("Tuple angka_ganjil:", angka_ganjil)
print("Tipe angka_ganjil:", type(angka_ganjil))

# Tuple awal
koordinat_awal = (10, 20)

# Membuat tuple baru berdasarkan koordinat_awal
# Kita ambil elemen pertama koordinat_awal[0], lalu ganti nilai kedua dengan 25
koordinat_baru = (koordinat_awal[0], 25)

print("Koordinat awal:", koordinat_awal)
print("Koordinat baru:", koordinat_baru )

# Tuple warna
warna = (255, 165, 0)

# Tuple assignment (unpacking)
red, green, blue = warna

# Cetak hasil
print("Red  :", red)
print("Green:", green)
print("Blue :", blue )

# Membuat dictionary papan_catur
papan_catur = {}

# Isi beberapa posisi dengan tuple sebagai key
papan_catur[(1, 'a')] = "Benteng Putih"
papan_catur[(1, 'b')] = "Kuda Putih"
papan_catur[(8, 'h')] = "Benteng Hitam"
papan_catur[(8, 'g')] = "Kuda Hitam"

# Akses posisi tertentu
print("Posisi (1, 'a') berisi:", papan_catur[(1, 'a')])
print("Posisi (8, 'h') berisi:", papan_catur[(8, 'h')])
