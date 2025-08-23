import re

teks = "python adalah bahasa yang menyenangkan, python mudah dipelajari."

# re.search
match = re.search('python', teks)
if match:
    print("Hasil search:", match.group())

# re.findall
hasil = re.findall('python', teks)
print("Hasil findall:", hasil)
