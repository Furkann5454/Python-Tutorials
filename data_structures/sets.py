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