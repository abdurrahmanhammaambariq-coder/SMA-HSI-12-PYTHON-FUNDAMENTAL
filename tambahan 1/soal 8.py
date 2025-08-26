nama = input("Masukkan sebuah kalimat: ")

for huruf in nama:
    if huruf.lower() in "aiueo":
        continue  
    print(huruf, end="")