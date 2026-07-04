"""Ejercicio 3 - Contador de jugadores (variables de clase)."""


class Jugador:
    # Variable de clase: se comparte entre TODAS las instancias de Jugador,
    # a diferencia de los atributos de instancia (self.xxx) del ejercicio anterior.
    total_jugadores = 0

    def __init__(self, nombre):
        self.nombre = nombre
        # Se accede con el nombre de la clase para modificar el valor compartido.
        Jugador.total_jugadores += 1


if __name__ == "__main__":
    Jugador("Ana")
    Jugador("Luis")
    Jugador("Marco")
    Jugador("Sofia")
    Jugador("Pedro")

    print(f"Se han creado {Jugador.total_jugadores} jugadores.")
