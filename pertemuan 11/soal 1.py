'''Latihan 1: Tampilkan Semua Uppercase
Buat file 
puisi.txt
. Tulis program yang:
. Meminta pengguna memasukkan nama file (puisi.txt).
. Membaca file tersebut baris per baris.
. Mencetak setiap baris ke layar dalam format HURUF KAPITAL SEMUA'''

# Program: Tampilkan Semua Uppercase dari file

# Meminta nama file dari pengguna
file_lu = input("file lu mana: ")

try:
    # Membuka file dan membaca isinya
    with open(file_lu, "r") as file:
        for baris in file:
            # Cetak setiap baris dalam huruf kapital
            print(baris.upper(), end="")

except FileNotFoundError:
    print("File lu salah kocak. mana file lu.")

    









