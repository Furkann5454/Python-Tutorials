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