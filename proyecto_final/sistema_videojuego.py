"""Proyecto final - Sistema de videojuego.

Integra todos los conceptos de POO trabajados en los ejercicios:
  - Variables globales, locales, de instancia y de clase.
  - Herencia (Personaje -> Guerrero / Mago).
  - Sobrecarga simulada de metodos (*args / argumentos opcionales).
  - Encapsulacion (vida privada con validaciones).
  - Polimorfismo (atacar() se comporta distinto segun la subclase).
  - Clases anidadas (Inventario dentro de Personaje).
"""

# Variable global: se usa como configuracion compartida por todo el sistema.
BONO_XP_POR_NIVEL = 10


class Personaje:
    # Variable de clase: cuenta cuantos personajes existen en total,
    # compartida por Personaje y por todas sus subclases (Guerrero, Mago).
    total_personajes = 0

    class Inventario:
        # Clase anidada: el inventario solo tiene sentido dentro de un Personaje,
        # por eso vive dentro de la clase en vez de ser un modulo aparte.
        def __init__(self):
            self.objetos = []

        def agregar(self, objeto):
            self.objetos.append(objeto)

        def mostrar(self):
            return ", ".join(self.objetos) if self.objetos else "(vacio)"

    def __init__(self, nombre, nivel):
        self.nombre = nombre
        self.nivel = nivel
        self.__vida = 100  # Atributo privado: solo se modifica via metodos.
        self.inventario = Personaje.Inventario()  # Cada personaje tiene su propio inventario.
        Personaje.total_personajes += 1

    # --- Encapsulacion: acceso controlado a __vida ---
    def get_vida(self):
        return self.__vida

    def recibir_daño(self, cantidad):
        # Variable local usada solo para el calculo de este metodo.
        vida_restante = max(0, self.__vida - cantidad)
        self.__vida = vida_restante

    def curar(self, cantidad):
        # No dejamos que la vida supere el maximo de 100.
        self.__vida = min(100, self.__vida + cantidad)

    # --- Sobrecarga simulada con argumentos opcionales ---
    def atacar(self, objetivo=None, arma=None):
        if objetivo is None:
            print(f"{self.nombre} ataca al aire.")
        elif arma is None:
            print(f"{self.nombre} ataca a {objetivo.nombre} con sus manos.")
        else:
            print(f"{self.nombre} ataca a {objetivo.nombre} usando {arma}.")

    def calcular_xp_ganada(self, xp_base):
        # xp_base y xp_ganada son variables locales: no persisten fuera del metodo.
        xp_ganada = xp_base + (self.nivel * BONO_XP_POR_NIVEL)
        return xp_ganada

    def mostrar_estado(self):
        print(
            f"{self.nombre} | Nivel {self.nivel} | Vida: {self.get_vida()} "
            f"| Inventario: {self.inventario.mostrar()}"
        )


class Guerrero(Personaje):
    # Polimorfismo: redefine atacar() con su propio comportamiento,
    # aunque se siga llamando igual que en la clase padre.
    def atacar(self, objetivo=None, arma="espada"):
        if objetivo is None:
            print(f"{self.nombre} practica estocadas con su {arma}.")
        else:
            print(f"{self.nombre} ataca a {objetivo.nombre} con un golpe de {arma}.")


class Mago(Personaje):
    def atacar(self, objetivo=None, arma="bola de fuego"):
        if objetivo is None:
            print(f"{self.nombre} carga mana para lanzar {arma}.")
        else:
            print(f"{self.nombre} lanza {arma} sobre {objetivo.nombre}.")


if __name__ == "__main__":
    guerrero = Guerrero("Gerald", nivel=3)
    mago = Mago("Ciri", nivel=4)

    guerrero.inventario.agregar("Espada larga")
    mago.inventario.agregar("Baston magico")

    guerrero.mostrar_estado()
    mago.mostrar_estado()

    # Polimorfismo: mismo metodo atacar(), comportamiento distinto por clase.
    for personaje in (guerrero, mago):
        personaje.atacar()

    guerrero.atacar(mago)
    mago.recibir_daño(30)
    mago.mostrar_estado()

    print("XP ganada por Ciri:", mago.calcular_xp_ganada(xp_base=50))
    print(f"Total de personajes creados: {Personaje.total_personajes}")
