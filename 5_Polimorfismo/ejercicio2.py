"""Ejercicio 2 - Empleados (polimorfismo)."""


class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

    def calcular_pago(self):
        return 0


class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario_mensual):
        super().__init__(nombre)
        self.salario_mensual = salario_mensual

    def calcular_pago(self):
        return self.salario_mensual


class EmpleadoPorHoras(Empleado):
    def __init__(self, nombre, horas_trabajadas, pago_por_hora):
        super().__init__(nombre)
        self.horas_trabajadas = horas_trabajadas
        self.pago_por_hora = pago_por_hora

    def calcular_pago(self):
        return self.horas_trabajadas * self.pago_por_hora


class Freelancer(Empleado):
    def __init__(self, nombre, pago_por_proyecto):
        super().__init__(nombre)
        self.pago_por_proyecto = pago_por_proyecto

    def calcular_pago(self):
        return self.pago_por_proyecto


if __name__ == "__main__":
    empleados = [
        EmpleadoTiempoCompleto("Ana", 15000),
        EmpleadoPorHoras("Luis", 20, 150),
        Freelancer("Marco", 8000),
    ]

    # Cada tipo de empleado calcula su pago de forma distinta,
    # pero se llama con la misma interfaz: calcular_pago().
    for empleado in empleados:
        print(f"{empleado.nombre} debe recibir: ${empleado.calcular_pago()}")
