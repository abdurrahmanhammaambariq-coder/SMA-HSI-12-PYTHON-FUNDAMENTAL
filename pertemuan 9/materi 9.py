s = "Belajar Python itu Menyenangkan " 

# Mengambil karakter pertama 
karakter_pertama = s [0]
print(f"Karakter di indeks 0 adalah: '{karakter_pertama}'") # Output: 'B' 

# Mengambil karakter terakhir
karakter_kelima = s [13]
print(f"Karakter di indeks 13 adalah: '{karakter_kelima}'") # Output: 'n' 

# Mengambil karakter di indeks 13 
karakter_ke_14 = s [7]
print(f"Karakter di indeks 7 adalah: '{karakter_ke_14}'") # Output: ' '

s = "Belajar Python itu Menyenangkan " 

# Mengambil karakter pertama 
karakter_pertama = s [:7]
print(f"Karakter di indeks 0 adalah: '{karakter_pertama}'") # Output: 'B' 

# Mengambil karakter terakhir
karakter_kelima = s [8:14]
print(f"Karakter di indeks 13 adalah: '{karakter_kelima}'") # Output: 'n' 

# Mengambil karakter di indeks 13 
karakter_ke_14 = s [19:32]
print(f"Karakter di indeks 8 adalah: '{karakter_ke_14}'") # Output: ' '

kata = input("Masukkan sebuah kata: ")
dibalik = kata[::-1]
print(f"Kata setelah dibalik: {dibalik}")

# Cek dibalik
if kata == dibalik:
    print("dibalik")
else:
    print("dibalik")

kalimat = "AkumAkaNANda  "
kode_rahasia = kalimat[::3]
print(f"Kode rahasia: {kode_rahasia}")

nama_salah = "dUDI sANTOSO"

kata_pertama = "B" + nama_salah[1].lower() + nama_salah[2].lower() + nama_salah[3].lower()
spasi = nama_salah[4]
kata_kedua = nama_salah[5].upper() + nama_salah[6].lower() + nama_salah[7].lower() + nama_salah[8].lower() + nama_salah[9].lower() + nama_salah[10].lower() + nama_salah[11].lower()

nama_benar = kata_pertama + spasi + kata_kedua
print(nama_benar)  # Output: Budi Santoso




