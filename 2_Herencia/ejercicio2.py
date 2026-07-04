"""Ejercicio 2 - Escuela (herencia con metodos distintos por subclase)."""


class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")


class Alumno(Persona):
    def __init__(self, nombre, edad, grado):
        # super() llama al __init__ de Persona para no repetir codigo.
        super().__init__(nombre, edad)
        self.grado = grado

    def estudiar(self):
        print(f"{self.nombre} esta estudiando para {self.grado}.")


class Profesor(Persona):
    def __init__(self, nombre, edad, materia):
        super().__init__(nombre, edad)
        self.materia = materia

    def dar_clase(self):
        print(f"El profesor {self.nombre} esta dando clase de {self.materia}.")


class Director(Persona):
    def __init__(self, nombre, edad, escuela):
        super().__init__(nombre, edad)
        self.escuela = escuela

    def dirigir(self):
        print(f"El director {self.nombre} dirige la escuela {self.escuela}.")


if __name__ == "__main__":
    alumno = Alumno("Alejandro", 15, "Matematicas")
    profesor = Profesor("Carlos", 40, "Backend")
    director = Director("Ruben", 50, "Cesun")

    for persona in (alumno, profesor, director):
        persona.presentarse()

    alumno.estudiar()
    profesor.dar_clase()
    director.dirigir()
