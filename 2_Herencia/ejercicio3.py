"""Ejercicio 3 - Vehiculos (sobrescritura de metodo)."""


class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

    def encender(self):
        # Comportamiento por defecto, sera redefinido (override) en cada subclase.
        print(f"El vehiculo {self.marca} se enciende.")


class Auto(Vehiculo):
    def encender(self):
        print(f"El auto {self.marca} enciende con la llave: vrrrum.")


class Moto(Vehiculo):
    def encender(self):
        print(f"La moto {self.marca} enciende con el pedal de arranque.")


class Camion(Vehiculo):
    def encender(self):
        print(f"El camion {self.marca} enciende su motor diesel: rrrooom.")


if __name__ == "__main__":
    vehiculos = [Auto("Nissan"), Moto("Honda"), Camion("Volvo")]

    # Cada objeto ejecuta SU version de encender(), aunque se llame igual.
    for vehiculo in vehiculos:
        vehiculo.encender()
