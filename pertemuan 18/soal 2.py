# Membuat class RekeningBank
class RekeningBank:
    # Constructor dengan nomor rekening dan nama pemilik
    def __init__(self, nomor_rekening, nama_pemilik):
        self.nomor_rekening = nomor_rekening
        self.nama_pemilik = nama_pemilik
        self.saldo = 0  # saldo awal selalu 0

    # Method untuk melihat saldo
    def lihat_saldo(self):
        print(f"Saldo saat ini: Rp{self.saldo}")

    # Method untuk setor uang
    def setor(self, jumlah):
        self.saldo += jumlah
        print(f"Setoran sebesar Rp{jumlah} berhasil. Saldo sekarang Rp{self.saldo}")

    # Method untuk tarik uang
    def tarik(self, jumlah):
        if jumlah > self.saldo:
            print("Saldo tidak mencukupi")
        else:
            self.saldo -= jumlah
            print(f"Penarikan sebesar Rp{jumlah} berhasil. Saldo sekarang Rp{self.saldo}")


# Membuat object rekening
rekening_budi = RekeningBank("123456789", "Budi")

# Coba gunakan semua method
rekening_budi.lihat_saldo()
rekening_budi.setor(500000)
rekening_budi.setor(250000)
rekening_budi.lihat_saldo()
rekening_budi.tarik(400000)
rekening_budi.tarik(500000)  # ini harus gagal karena saldo tidak cukup
rekening_budi.lihat_saldo()
