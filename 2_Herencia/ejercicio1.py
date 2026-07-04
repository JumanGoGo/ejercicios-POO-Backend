"""Ejercicio 1 - RPG (herencia simple)."""


class Personaje:
    def __init__(self, nombre, vida, nivel):
        self.nombre = nombre
        self.vida = vida
        self.nivel = nivel

    def atacar(self):
        print(f"{self.nombre} ataca con su arma basica.")

    def mostrar_estado(self):
        print(f"{self.nombre} | Vida: {self.vida} | Nivel: {self.nivel}")


class Guerrero(Personaje):
    # Guerrero hereda nombre, vida y nivel de Personaje y agrega su propio metodo.
    def usar_escudo(self):
        print(f"{self.nombre} se protege con su escudo.")


class Mago(Personaje):
    def lanzar_hechizo(self):
        print(f"{self.nombre} lanza una bola de fuego.")


class Arquero(Personaje):
    def disparar_flecha(self):
        print(f"{self.nombre} dispara una flecha certera.")


if __name__ == "__main__":
    guerrero = Guerrero("Gerald", 120, 5)
    mago = Mago("Ciri", 80, 7)
    arquero = Arquero("Archer", 100, 6)

    for personaje in (guerrero, mago, arquero):
        personaje.mostrar_estado()
        personaje.atacar()

    guerrero.usar_escudo()
    mago.lanzar_hechizo()
    arquero.disparar_flecha()
