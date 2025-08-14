# materi 15
# bariq

# Latihan 1: Membuat dan Mengakses Dictionary

# Membuat dictionary biodata sesuai perintah
biodata = {
    "nama": "Abdurrahman Hammaam Bariq",  # string
    "umur": 20,                            # integer
    "hobi": ["membaca", "ngoding", "olahraga"],  # list string
    "sudah_menikah": False                 # boolean
}

# 1. Cetak seluruh dictionary
print("Seluruh biodata:", biodata)

# 2. Cetak hanya value dari key "nama"
print("Nama:", biodata["nama"])

# 3. Cetak hobi pertama dari list hobi
print("Hobi pertama:", biodata["hobi"][0])

# Latihan 2: Modifikasi Dictionary

biodata["kota"] = "Jakarta"
biodata["umur"] = biodata["umur"] + 1
print("Biodata setelah diperbarui:", biodata)

# Latihan 3: Penggunaan .get()

# 1. Coba akses key "pekerjaan" pakai bracket notation []
# print(biodata["pekerjaan"])  # <-- Ini akan error (KeyError), jadi kita komentari.

pekerjaan_tanpa_default = biodata.get("pekerjaan")
print("Pekerjaan (tanpa default):", pekerjaan_tanpa_default)  # Akan mencetak None
pekerjaan_dengan_default = biodata.get("pekerjaan", "Pelajar")
print("Pekerjaan (dengan default):", pekerjaan_dengan_default)

# Latihan 4: Histogram Kata

kalimat = input("Masukkan sebuah kalimat: ")
kalimat = kalimat.lower()
kata_list = kalimat.split()
histogram = {}
for kata in kata_list:
    histogram[kata] = histogram.get(kata, 0) + 1
print("Histogram kata:", histogram)
