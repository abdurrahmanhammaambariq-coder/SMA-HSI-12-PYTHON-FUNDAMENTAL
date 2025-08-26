'''Latihan 2: Hitung Rata-rata Spam Confidence
 Gunakan file 
mbox-short.txt
 dari 
www.py4e.com/code3/mbox-short.txt
 .
 Tulis program yang:
 . Membaca file baris per baris.
 . Mencari baris yang diawali dengan 
X-DSPAM-Confidence:
 .
 . Untuk setiap baris yang cocok, ekstrak angka desimal di akhir baris tersebut.
 . Hitung rata-rata dari semua angka yang berhasil diekstrak dan cetak hasilnya.
 Petunjuk: Gunakan 
.startswith()
 dan slicing string. Konversi hasil slicing ke 
float
'''
# Program: Hitung Rata-rata Spam Confidence

# Meminta nama file dari pengguna

file_nya = input("Masukkan nama file: ")

try:
    jo = 0.0
    ko = 0

    with open(file_nya, "r") as file:
        for baris in file:
            baris = baris.strip()  
            if baris.startswith("X-DSPAM-Confidence:"):
               nilai = float(baris.split(":")[1])
               jo += nilai
               ko += 2

    if ko > 0:
        rata2 = jo / ko
        print("Rata semua:", rata2)
    else:
        print(" X-DSPAM-Confidence mana ada woy.")

except FileNotFoundError:
    print("salah tidak ada disini")

