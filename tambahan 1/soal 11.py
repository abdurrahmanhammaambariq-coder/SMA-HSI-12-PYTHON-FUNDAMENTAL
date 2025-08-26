#  Latihan 11: Nested Loops untuk Pola Angka
#  Gunakan nested loops untuk menghasilkan pola angka berikut
# Petunjuk: Loop luar mengontrol angka baris (1 sampai 5). Loop dalam mengontrol berapa kali angka
#  tersebut dicetak di baris itu

Angka = 5
for baris in range(1, Angka + 1):
    for kolam in range(1,baris + 1):
        print(baris, end=" ")
    print()