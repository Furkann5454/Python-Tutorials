#UYGULAMA :
def ortalamaHesapla(satir):
    satir = satir.strip()
    liste = satir.split(' : ', 1)

    ogrenciAdBilgisi = liste[0]
    notlar_str = liste[1]

    notlar_temiz = notlar_str.replace("not1 :", "").replace("not2 :", "")
    notlar = [int(n.strip()) for n in notlar_temiz.split(',')]

    not1 = notlar[0]
    not2 = notlar[1]
    ortalama = (not1 + not2) / 2
    return ogrenciAdBilgisi, ortalama




def notGir():
    ad = input("Ogreni Adi :")
    soyad = input("Ogrenci Soyad :")
    not1 = input("not1 : ")
    not2 = input("not2 : ")
    with open("SinavNotlari.txt","a",encoding="utf-8") as KayitDosyasi:
        KayitDosyasi.write(ad + " " + soyad + " : " + "not1 :" + not1 + "not2 :"+ not2 +"\n" )


def ortalamalariOku():
    with open("SinavNotlari.txt","r",encoding="utf-8") as OrtalamaDosyasi:
        for satir in OrtalamaDosyasi:
            print(ortalamaHesapla(satir))



def notlariKaydet():
    pass

def notDegistir():
    ogrenci = input("Notunu değiştirmek istediğiniz öğrencinin adi ve soyadi: ").strip()
    yeni_not1 = input("Yeni not1: ").strip()
    yeni_not2 = input("Yeni not2: ").strip()

    with open("SinavNotlari.txt", "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()

    with open("SinavNotlari.txt", "w", encoding="utf-8") as dosya:
        bulundu = False
        for satir in satirlar:
            if ogrenci in satir:
                satir = f"{ogrenci} : not1 :{yeni_not1} , not2 :{yeni_not2}"
                bulundu = True
            dosya.write(satir)
    if bulundu:
        print(f"{ogrenci} için notlar güncellendi.")
    else:
        print(f"{ogrenci} bulunamadi.")
    

# MENÜ :

while True:
    islem = input("1-Notlari Oku \n2-)Not gir \n3-)Notlari kayit et\n4-)Not degistir\n5-)Cikis\n ").strip()

    match islem:
        case "1":
            print("Notlar okunuyor...")
            ortalamalariOku()

        case "2":
            print("Not giriliyor...")
            notGir()

        case "3":
            print("Notlar kaydediliyor...")
            notlariKaydet()
        
        case "4":
            print("Notlar değiştiriliyor...")
            notDegistir()
        
        case "5":
            print("Cikis yapiliyor...")
            break

        case _:
            print("Gecersiz secim!")
            break