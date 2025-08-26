''' Buat program yang meminta pengguna memasukkan umur mereka. Program harus terus meminta input
selama pengguna memasukkan nilai yang tidak valid (bukan angka atau angka di luar rentang wajar, misal <
0 atau > 100). Gunakan while True loop, try-except untuk menangani ValueError, dan if untuk mengecek rentang. Jika input sudah valid, cetak umur tersebut dan hentikan loop dengan 
break
'''

while True:
    try:
        umur = int(input("umur lu berapa sekarang? "))
        if 0 <= umur <= 100:
            print(f"umur lu {umur} tahun")
            break 
        else:
            print("tua amat lu")

    except ValueError:
         print("salah")
          



