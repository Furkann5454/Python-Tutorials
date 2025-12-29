# enumerate() fonksiyonu 
    # Normalde for döngüsü sadece elemani verirken enumerate bize bu elemanin hangi sirada olduğunu da söyler.
    # enumerate(index,value)
rakamlar_matrisi = [
    [0,1,2,3,4],
    [5,6,7,8,9]
]
for index,rakam in enumerate(rakamlar_matrisi):
    print(index +1,rakam)