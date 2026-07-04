"""Ejercicio 2 - Personaje (sobrecarga simulada con argumentos opcionales)."""


class Personaje:
    def __init__(self, nombre):
        self.nombre = nombre

    def atacar(self, arma=None, daño=None):
        # El comportamiento cambia segun cuantos argumentos se reciban,
        # imitando distintas "firmas" de un mismo metodo.
        if arma is None:
            print(f"{self.nombre} ataca con sus puños.")
        elif daño is None:
            print(f"{self.nombre} ataca con {arma}.")
        else:
            print(f"{self.nombre} ataca con {arma} causando {daño} de daño.")


if __name__ == "__main__":
    heroe = Personaje("Ash")

    heroe.atacar()
    heroe.atacar("espada")
    heroe.atacar("espada", 10)
