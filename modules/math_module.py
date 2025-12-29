#MODÜL İŞLEMLERI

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