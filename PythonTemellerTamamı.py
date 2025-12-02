# Pyhton Tutorials - Python temelleri :

'''------------------------------------- BÖLÜM 1 ---------------------------------'''

#Format komutu :
isim = "Furkan"

print(f"My name is {isim}")
print("Soyadim {soyad}".format(soyad="Cavuslu")) #Başka bir tarzda format kullanimi.

b=20
a=10
print(2+2)
print(a+2)
print(b/2)
print(a+b)

# Normal bölme = "/", Kalansiz bölme = "//", Mod alma = "%", Üs alma = "**"
# Denk mi? = "==", "!=" = denk değildir, 
# Ayni nesne mi = "is", Ayni nesne değil mi? = "is not"
    # Nesne = Her şey
# Nesnede belirtilen değere sahip bir dizi varsa = "in" , yoksa = "not in"
# "&" = and(ve), "||" = or(veya),

#python değişkenlerin veri tipinin belirtilmesini istemez.

adim = "Furkan"
adim1 = str("Furkan")
x = 20
x = int(20)
y=3.4
y=float(3.4)
print(x)
print(y)
print(adim)
print(adim1)

#Değişkenin veri tipi "type()" fonksiyonu ile öğrenilir.
print(type(adim))
print(type(x))
print(type(y))

#Değişken = variable , Veri tipi = Data type

#Değişkenlere atama yaparken ayni anda birden çok değişkene virgüller ile atama yapabiliriz.
    # Eğer paketleme yaparken birden çok değişken ya da değer giderseniz ValueError alirsiniz.
a,b,c,d = "Ahmet","Baran","Cemil","Deniz"
print("a:",a)
print("b:",b)
print("c:",c)
    # Ayni değer birden fazla değişkene atanabilir.
e = f = g = h = "Maymun"
print("*",e,f,g,h)

#Ayni türdeki değişkenler print() içinde toplanabilirler.
a = 20
b = 2j
c = 31
d = "Güzel"
print(a+c)
    # Farkli türdeki değişkenler toplanirsa TypeError verir.
try:
    print(a+d) # TypeError verecek.
except TypeError:
    print("Yalnizca Ayni türden değişkenler toplanabilirler.")
except:
    print("Bir şeyler ters gitti...")


'''  ------------------------------------------- BÖLÜM 2 ------------------------------------------------------------
    # -----------DÖNGÜLER VE KARAR YAPILARI :-------'''


# Tek satirda if-elif-else yazimi :
a = 20
b = 10
print("a > b") if a > b else print("=") if a == b else print("b > a")

    # and , or ve not gibi operatörler kullanilabilirler.
c = 15
if a > c and b < c:
    print("Se a")

# .reverse() ya da [::-1] ile bir listenin tersi yazdirilabilir.
list1 = ["a",1,4,3j,"bm"]
print(list1[::-1])
    # .reverse() orijinal listeyi değiştirir.
list1.reverse()
print(list1)

# .range() fonksiyonu :
    # .range(start,stop,step)
    # Belirli araliklarla tam sayilar üreten bir iterable fonksiyondur.

for x in range(10):
    print(x,end=" ")

    # 0'dan başlar ve son koşulu dahil etmez.
print("")
for x in range(10,20,2):
    print(x,end="-")

print("")

renkler = ["Mavi","Kirmizi","Beyaz"]
Arabalar = ["bmw","mercedes","Hyundai"]
for x in renkler:
    for y in Arabalar:
        print(x,y)

for i in range(3):
    for j in range(5):
        print(f"i = {i} : j =  {j}")

# Matris yapma :
    # Örneğin a matrisinin 1. elemani : a[0][0] ike(n a matrisinin 1. satiri a[0]'dir.
    # len(a) = matrisin satir sayisi , len(a[0]) = matrisin sütun sayisi.

a = [[1, 2, 3, 4], [5, 6], [7, 8, 9]]

for i in range(len(a)):
    for j in range(len(a[i])):
        print(f"{a[i][j]}",end="-")
    print("")

# ' '.join(iterable) ile tüm stringleri başta belirtilen ayiriciyla birleştirir.
    # ' ' --> Ayirici. String elemanlarin arasina ne koyulacağini söyler.
    # iterable --> List,tuple ya da başta bir iterable. Yeter ki içindeki elemanlar string olsun.
isimler = ["ayşe","Furkan","fatima"]
print(''.join(isimler))

rakamlar_matrisi = [
    [0,1,2,3,4],
    [5,6,7,8,9]
]

for rakam in rakamlar_matrisi:
    print(' '.join(str(sayi) for sayi in rakam))


# [[0]*n for i in range(n)] şablonu ile 0 lardan oluşan nxn matris formunu kolayca verebiliriz.
n = 5
Matris = [ [0]*n for i in range(n)]
    # matris 5x5 bir matris formunda oldu.İçi boş olduğundan istediğimiz gibi doldurabiliriz.

for i in range(n):
    for j in range(n):
        if i == j:
            Matris[i][j] = 0
        elif i > j:
            Matris[i][j] = 1
        else:
            Matris[i][j] = 2
    
for x in range(len(Matris)):
    for y in range(len(Matris[x])):
        value = Matris[x][y]
        print(f"Matris[{x}][{y}] : {value} ")
n = 3
m = 4

Matris2 = ([0]*n for i in range(m))

# enumerate() fonksiyonu 
    # Normalde for döngüsü sadece elemani verirken enumerate bize bu elemanin hangi sirada olduğunu da söyler.
    # enumerate(index,value)
rakamlar_matrisi = [
    [0,1,2,3,4],
    [5,6,7,8,9]
]
for index,rakam in enumerate(rakamlar_matrisi):
    print(index +1,rakam)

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


'''-----------------------------------------BÖLÜM 4 ---------------------------------------------
    ------ FONKSİYONLAR : -----'''


# Fonksiyonlar
    # Tekrar tekrar kullanilan yapilardir.
    # def name(parametre1,parametre2,...)
    # fonksiyon() ile fonksiyonu çağirabiliriz.
    # Parametre = Fonksiyon taniminda yazilan “değişken adi”
    # Argüman = Fonksiyon çağrilirken gönderilen “gerçek değer”

def f1(şehir,yas):
    ad = "Furkan"
    print(f"Adim {ad} ve yaşim {yas} şehrim de {şehir}")

#f1() # Çağirma

 # İçine argüman göndererek parametreyi değiştirdik.
f1(28,"New York") # Argümanlar içine sirayla yerleşir.

# 2 parametre alan fonksiyona 1 argüman gönderilirse TypeError olur.
try:
   f1("Sakarya")
except TypeError:
    print("Bir yanlişlik var.")
except:
    print("Something went wrong.")

# 2 parametre alan fonksiyona 3 argüman gönderme :
try:
   f1("Sakarya",19,"Futbol")
except TypeError:
    print("Bir yanlişlik var.") # TypeError aldik.
except:
    print("Something went wrong.")

''' ----------------------------BÖLÜM 5 -----------------------
    ------------ MODÜL İŞLEMLERİ -------'''

# EKLENECEK MODÜL :
import math


value = dir(math)
#print(value)

#value = help(math)
#print(value)

value = help(math.factorial)
print(value)

value = math.factorial(5)
print(value)

# from ile hepsini ya da bir kismini almak istersek kullaniriz

from math import factorial,ceil,sqrt
value = ceil(8.9)
print(value)


import random

#result = dir(random)
#result = help(random)
#print(result)

# Kendi modülümüzü ekleyelim :

#import modül1

# Modülün bilgileri : result = help(modül1)

#p1 = modül1.person

print("Modül eklendi")

number = 100

numbers = {1,2,3}

person = {
    "name" : "Furkan",
    "Age" : 19,
    "City" : "Sakarya"
}

def Karesini_Al(x):
    return (x)*(x)

''' --------------------------------------------- BÖLÜM 6 --------------------------------------------
    --------OOP(OBJECT ORIENTED PROGRAMMING) ----------------------'''

# Object Oriented Programming -OOP- Enterance

class Person:
    # attributes
    # methods
    # Class Attribute ( Herkes için Ortaktir. )
    Öğrenci = "öğrenci" 
    # CONSTRUCTOR :
    def __init__(self,Ad,Soyad,Yas):
        self.Ad = Ad
        self.Soyad = Soyad
        self.Yas = Yas
        print("Constructor Calisti")
    
    # Methods :
    def Kişiyi_Çağir(self):
        print(f"{self.Ad} {self.Soyad} adli {self.Öğrenci} perşembe günü {self.Yas} yaşina girmiş olacak. ")
    #def __del__(self):
        #print("Destructor calisti")
    

p1 = Person("Furkan","Cavuslu",20)      # Person sinifindan p1 adinda bir nesne oluşturduk.
print(p1) # Nesnenin adresini gösterir.
print(type(p1))
print(f"{p1.Ad} {p1.Soyad} adli {p1.Öğrenci} perşembe günü {p1.Yas} yaşina girmiş olacak. ")

# Güncelleme :
    # Nesne Güncelleme :
p1.Yas = 19
print(f"{p1.Öğrenci} artik {p1.Yas} yaşindadir.")
    #Class Attribute güncelleme :
Person.Öğrenci = "Lisans Öğrencisi"
print(f"{p1.Ad} {p1.Soyad} adli {p1.Öğrenci} perşembe günü {p1.Yas} yaşina girmiş olacak. ")

# Methods kullanimi :
p2 = Person("Ayşe","Memzun",34)
p2.Kişiyi_Çağir()

print("\n")
print("\n")
print("\n")
print("\n")

class Shapes:
    PI = 3.14
    def __init__(self,yaricap = 1,en = None,boy = None):    
        self.yaricap = yaricap
        self.en=en
        self.boy=boy
    def Calculate_Circle_Area(self):
        if self.yaricap < 0 or self.yaricap is None:
            return "Yariçap değeri tanimli değil!"
        else:
            return Shapes.PI*self.yaricap**2
    def Calculate_Rectangle_Area(self):
        if self.en == self.boy:
            print("Karenin alani hesaplaniyor...")
        if self.en is not None and self.boy is not None:
            return self.en * self.boy
        else:
            return "En veya boy tanimli değil!"
    def circumference_of_circle(self):
        return 2*Shapes.PI*self.yaricap
    def circumference_of_rectangle(self):
        if self.en is None or self.boy is None:
            return "En veya boy tanimli değil!"
        return 2 * (self.en + self.boy)

cember1 = Shapes(yaricap=5)
print(cember1.Calculate_Circle_Area())       # Çemberin alani
print(cember1.circumference_of_circle())     # Çemberin çevresi

print("\n\n\n")

dikdörtgen1 = Shapes(en = 4,boy = 3)
print(dikdörtgen1.Calculate_Rectangle_Area())       # Alan
print(dikdörtgen1.circumference_of_rectangle())     # Çevre

# QUIZ UYGULAMASI :

#Question

class Question:
    def __init__(self,text,choices,answer):
        self.text = text
        self.choices = choices
        self.answer = answer
    def checkAnswer(self,guess):
        if guess == self.answer:
            return ("Doğru cevap")
        else:
            return ("Yanliş cevap")

#quiz

class Quiz:
    def __init__(self,questions):
        self.questions = questions
        self.score = 0
        self.questionIndex = 0
    def getquestion(self):
        return  self.questions[self.questionIndex]
    def displayquestion(self):
        question = self.getquestion()
        print(f"\nSoru {self.questionIndex + 1}: {question.text}")
        letters = ["A", "B", "C", "D"]
        for i,choice in enumerate(question.choices):
            print(f"{letters[i]}. {choice}")
        answer = input("Cevabinizi girin (A, B, C, D): ").upper()
        if answer in letters:
            index = letters.index(answer)  # A→0, B→1, C→2, D→3
            guess = question.choices[index]

            if question.checkAnswer(guess) == "Doğru cevap":
                self.score += 1
                print("✅ Doğru!")
            else:
                print("❌ Yanliş!")
        else:
            print("Geçersiz seçim yaptiniz, lütfen A–D arasinda girin.")
        self.questionIndex += 1

''' ----------------------------------- BÖLÜM 7 -------------------------------------
    ----------------- VERİ YAPILARI(DATA STRUCTURES IN PYTHON) ----------------------------'''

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

# set :
import math as m
# Kümeler
    # Sirasiz , değiştirilemez ve indexsizdir.
    # Öğeler değiştirilemez ancak yenileri eklenip eskiler kaldirilabilir.
    # Döngü ile üzerinden geçilebilir yani iterabledir.
    # Ayni eleman sadece 1 kez bulunur(tekrarsizdir).
    # Kesişim(Intersection) , Birleşim(union) ve fark(difference)
    # Herhangi bir veri türünde olabilir.

# set() ile Liste ,tuple string ve dictionary(sadece keyler) kümeye dönüştürülebilir.

# True = 1 ve False = 0 olarak kabul edilir.

SayilarKümesi = {1,2,3,4,5,6,7,8,9,10}
for sayi in SayilarKümesi:
    print(sayi,end =" ")

# .add() ile Set'e eleman ekleme :
    # .add(değer)
        # If value already exist , it doesn't count.
print("")
SayilarKümesi.add(11)
print(SayilarKümesi)

# .update() ile sete bir list,tuple ,dict(keys) ya da string eklenebilir.
    #Tekrarlanan elemanlar otomatik olarak silinirler.
SayilarKümesi = {1,2,3,4,5,6,7,8,9,10}
ilk_bes_rakam = [0,1,2,3,4]
SayilarKümesi.update(ilk_bes_rakam)
print(SayilarKümesi) # Sadece "0" tekrarlanmadiği için kaldi.

# .remove() ile öğe kaldirma :
    # .remove(değer)
Harfler_Kumesi = {'a','b','c','d','e'}
Harfler_Kumesi.remove('d')
print(Harfler_Kumesi)

    # Eğer list'te eleman yoksa --> ValueError
    # Eğer set'te eleman yoksa  --> KeyError
        #Hatasi verir

# .discard(değer) kullanimi :
    # Eğer eleman yoksa hata döndürmez.
Harfler_Kumesi = {'a','b','c','d','e'}
Harfler_Kumesi.discard("z")
print(Harfler_Kumesi)

# .pop() ile set'te rastgele bir elemani sileriz.
Harfler_Kumesi = {'a','b','c','d','e'}
Silinen_Eleman = Harfler_Kumesi.pop()
print(Silinen_Eleman)
print(Harfler_Kumesi)
    # Setler indexlenemediği için pop() içi boştur.

#Python'da iki veya daha fazla kümeyi birleştirmenin çeşitli yollari vardir.
#union() ve update() yöntemleri her iki kümedeki tüm ögeleri birleştirir.
#intersection() yöntemi sadece kesişimleri tutar.
#difference() diğer kümede olmayan değerleri tutar.
#symmetric_difference() iki kümenin kesişimi hariç diğer tüm elemanlari tutar.

# Dictionary :

# Dictionary
    # Siralidir. Anahtar - Değer çiftleri halinede depolanir.
    # Değiştirilebilir(mutable) ve tekrara izin vermez.
    #  key'ler benzersiz ve immutable'dir. Value'ler her türden olabilirler.

Kişi = {
    "ad": "Furkan",
    "yas": 21,
    "okul": "SUBÜ",
    "Hobiler" :["Yüzme","Bisiklet sürme","Yürüyüş yapma"],
    "Keyfi" : True
}
print(Kişi)

# dict() ile liste ,tuple ve set sözlük olabilir.

# Dict elemanlarina erişme :
    # Anahtar istendiği zaman değerini yazdirir.
print(Kişi["ad"])

# Sözlüğün anahtarlarini yazdirma :
    # dict.keys() ile anahtar değerler yazdirilir.
k = Kişi.keys()
print(k)

        # Sözlük üzerinde değişim yapilirsa anahtar görünüm nesnesi de değişir.
Kişi["Keyfi"] = "Kötü"
Kişi["Sağlik"] = "Yerinde çok şükür"
print(Kişi["Keyfi"])
print(Kişi.keys())

    # dict.values() ile anahtar değerlere erişilir.

l = Kişi.values()
print(l)

    # dict.items() ile tüm itemleri alirsin.
m = Kişi.items()
print(m)

# Veri yapilari hakkinda extra bilgiler (Extra informations about data structures) :
'''
Ek Açiklamalar

List ve Tuple → Array tabanli

Index ile hizli erişim

List mutable → eleman ekle/sil

Tuple immutable → sabit veri
//////////////

Set ve Dictionary → Hash tabanli

Elemanlar sirasiz

Eleman (key) arama çok hizli → O(1)

Set → sadece unique elemanlar

Dict → key-value yapisi
////////////////

String → Immutable array

Karakterler sirali ve değiştirilemez

Performans ve güvenlik açisindan avantajli



Array tabanli → List, Tuple → sirali, indekslenebilir

Hash tabanli → Set, Dictionary → hizli arama, unique key

Immutable → Tuple, String

Mutable → List, Set, Dictionary
'''

'''------------------------- BÖLÜM 8 --------------------- 
    Python'da dosya işlemleri : '''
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

