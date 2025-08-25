import re

kalimat = "Anda, Anda, Anda adalah diri anda."

pola_awal = r'a$'
semua_kata = re.findall(r'\w+a\b', kalimat)
print('semuanya bakal balik ke', {semua_kata})
