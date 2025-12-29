# tuple :
#Tuple
    # Elemanlari siralidir ve Immutabledir(değiştirilemez,eklenip çikarilamaz)
    # Tekrar eden elemanlar vardir.
    # Farkli veri tiplerini tutabilir ve iterabledir.

Demet1 = ("Ahmet","Asya",12,56)

# tuple() ile Liste,Tuple,Set ve dictionary'nin yalnizca keys kismi tupleye dönüştürülebilir.
    #stringler de tupleye dönüştürülebilir.
Ad = "Furkan"
print(tuple(Ad))

# Tuple'ler indexlenebilirler. Sondan ulaşilabilir ve slicing yapilabilir.

#Tuple'a eleman ekleme yolu : 
    # Tupleler Immutable olduğu için doğrudan eleman eklenemez ancak önce listeye
    # çevirilip daha sonra eleman eklenebilir.
Demet1 = ("Ahmet","Asya",12,56)
liste1 = list(Demet1)
liste1.append("Furkan")
print(liste1)

Demet1 = tuple(liste1)
print(Demet1)

# İki tupleyi toplamak (Daha güvenli yol) :
Demet1 = ("Ahmet","Asya",12,56)
Demet2 = ("prevent","Preservation")
print(Demet1 + Demet2)

# Tuple eleman paketleme ve açma :
    # Packing = elemanlari veri yapisinin içine koymak.
    # Unpacking = Veri yapisi içindeki elemanlari değişkenlere sirayla dağitmak.
    # Eğer değişken sayisi ve eleman sayisi eşit olmazsa ValueError verir.

Renkler = ("mavi","Siyah","Beyaz")

(araba,Beşiktaş,kartal) = Renkler
print(araba)
print(Beşiktaş)
print(kartal)

    # Ekstra özellik : "*"
        # Veri yapisindaki eleman sayisi < atanacak değişken sayisi ise 
        # Kalan elemanlar en son değişkene "*" eklenerek o değişkene atanir.

Arabalar = ("BMW","Mercedes-Benz","Hyundai","Honda","Toyota")

(Fast,Comfort,*others) = Arabalar
print(Fast)
print(Comfort)
print(others) # Kalanlari liste olarak verir.

(Fast,*others,Comfort,) = Arabalar
print(Fast)
print(Comfort)
print(others)


(*others,Fast,Comfort,) = Arabalar
print(Fast)
print(Comfort)
print(others)

# Tupleyi bir sayi ile çarparsak eleman sayisi da çarptiğimiz sayi kadar artar.
Arabalar = ("BMW","Mercedes-Benz","Hyundai","Honda","Toyota")
Arabalar2x = Arabalar * 2
print(Arabalar2x)

# .index() ile bir elemanin kaçinci indexte olduğunu buluruz.
    #.index(değer)
Arabalar = ("BMW","Mercedes-Benz","Hyundai","Honda","Toyota")
print(Arabalar.index("BMW"))
print(Arabalar.index("Toyota"))

# .count() ile bir liste veya tuplede elemanin kaç kez tekrar ettiği sayilir.
    # .count(değer)
Arabalar = ("BMW","Mercedes-Benz","Hyundai","Honda","Toyota","BMW","BMW")
a = Arabalar.count("BMW")
print(a)
    # Eğer eleman yoksa "0" döner.