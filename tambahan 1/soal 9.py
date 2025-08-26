''' Latihan 9: Mencari Bilangan Prima Pertama
Buat program untuk menemukan dan mencetak 5 bilangan prima pertama setelah angka 1. Bilangan prima adalah bilangan yang hanya bisa dibagi oleh 1 dan dirinya sendiri.
Gunakan while loop luar untuk memastikan kamu sudah menemukan 5 bilangan prima.
Gunakan for loop di dalamnya untuk mengecek apakah sebuah angka bisa dibagi oleh angka lain selain 1 dan dirinya sendiri.
Kamu akan butuh sebuah "flag" (variabel boolean) untuk menandai apakah sebuah angka prima atau
tidak'''

awal_prima = 0
angka = 2

while awal_prima < 5:
    hasil = True
    for i in range(2, angka):
        if angka % i == 0:
            hasil = False
            break

    if hasil:
     print(angka)
     awal_prima += 1

    angka += 1
