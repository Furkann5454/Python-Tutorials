# 2 parametre alan fonksiyona 1 argüman gönderilirse TypeError olur.
from function_basics import f1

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
