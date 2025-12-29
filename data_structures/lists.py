#listeler :

# Veri yapilari = Data Structures
    #List,Tuple,set ve dict

#LİSTELER
    # Liste içindeki elemanlar sirali ve indexlenebilirlerdir.
    # Değiştirilebilirlerdir(Mutable) = Eleman ekleyip çikarilabilir.
    # Farkli veri tiplerini ve tekrar eden elemanlari barindirabilir.
    # Iterable'dir(döngülerde kullanilabilir)
    # Birden fazla öğeyi tek bir yapi içinde saklar.

#Listenin uzunluğu "len()" ile öğrenilir.
AlisverisListesi = ["Elma","Armut"]
print(len(AlisverisListesi))

# Yalnizca iterable olan yapilar "list()" ile listeye çevirilebilir.
    # Liste,Tuple,set ve dictionary'nin yalnizca anahtar değerleri listelenir.
Tuple1 = ("a",23,"c",2j)
print(list(Tuple1))

# Liste öğelerine 0'dan başlayarak index numaralarina ulaşiriz.
AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]
print(AlisverisListesi[3])
    # Negatif indexleme en sondaki eleman = "-1" olacak şekilde yapilir.
print(AlisverisListesi[-2]) # Sondan 2.elemani alir.

#Liste elemanlari dilimlenebilir(slicing):
    # Dilimleme işlemi : [start:stop:step] yani başlangiç-durmaNoktasi-Adim şeklinde.
AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]
print(AlisverisListesi[1:3:1])
    #Eğer başlangici boş birakirsak : En baştan alir.
print(AlisverisListesi[:2:1])
    #Eğer durmaNoktasini boş birakirsak : Hepsini alir.
print(AlisverisListesi[1::1])
    #Eğer adimi boş birakirsak : Birer birer alir.
print(AlisverisListesi[0:2:]) # Son eleman dahil değildir.

AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]

if "Elma" in AlisverisListesi:
    print("Elma Alişveriş listesinde var")
else:
    print("yok")

# Elamanin yerine başka bir eleman atama :
AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]
AlisverisListesi[2] = "Zeytin" # "Peynir" --> "Zeytin" oldu.
print(AlisverisListesi)

# .insert() ile eleman ekleme işlemi :
    # Elemani listenin istenilen indexine ekler.
    # liste.insert(index,değer)
    # Eklendiği yerin elemanini silmez ,  bir sağa kaydirir.
AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]
AlisverisListesi.insert(0,"Muz")
print(AlisverisListesi)

# .append() ile ekleme işlemi :
    # Elemani listenin sonuna ekler.
    # Index yoktur , sadece tek bir eleman ekler.
AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]
AlisverisListesi.append("Muz")
print(AlisverisListesi)
a = [2,6]
b = [3,9]
a.append(b)
print(a)

a = [2,6]
a.insert(1,b)
print(a)

# .extend() ile bir liste diğerine eklenebilir.
    # Liste sonuna ayri olarak değildir.Birleşirler.
a = [2,6]
a.extend(b)
print(a)
    #Listenin ortasina da ekleyebiliriz.
liste1 = [1, 2, 3]
liste2 = [4, 5]

liste1[1:1] = liste2
print(liste1)  # [1, 4, 5, 2, 3]

# "*" operatörü bir listeyi açar ve elemanlar açiğa çikar.
liste1 = [1, 2, 3]
liste2 = [4, 5]
liste = [*liste1, *liste2]
print(liste)

# .remove() ile belirlenen elemani listeden siler.
    # .remove(değer) (index değil!!)
    # İlk bulduğu eşleşen nesneyi siler.
    # Eğer listede eleman yoksa ValueError verir.
liste1 = [1, 2, 3]
liste1.remove(1)
print(liste1)

# .pop() ile eleman silme :
    # Indexli elemani listeden siler. Eğer index girilmezse son elemani siler.
liste1 = [1, 2, 3]
# Silinen elemani bulma :
SilinenEleman = liste1.pop()
print(SilinenEleman)
print(liste1)

# Silme işlemi "del" ile de yapilabilir. Indexli bir eleman ya da listenin kendisi silinebilir.

# Listeyi .clear() ile temizleyip boşaltiriz.
AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]
AlisverisListesi.clear()
print(AlisverisListesi)
print(len(AlisverisListesi))

# Liste Iterable olduğundan for döngüsü ile içinde gezebiliriz.
AlisverisListesi = ["Elma","Armut","Peynir","Avokado"]

for okuyucu in AlisverisListesi:
    print(okuyucu,end=" ")

# end = "" parametresi , Ekrana yazdirilacaği zaman alt satira geçmeden ne yapilacağina karar vermemizi sağlar.
print(" ")
liste1 = [1, 2, 3]
print(f"*{liste1[0]}",end="")

for x in liste1[1:]:
    print(f"*{x}",end="")