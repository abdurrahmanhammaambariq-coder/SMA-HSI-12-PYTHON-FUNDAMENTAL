''' Buat program untuk menghitung jumlah kuadrat dari N bilangan bulat pertama.
Minta pengguna memasukkan sebuah angka N. Gunakan while loop untuk menghitung 
1² + 2² + 3² + ... + N².
Cetak hasil akhirnya.
Contoh Input: 
N = 3
Output yang diharapkan: Jumlah kuadrat dari 3 bilangan pertama adalah: 14 (karena 11 + 22 + 3*3 = 1 + 4 + 9 = 14)'''

N = int(input("mana angka nya: "))

hasil = 0
i = 1

while i <= N:
    hasil += i*i
    i += 1

print(f"ini yang lu mau kan {N} bilangannya {hasil}")
