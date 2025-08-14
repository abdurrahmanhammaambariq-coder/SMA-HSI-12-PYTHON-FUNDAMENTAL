

# materi 3

# 1. Perbedaanya adalah:
#    -=  Untuk memberi nilai atau mengisi variabel, sebuah aksi atau perintah
#    contoh: umur = 20 (Perintah: "Jadikan umur bernilai 20!"
#    -== Untuk membandingkan kesamaan dua nilai, hasilnya True atau False
#    contoh: umur == 20 (Pertanyaan: "Apakah umur sama dengan 20?")
#
# 2. c. 2x
#
# 3. b. Program akan menampilkan 1010
#
# 4.
# Meminta pengguna untuk memasukkan alas segitiga
alas = float(input("Masukkan alas segitiga: "))

# Meminta pengguna untuk memasukkan tinggi segitiga
tinggi = float(input("Masukkan tinggi segitiga: "))

# Menghitung luas segitiga menggunakan rumus 0.5 * alas * tinggi
luas = 0.5 * alas * tinggi

# Menampilkan hasil perhitungan luas ke layar
print(f"Luas segitiga adalah: {luas}")

# Tugas materi 4

# Latihan 1: Program Perhitungan Upah dengan Lembur Buatlah sebuah program untuk menghitung total
# upah karyawan. Program harus meminta input jam kerja dan tarif per jam. Aturannya: jam kerja di atas 40
# jam dihitung sebagai waktu lembur dengan tarif 1.5 kali lipat dari tarif normal.
# Contoh Input: Jam = 45, Tarif = 10
# Perhitungan: (40 jam normal _ 10) + (5 jam lembur _ 10 * 1.5) = 400 + 75 = 475
# Contoh Output: Pay: 475.0

jam = float(input("Masukkan jumlah jam kerja: "))
tarif = float(input("Masukkan tarif per jam: "))

if jam > 40:
    lembur = jam - 40
    total = (40 * tarif) + (lembur * tarif * 1.5)
else:
    total = jam * tarif

print("Pay:", total)

# Latihan 2: Program Upah yang Aman dari Error Modifikasi program dari Latihan 1. Gunakan blok try dan
# except untuk menangani kasus di mana pengguna memasukkan teks (non-numerik) sebagai input jam
# atau tarif. Jika terjadi error, program harus menampilkan pesan Error, please enter numeric input
# dan berhenti dengan elegan tanpa crash.

try:
    jam = float(input("Masukkan jumlah jam kerja: "))
    tarif = float(input("Masukkan tarif per jam: "))
    
    if jam > 40:
        lembur = jam - 40
        total = (40 * tarif) + (lembur * tarif * 1.5)
    else:
        total = jam * tarif

    print("Pay:", total)

except:
    print("Error, please enter numeric input")


#    Latihan 3: Program Penilaian (Grading) yang Lengkap Buatlah sebuah program yang meminta input skor
# antara 0.0 dan 1.0.
# -. Gunakan try-except untuk menangani input non-numerik.
# /. Jika input numerik, periksa apakah skor berada dalam rentang 0.0 sampai 1.0. Jika tidak, tampilkan
# pesan error yang sesuai (misal: Bad score).
# 0. Jika skor valid, tampilkan grade berdasarkan tabel berikut:
# >= 0.9 -> A
# >= 0.8 -> B
# >= 0.7 -> C
# >= 0.6 -> D
# < 0.6 -> F

try:
    skor = float(input("Masukkan skor (antara 0.0 sampai 1.0): "))

    if skor < 0.0 or skor > 1.0:
        print("Bad score")
    elif skor >= 0.9:
        print("Grade: A")
    elif skor >= 0.8:
        print("Grade: B")
    elif skor >= 0.7:
        print("Grade: C")
    elif skor >= 0.6:
        print("Grade: D")
    else:
        print("Grade: F")

except:
    print("masukan angka kocak")

# Latihan 4: Logika Pintu Masuk Wahana Buatlah sebuah program yang mensimulasikan aturan masuk ke
# sebuah wahana. Aturannya: "Pengunjung boleh masuk jika tingginya minimal 150 cm DAN (usianya di atas
# 12 tahun ATAU didampingi orang tua)".
# -. Buat tiga variabel: tinggi_cm, usia, didampingi_ortu (berisi True atau False).
# /. Isi variabel-variabel tersebut dengan nilai apa pun untuk pengujian.
# 0. Terapkan logika di atas menggunakan if dan operator and/or untuk mencetak "Boleh Masuk" atau
# "Tidak Boleh Masuk".
# 1. Ubah-ubah nilai variabel untuk menguji semua kemungkinan skenario.


tinggi_cm = 145
usia = 13
didampingi_ortu = False

if tinggi_cm >= 150 and (usia > 12 or didampingi_ortu):
    print("Boleh Masuk")
else:
    print("Tidak Boleh Masuk")

# Nama: Abdurrahman Hammaam Bariq

# soal 1
def salam_pembuka():
    print("==============================")
    print("Selamat Datam=ng di Program Saya!")
    print("==============================")

salam_pembuka()

# soal 2
def info_cuaca(kota, cuaca):
    print(f"Cuaca di kota {kota} hari ini {cuaca}")

info_cuaca("Jakarta", "berawan")
info_cuaca("Bekasi", "bersalju")
info_cuaca("Tambun", "badai es")

# soal 3
def kubik(angka):
    return angka ** 3

hasil_kubik = kubik(4)
print(hasil_kubik)

# soal 4
def hitung_diskon(harga_awal, persen_diskon):
    jumlah_diskon = harga_awal * (persen_diskon / 100)
    harga_akhir = harga_awal - jumlah_diskon
    return harga_akhir

try:
    harga = float(input("Masukkan harga barang: "))
    diskon = float(input("Masukkan presentase diskon (%): "))
    
    total_bayar = hitung_diskon(harga, diskon)
    print(f"Harga akhir yang harus dibayar: {total_bayar:.2f}")

except: 
    print("Input tidak valid! Harap masukkan angka.")

# soal 5
def fahrenheit_ke_celcius(temp_f):
    return (temp_f - 32) * 5 / 9

hasil = fahrenheit_ke_celcius(98.6)
print(f"Hasil konversi: {hasil:.2f}°C")


# Nama bariq materi 6

#1 soal pertama
def buat_email(nama_pengguna, domain="coding.com"):
    return f"{nama_pengguna.lower()}@{domain.lower()}"

# Pengujian
print(buat_email("Budi"))                 # Output: budi@coding.com
print(buat_email("Ani", "belajar.id"))    # Output: ani@belajar.id


#2 soal kedua
def kirim_paket(barang, tujuan, berat_kg, asuransi=False, express=False):
    print(f"Mengirim {barang} ke {tujuan}, berat: {berat_kg}kg, "
          f"asuransi: {asuransi}, express: {express}")

# Panggilan dengan keyword arguments
kirim_paket(barang="Buku", tujuan="Bandung", berat_kg=2, express=True)

#3 soal ketiga
def analisis_daftar(data):
    total = sum(data)
    jumlah = len(data)
    rata_rata = total / jumlah if jumlah > 0 else 0
    return total, jumlah, rata_rata

# Panggilan dan unpack hasil
angka = [10, 20, 30, 40, 50]
total, jumlah, rata = analisis_daftar(angka)
print(f"Total: {total}, Jumlah: {jumlah}, Rata-rata: {rata}")

#4 soal keempat
def analisis_daftar(data):
    """
    Menganalisis daftar angka dan menghitung total, jumlah elemen, dan rata-rata.

    Args:
        data (list): Daftar angka bertipe int atau float.

    Returns:
        tuple: (total, jumlah elemen, rata-rata)
    """
    total = sum(data)
    jumlah = len(data)
    rata_rata = total / jumlah if jumlah > 0 else 0
    return total, jumlah, rata_rata
help(analisis_daftar)

#5 soal kelima
def get_luas_lingkaran(radius): 
    return 3.14159 * (radius ** 2)
luas_lingkaran_lambda = lambda radius: 3.14159 * (radius ** 2)

# versi lambda
print(luas_lingkaran_lambda(7))  # Output: 153.93791


#tugas pekanan 1
# Selamat Datang
print("=" * 43)
print(" SELAMAT DATANG DI PROGRAM KASIR CERDAS! ")
print("=" * 43)

# --- Masukkan Detail Barang 1 ---
print("--- Masukkan Detail Barang 1 ---")
nama_barang_1 = input("Nama Barang: ")
harga_1 = float(input("Harga Satuan: Rp "))
jumlah_1 = int(input("Jumlah: "))

# --- Masukkan Detail Barang 2 ---
print("--- Masukkan Detail Barang 2 ---")
nama_barang_2 = input("Nama Barang: ")
harga_2 = float(input("Harga Satuan: Rp "))
jumlah_2 = int(input("Jumlah: "))

print("\nMenghitung total...\n")

# Hitung total per barang
total_1 = harga_1 * jumlah_1
total_2 = harga_2 * jumlah_2

# Hitung subtotal
subtotal = total_1 + total_2

# Hitung diskon
jumlah_diskon = 0.0
persen_diskon = 0

if subtotal > 200000:
    persen_diskon = 10
    jumlah_diskon = subtotal * 0.10
elif subtotal > 100000:
    persen_diskon = 5
    jumlah_diskon = subtotal * 0.05

# Hitung total akhir
total_akhir = subtotal - jumlah_diskon

# Cetak Struk
print("=" * 43)
print("         STRUK PEMBELIAN ANDA         ")
print("=" * 43)
print("Detail Belanja:")

print(f"1. {nama_barang_1:<15} ({jumlah_1} x Rp {harga_1}) = Rp {total_1}")
print(f"2. {nama_barang_2:<15} ({jumlah_2} x Rp {harga_2}) = Rp {total_2}")
print("-" * 43)
print(f"Subtotal            : Rp {subtotal}")
print(f"Diskon ({persen_diskon}%)        : - Rp {jumlah_diskon}")
print("-" * 43)
print(f"Total yang harus dibayar: Rp {total_akhir}")
print("=" * 43)
print("     TERIMA KASIH TELAH BERBELANJA!     ")
print("=" * 43)

# Tambahan (versi bonus)
# Hitung PPN (11%)
ppn = total_akhir * 0.11
total_dengan_ppn = total_akhir + ppn

# Input pembayaran
uang_dibayar = float(input("Masukkan jumlah uang yang dibayarkan: Rp "))
kembalian = uang_dibayar - total_dengan_ppn

# Tampilkan struk bonus
print("=" * 43)
print("           RINCIAN PEMBAYARAN          ")
print("=" * 43)
print(f"Total setelah diskon : Rp {total_akhir}")
print(f"PPN 11%               : Rp {ppn:.2f}")
print("-" * 43)
print(f"Total Bayar (+PPN)    : Rp {total_dengan_ppn:.2f}")
print(f"Uang Dibayarkan       : Rp {uang_dibayar}")
print(f"Kembalian             : Rp {kembalian:.2f}")
print("=" * 43)