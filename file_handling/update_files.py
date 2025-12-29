# Dosya Güncelleme :
with open("ThisFileWillBeUpdated.txt","r+") as file8: #r+ hem okuma hem de yazma işleminde kullanılır.
    file8.seek(30)
    print(file8.write("Deneme"))

with open("ThisFileWillBeUpdated.txt","r+") as file8: #r+ hem okuma hem de yazma işleminde kullanılır.
    print(file8.read())

    #Dosyanın sonuna eklemek :
with open("Yenidosya1.txt","a",encoding = "utf-8") as file9:
    file9.write("En büyük Beşiktaş\n") # Yazılan her içerik sayfanın en sonuna gidecek.

with open("Yenidosya1.txt","r") as file9:
    file9.read()

    #Dosyanın başına eklemek :
with open("YeniDosya1.txt","r+",encoding="utf-8") as file10:
    content = file10.read()
    file10.seek(0)
    file10.write("1903\n" + content)  

    #Dosya ortasına ekleme :
with open("Yenidosya1.txt","r+",encoding="utf-8") as file11:
    list = file11.readlines()
    list.insert(5,"BJK")
    print(list)

    # writelines() -> bir liste ya da tuple içindeki verileri dosyaya yazar.
satirlar = ["a\n", "b\n", "c\n"]

with open("deneme.txt", "w", encoding="utf-8") as f:
    f.writelines(satirlar)