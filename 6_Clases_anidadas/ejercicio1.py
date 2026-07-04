"""Ejercicio 1 - Computadora (clases anidadas)."""


class Computadora:
    # Procesador esta definida dentro de Computadora porque solo tiene
    # sentido en ese contexto: es un componente, no una entidad independiente.
    class Procesador:
        def __init__(self, marca, nucleos):
            self.marca = marca
            self.nucleos = nucleos

        def mostrar_info(self):
            print(f"Procesador {self.marca} con {self.nucleos} nucleos.")

    def __init__(self, modelo, ram, marca_procesador, nucleos_procesador):
        self.modelo = modelo
        self.ram = ram
        # Para instanciar la clase anidada se usa Computadora.Procesador(...).
        self.procesador = Computadora.Procesador(marca_procesador, nucleos_procesador)

    def mostrar_info(self):
        print(f"Computadora {self.modelo} | RAM: {self.ram}GB")
        self.procesador.mostrar_info()


if __name__ == "__main__":
    pc = Computadora("Laptop X1", 16, "Intel", 8)
    pc.mostrar_info()
