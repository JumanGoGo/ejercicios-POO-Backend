"""Ejercicio 2 - Inventario (variables de instancia)."""


class Jugador:
    def __init__(self, nombre, vida):
        # Cada atributo definido con self. es una variable de instancia:
        # pertenece unicamente a este objeto, no se comparte entre jugadores.
        self.nombre = nombre
        self.vida = vida
        self.inventario = []  # Lista propia de cada instancia.

    def agregar_objeto(self, objeto):
        self.inventario.append(objeto)


if __name__ == "__main__":
    jugador1 = Jugador("Alejandro", 100)
    jugador2 = Jugador("Cesar", 100)

    jugador1.agregar_objeto("Espada")

    # Aunque ambos objetos vienen de la misma clase, sus inventarios
    # son listas distintas porque se crearon dentro de __init__ con self.
    print("Inventario de", jugador1.nombre, ":", jugador1.inventario)
    print("Inventario de", jugador2.nombre, ":", jugador2.inventario)
    print("¿Son la misma lista?", jugador1.inventario is jugador2.inventario)
