"""Ejercicio 2 - Alumno (encapsulacion con getters y setters)."""


class Alumno:
    def __init__(self, nombre):
        self.nombre = nombre
        self.__calificacion = 0  # Atributo privado, se maneja solo con set/get.

    def set_calificacion(self, valor):
        # Validamos antes de modificar el atributo privado: asi evitamos
        # que quede en un estado invalido (fuera de 0-100).
        if 0 <= valor <= 100:
            self.__calificacion = valor
        else:
            print("Calificacion invalida. Debe estar entre 0 y 100.")

    def get_calificacion(self):
        return self.__calificacion


if __name__ == "__main__":
    alumno = Alumno("Marta")

    alumno.set_calificacion(85)
    print(f"Calificacion de {alumno.nombre}: {alumno.get_calificacion()}")

    alumno.set_calificacion(150)  # Debe rechazarse.
    print(f"Calificacion de {alumno.nombre}: {alumno.get_calificacion()}")
