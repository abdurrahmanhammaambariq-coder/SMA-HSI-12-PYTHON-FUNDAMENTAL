# soal 1
# Mulai dari 10
count = 10

# Selama count masih lebih dari 0, cetak dan kurangi 1
while count > 0:
    print(count)
    count -= 1  # Kurangi 1 setiap kali loop

# Setelah loop selesai
print("Blastoff!")

# soal 2
angka_rahasia = 7  # Angka yang harus ditebak

while True:
    # Minta input dari user dan ubah jadi integer
    tebakan = int(input("Tebak angka (1-10): "))

    if tebakan == angka_rahasia:
        print("Selamat, tebakan Anda benar!")
        break  # Keluar dari loop jika benar
    else:
        print("Salah, coba lagi!")

print("Terima kasih sudah bermain!")

# soal 3
total = 0      # Total semua angka
count = 0      # Berapa kali angka dimasukkan

while True:
    user_input = input("Masukkan angka (atau 'done' untuk selesai): ")

    if user_input.lower() == "done":
        break  # Keluar dari loop jika selesai

    try:
        angka = float(user_input)  # Coba ubah ke angka
        total += angka
        count += 1
    except ValueError:
        print("Input tidak valid")
        continue # Lanjut ke input berikutnya

# Setelah loop selesai
if count > 0:
    rata_rata = total / count
    print("Total:", total)
    print("Jumlah angka:", count)
    print("Rata-rata:", rata_rata)
else:
    print("Tidak ada angka yang dimasukkan.")