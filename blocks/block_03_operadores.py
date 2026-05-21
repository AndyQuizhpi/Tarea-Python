# BLOQUE 3: OPERADORES

from utils.input_utils import read_int


def exercise_1():
    print("Imprime todos los operadores aritméticos para dos números ingresados.\n")

    a = read_int("Ingrese el primer número entero (a): ")
    b = read_int("Ingrese el segundo número entero (b): ")

    print(f"\na = {a}")
    print(f"b = {b}\n")

    print(f"Suma (a + b)               = {a + b}")
    print(f"Resta (a - b)              = {a - b}")
    print(f"Multiplicación (a * b)     = {a * b}")

    if b != 0:
        print(f"División (a / b)           = {a / b}")
        print(f"División entera (a // b)   = {a // b}")
        print(f"Módulo (a % b)             = {a % b}")
    else:
        print("División, división entera y módulo: no se calculan porque b es 0.")

    print(f"Potencia (a ** b)          = {a ** b}")


def exercise_2():
    print("Crea dos listas idénticas y demuestra que == es True pero is es False.\n")

    first_list = [1, 2]
    second_list = [1, 2]

    print(f"Primera lista:  {first_list}")
    print(f"Segunda lista:  {second_list}")

    print(f"\nfirst_list == second_list -> {first_list == second_list}")
    print(f"first_list is second_list -> {first_list is second_list}")

    print("\nExplicación:")
    print("- == compara el contenido de los objetos.")
    print("- is compara si son el mismo objeto en memoria.")
    print("Aunque las dos listas tienen los mismos valores, están en posiciones")
    print("distintas de memoria, por eso 'is' devuelve False.")


def exercise_3():
    print("Evalúa la expresión x = 2 + 1 * 2 % 2 + (2**1)//2\n")

    x = 2 + 1 * 2 % 2 + (2 ** 1) // 2

    print(f"Resultado: x = {x}\n")
    print("Orden de evaluación (precedencia):")
    print("  1) Paréntesis y potencia:  (2**1)     = 2")
    print("  2) Multiplicación:         1 * 2      = 2")
    print("  3) Módulo:                 2 % 2      = 0")
    print("  4) División entera:        2 // 2     = 1")
    print("  5) Sumas:                  2 + 0 + 1  = 3")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3}
    selected = exercises.get(option)
    if selected:
        selected()
