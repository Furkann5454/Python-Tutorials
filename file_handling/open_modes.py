#Python'da dosya işlemleri
# Dosya açmak -> open()
# Kullanim : open(dosya_adi,dosya_erisim_modu)
    # 'w' : write - Yazma modu  Dosyayi yoksa konumda oluşturur. 
        # Olan bilgileri siler ve baştan yazar.
    # 'r' : read - Okuma modu   Dosya yoksa hata verir. ( Varsayilan mod )
    # 'a' : append - Ekleme modu Dosya yoksa oluşturur.Varsa sona ekler.
    # 'x' : create - Dosya oluşturma Dosya zaten varsa hata verir.
# Dosya kapatmak -> close()


file = open("Yeni_dosya.txt","w")
file.close()

file1 = open("C:\Kodlama\FURKAN.txt",'w',encoding='utf-8')
print(file1)
file1.write("Furkan Çavuşlu")
file1.close()

#file2 = open("C:\Kodlama\Python\Python_Temeller\Dosya_islemleri\ilkDosya.txt","a",encoding="utf-8")
#file2.write("Sakarya\n")
#file2.close()

try:
    file3 = open("OlmayanDosya.txt",'r')
except FileNotFoundError:
    print("Dosya yok.")
finally:
    print("Dosya kapandi.")