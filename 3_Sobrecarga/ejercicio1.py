"""Ejercicio 1 - Calculadora (simulando sobrecarga con *args).

Python no soporta sobrecarga de metodos como Java/C++ (no puedes tener
dos metodos con el mismo nombre y distinta cantidad de parametros).
En su lugar, se usa *args para aceptar un numero variable de argumentos
y se decide el comportamiento dentro del propio metodo.
"""


class Calculadora:
    def sumar(self, *args):
        # Si se pasa una sola lista, la desempacamos; si no, sumamos los args tal cual.
        if len(args) == 1 and isinstance(args[0], list):
            return sum(args[0])
        return sum(args)


if __name__ == "__main__":
    calc = Calculadora()

    print("sumar(5, 4):", calc.sumar(5, 4))
    print("sumar(5, 4, 8):", calc.sumar(5, 4, 8))
    print("sumar([2, 3, 4, 5]):", calc.sumar([2, 3, 4, 5]))
