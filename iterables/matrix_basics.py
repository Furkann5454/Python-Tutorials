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