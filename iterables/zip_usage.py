# zip() ile ayni uzunluktaki en az iki iterable veri yapisi birleştirilebilir.
    # Bunlari yan yana koyarak "eş" yapar. En kisa olan biter bitmez zip() de biter.

isimler = ["Ali", "Ayşe", "Mehmet"]
yaslar = [20, 21, 22]
şehirler = ["İstanbul", "Ankara", "İzmir"]

Kisiler_listesi = list(zip(isimler,yaslar,şehirler))
print(Kisiler_listesi)

    # Eşleri ayirmak için :
isimler,yaslar,şehirler = zip(*Kisiler_listesi)
print(isimler)
print(yaslar)
print(şehirler)

    # Eğer iterableler farkli uzunluktalarsa :
        # Kisa olanda zip biter,diğerleri yazilmaz.
            # Eğer yine de yazilmasi istenirse :
from itertools import zip_longest as zls

isimler = ["Ali", "Ayşe", "Mehmet","Furkan"]
yaslar = [20, 21, 22,19]
şehirler = ["İstanbul", "Ankara", "İzmir","Sakarya","İzmit"]

print(list(zls(isimler,yaslar,şehirler,fillvalue=None)))