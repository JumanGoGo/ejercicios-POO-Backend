"""Ejercicio 1 - Calculadora de experiencia (ambito de variables)."""

# Variable global: visible en todo el modulo, se comparte entre todas las llamadas.
BONO_XP = 50


def calcular_xp_total(xp_base):
    # xp_base es un parametro: se comporta como variable local dentro de la funcion.
    # xp_total tambien es local: no existe fuera de esta funcion.
    xp_total = xp_base + BONO_XP
    return xp_total


if __name__ == "__main__":
    xp_base = 100
    xp_total = calcular_xp_total(xp_base)

    # Aqui accedemos a la variable global BONO_XP directamente porque
    # no fue reasignada dentro de ninguna funcion (solo leida).
    print("XP base:", xp_base)
    print("BONO:", BONO_XP)
    print("XP total:", xp_total)
