class vehiculo:
    def mover(self):
        raise NotImplementedError("este metodo debe ser sobrescrito por las subclases")

class coche(vehiculo):
    def mover(self):
        return "el coche esta en movimiento con motor"

class bicicleta(vehiculo):
    def mover(self):
        return "la bicicleta avanza pedaleando"

def main_vehiculo():
    vehiculos = [coche(), bicicleta(), coche()]
    for v in vehiculos:
        print(f"{v.__class__.__name__}: {v.mover()}")

if __name__ == "__main__":
    main_vehiculo()
