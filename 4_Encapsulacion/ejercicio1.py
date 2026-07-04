"""Ejercicio 1 - Cuenta bancaria (encapsulacion)."""


class Cuenta:
    def __init__(self, saldo_inicial=0):
        # El doble guion bajo activa "name mangling": desde fuera de la clase
        # no se puede acceder directamente como cuenta.__saldo, solo mediante
        # los metodos publicos que definimos abajo.
        self.__saldo = saldo_inicial

    def depositar(self, monto):
        if monto <= 0:
            print("El monto a depositar debe ser positivo.")
            return
        self.__saldo += monto
        print(f"Deposito de {monto} realizado.")

    def retirar(self, monto):
        if monto <= 0:
            print("El monto a retirar debe ser positivo.")
            return
        if monto > self.__saldo:
            print("Fondos insuficientes, no se puede retirar.")
            return
        self.__saldo -= monto
        print(f"Retiro de {monto} realizado.")

    def consultar(self):
        print(f"Saldo actual: {self.__saldo}")
        return self.__saldo


if __name__ == "__main__":
    cuenta = Cuenta(100)

    cuenta.consultar()
    cuenta.depositar(50)
    cuenta.retirar(30)
    cuenta.retirar(1000)  # Debe rechazarse: no hay fondos suficientes.
    cuenta.consultar()
