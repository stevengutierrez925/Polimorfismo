import math

class figura:
    def area(self):
        raise NotImplementedError("este metodo debe ser sobrescrito por las subclases")

class circulo(figura):
    def __init__(self, radio):
        self.radio = radio
    
    def area(self):
        return math.pi * (self.radio ** 2)

class rectangulo(figura):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
    
    def area(self):
        return self.ancho * self.alto

def main_figura():
    figuras = [circulo(5), rectangulo(4,6), circulo(3), rectangulo(10,2)]
    for f in figuras:
        print(f"area de {f.__class__.__name__}: {f.area():.2f}")

if __name__ == "__main__":
    main_figura()
