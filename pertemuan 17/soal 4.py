# Membuat dictionary papan_catur
papan_catur = {}

# Isi beberapa posisi dengan tuple sebagai key
papan_catur[(1, 'a')] = "Benteng Putih"
papan_catur[(1, 'b')] = "Kuda Putih"
papan_catur[(8, 'h')] = "Benteng Hitam"
papan_catur[(8, 'g')] = "Kuda Hitam"

# Akses posisi tertentu
print("Posisi (1, 'a') berisi:", papan_catur[(1, 'a')])
print("Posisi (8, 'h') berisi:", papan_catur[(8, 'h')])
