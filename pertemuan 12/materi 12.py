import datetime

# Nama file log
FILE_LOG = "log_kegiatan.txt"

# Minta input dari pengguna
kegiatan = input("Masukan nama kegiatan baru: ").strip()

if kegiatan:  # kalau tidak kosong
    # Buat timestamp
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Tulis ke file (mode append, biar tidak menimpa isi lama)
    with open(FILE_LOG, 'a', encoding='utf-8') as f:
        f.write(f"{waktu} - {kegiatan}\n")
    # Pesan ke user
    print("Berhasil menambah ke log")
else:
    print("Tidak ada kegiatan baru yang ditambahkan.")


# Latihan 2: Salin File
SRC = "sumber.txt"
DST = "salinan.txt"

try:
    # Baca isi file sumber
    with open(SRC, 'r', encoding='utf-8') as fsrc:
        isi = fsrc.read()

    # Tulis ke file tujuan
    with open(DST, 'w', encoding='utf-8') as fdst:
        fdst.write(isi)

    print("File berhasil disalin.")

except FileNotFoundError:
    print(f"File sumber '{SRC}' tidak ditemukan.")
except Exception as e:
    print("Terjadi kesalahan:", e)

import os

# Latihan 3: Hapus File dengan Aman
nama_file = input("Masukkan nama file yang ingin dihapus: ").strip()

if not nama_file:
    print("Nama file kosong. Batal.")
else:
    if os.path.exists(nama_file):
        konfirmasi = input(f"Anda yakin ingin menghapus '{nama_file}'? (y/n): ").strip().lower()
        if konfirmasi == 'y':
            try:
                os.remove(nama_file)
                print("File berhasil dihapus.")
            except PermissionError:
                print("Gagal: tidak memiliki izin menghapus file.")
            except Exception as e:
                print("Terjadi kesalahan saat menghapus:", e)
        else:
            print("Penghapusan dibatalkan.")
    else:
        print(f"File '{nama_file}' tidak ditemukan.")
