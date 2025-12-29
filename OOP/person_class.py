# OOP(OBJECT ORIENTED PROGRAMMING)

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