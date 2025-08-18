# bariq
# materi yang 16
# soal 1
# Latihan 1: Iterasi dan Kalkulasi

harga_buah = {"apel": 5000, "jeruk": 8500, "mangga": 7800, "pisang": 3000}

total = 0
for buah, harga in harga_buah.items():  # .items() akan mengembalikan (key, value)
    print(f"Harga 1 kg {buah} adalah Rp {harga}")
    total += harga

print("Total harga semua buah = Rp", total)

# Latihan 2: Manajemen Kontak

# 1. Dictionary kosong
kontak = {}

# 2. Tambah 3 kontak
kontak["Ibu"] = "081234567890"
kontak["Ayah"] = "081298765432"
kontak["Teman"] = "089876543210"

# 3. Ubah nomor Ibu
kontak["Ibu"] = "081200000000"

# 4. Hapus Teman dengan .pop()
kontak.pop("Teman")

# 5. Cetak hasil akhir
print("Kontak akhir:", kontak)

# Latihan 3: Nested Dictionary

produk = {
    "PROD001": {
        "nama": "Laptop",
        "harga": 7500000,
        "stok": 10
    },
    "PROD002": {
        "nama": "Smartphone",
        "harga": 3500000,
        "stok": 25
    }
}

# Cetak nama dan harga dari produk PROD002
print("Nama produk:", produk["PROD002"]["nama"])
print("Harga produk:", produk["PROD002"]["harga"])

# Latihan 4: Frekuensi Hari

# Membuka file
fname = "mbox-short.txt"
fhand = open(fname)

hari_count = {}

for line in fhand:
    if line.startswith("From "):   # hanya baris dengan "From "
        kata = line.split()
        hari = kata[2]             # kata ke-3 adalah hari
        hari_count[hari] = hari_count.get(hari, 0) + 1

print("Frekuensi hari:", hari_count)

