class animal:
    def hacer_sonido(self):
        raise NotImplementedError("este metodo debe ser sobrescrito por las subclases")

class perro(animal):
    def hacer_sonido(self):
        return "guau"

class gato(animal):
    def hacer_sonido(self):
        return "miau"

def main_animal():
    animales = [perro(), gato(), perro()]
    for a in animales:
        print(f"{a.__class__.__name__} dice: {a.hacer_sonido()}")

if __name__ == "__main__":
    main_animal()
