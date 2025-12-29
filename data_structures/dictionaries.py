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