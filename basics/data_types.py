# data_types.py

# python değişkenlerin veri tipinin belirtilmesini istemez.
adim = "Furkan"
adim1 = str("Furkan")
x = 20
x = int(20)
y = 3.4
y = float(3.4)

print(x)
print(y)
print(adim)
print(adim1)

# Değişkenin veri tipi "type()" fonksiyonu ile öğrenilir.
print(type(adim))
print(type(x))
print(type(y))

# Ayni türdeki değişkenler print() içinde toplanabilirler.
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