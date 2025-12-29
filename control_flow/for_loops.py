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