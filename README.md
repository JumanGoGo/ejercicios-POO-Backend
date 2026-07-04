# Ejercicios de Programación Orientada a Objetos (Python)

Proyecto de práctica para reforzar los conceptos fundamentales de POO en Python.

## Estructura

```
EjerciciosPOO/
│
├── README.md
│
├── 1_Variables/            → Ámbito de variables (globales, locales, de instancia, de clase)
│   ├── ejercicio1.py
│   ├── ejercicio2.py
│   └── ejercicio3.py
│
├── 2_Herencia/              → Herencia simple y sobrescritura de métodos
│   ├── ejercicio1.py
│   ├── ejercicio2.py
│   └── ejercicio3.py
│
├── 3_Sobrecarga/            → Sobrecarga simulada (Python no la soporta nativamente)
│   ├── ejercicio1.py
│   └── ejercicio2.py
│
├── 4_Encapsulacion/         → Atributos privados, getters y setters
│   ├── ejercicio1.py
│   └── ejercicio2.py
│
├── 5_Polimorfismo/          → Mismo método, comportamiento distinto por clase
│   ├── ejercicio1.py
│   └── ejercicio2.py
│
├── 6_Clases_anidadas/       → Clases dentro de clases
│   ├── ejercicio1.py
│   └── ejercicio2.py
│
└── proyecto_final/
    └── sistema_videojuego.py  → Integra todos los conceptos anteriores
```

## Conceptos cubiertos

1. **Variables**: alcance global vs. local, variables de instancia (propias de cada objeto) y variables de clase (compartidas por todas las instancias).
2. **Herencia**: clases hijas que reutilizan atributos/métodos de una clase padre y agregan comportamiento propio.
3. **Sobrecarga**: en Python se simula con `*args` y argumentos opcionales, ya que no existe sobrecarga real de métodos como en Java o C++.
4. **Encapsulación**: atributos privados (`__atributo`) accesibles solo a través de métodos que validan su modificación.
5. **Polimorfismo**: un mismo nombre de método (`hacer_sonido()`, `calcular_pago()`, `atacar()`...) se comporta distinto según la clase del objeto que lo invoca.
6. **Clases anidadas**: clases definidas dentro de otra clase cuando solo tienen sentido en ese contexto (ej. `Procesador` dentro de `Computadora`).

## Cómo ejecutar

Cada archivo es independiente y se ejecuta directamente:

```bash
python 1_Variables/ejercicio1.py
```

El `proyecto_final/sistema_videojuego.py` combina variables, herencia, sobrecarga, encapsulación, polimorfismo y clases anidadas en un solo sistema de ejemplo.
