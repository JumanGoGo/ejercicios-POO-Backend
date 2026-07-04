"""Ejercicio 2 - Universidad (clases anidadas de varios niveles)."""


class Universidad:
    class Facultad:
        # Carrera esta anidada dentro de Facultad, que a su vez esta
        # anidada dentro de Universidad: jerarquia de 3 niveles.
        class Carrera:
            def __init__(self, nombre, duracion_semestres):
                self.nombre = nombre
                self.duracion_semestres = duracion_semestres

            def mostrar_info(self):
                print(f"    Carrera: {self.nombre} ({self.duracion_semestres} semestres)")

        def __init__(self, nombre):
            self.nombre = nombre
            self.carreras = []

        def agregar_carrera(self, carrera):
            self.carreras.append(carrera)

        def mostrar_info(self):
            print(f"  Facultad: {self.nombre}")
            for carrera in self.carreras:
                carrera.mostrar_info()

    def __init__(self, nombre):
        self.nombre = nombre
        self.facultades = []

    def agregar_facultad(self, facultad):
        self.facultades.append(facultad)

    def mostrar_info(self):
        print(f"Universidad: {self.nombre}")
        for facultad in self.facultades:
            facultad.mostrar_info()


if __name__ == "__main__":
    universidad = Universidad("IDESVA")

    ingenieria = Universidad.Facultad("Ingenieria")
    ingenieria.agregar_carrera(Universidad.Facultad.Carrera("Sistemas", 9))
    ingenieria.agregar_carrera(Universidad.Facultad.Carrera("Industrial", 10))

    ciencias = Universidad.Facultad("Ciencias")
    ciencias.agregar_carrera(Universidad.Facultad.Carrera("Biologia", 8))

    universidad.agregar_facultad(ingenieria)
    universidad.agregar_facultad(ciencias)

    universidad.mostrar_info()
