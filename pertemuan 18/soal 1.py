# Membuat class Kucing
class pohon:
    # Constructor dengan atribut nama dan warna
    def __init__(self, nama, warna):
        self.nama = nama
        self.warna = warna

    # Method untuk bersuara
    def bersuara(self):
        print("ngantuk")

    # Method untuk memperkenalkan diri
    def perkenalkan_diri(self):
        print(f"Halo, saya black skin {self.nama} dan warna saya {self.warna}.")

# Membuat object dari class Kucing
pohon_lebat= pohon("temtem", "item")
pohon_batang= pohon("Milo", "Coklat")

# Memanggil method dari kedua object
pohon_lebat.perkenalkan_diri()
pohon_lebat.bersuara()

pohon_batang.perkenalkan_diri()
pohon_batang.bersuara()
