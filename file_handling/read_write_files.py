'''
# Dosya okuma yollari :
    # for döngüsü ile :
file4 = open("C:\Kodlama\Python\Python_Temeller\Dosya_islemleri\ilkDosya.txt","r",encoding="utf-8")

for karakter in file4:
    print(karakter,end="") # Satiri aliriz ve Aralarinda boşluk vardir.

    # read() ile :

content = file4.read()
print(content)
file4.close()
    # İçine karakter sayisi kadar parametre alir. Boşluk da 1 karakterdir.
file5 = open("C:\Kodlama\Python\Python_Temeller\Dosya_islemleri\ilkDosya.txt","r",encoding="utf-8")
print(file5.read(3))  
print(file5.read(7))  

file5.close()
'''
# readline() -> her seferinde 1 satir okur.
# readlines() -> tüm satırları getirir.
file6 = open("C:\Kodlama\Python\Python_Temeller\Dosya_islemleri\ilkDosya.txt","r",encoding="utf-8")

degerler_listesi = file6.readlines()
print(degerler_listesi[0])
print(degerler_listesi[1])
print(degerler_listesi[2])

file6.close()

#---------With komutu kullanma : ( ÇOK ÖNEMLİ !!)--------------
with open("NewFile.txt","r") as file7:
    content = file7.read()
    print(content)
    # tell() -> o andaki imlecin konumunu verir.
    print(file7.tell())
    content2 = file7.read() # Bir şey gelmez çünkü imleç en sonda zaten.
    #seek() metodu : imlecin yerini değiştirmeye yarar.
        #seek(başlangıç değeri,2) -> Dosyanın sonuna git.
        #seek(10,0) -> Dosyanın başından 10.bayta kadar git.
        #seek(0,0) -> Dosyanın başına git.
    file7.seek(0)
    print(file7.tell()) # 0.konumda.