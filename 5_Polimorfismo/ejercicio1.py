"""Ejercicio 1 - Animales (polimorfismo)."""


class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hacer_sonido(self):
        print(f"{self.nombre} hace un sonido generico.")


class Perro(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre} dice: ¡Guau!")


class Gato(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre} dice: ¡Miau!")


class Vaca(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre} dice: ¡Muuu!")


if __name__ == "__main__":
    animales = [Perro("Firulais"), Gato("Michi"), Vaca("Lola")]

    # Polimorfismo: llamamos al mismo metodo hacer_sonido() sin importar
    # el tipo concreto de cada objeto; cada uno responde a su manera.
    for animal in animales:
        animal.hacer_sonido()
