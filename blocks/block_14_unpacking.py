# BLOQUE 14: UNPACKING (DESEMPAQUETADO)

from utils.input_utils import read_int


def multiply(a, b, c):
    """Multiplica tres números."""
    return a * b * c


def exercise_1():
    print("Desempaqueta (10, 20, 30, 40) en primera, *mitad, ultima.\n")

    values = (10, 20, 30, 40)
    first, *middle, last = values

    print(f"Tupla: {values}")
    print(f"primera = {first}")
    print(f"mitad   = {middle}")
    print(f"ultima  = {last}")


def exercise_2():
    print("Usa *lista para pasar [2, 3, 4] como argumentos a multiplicar(a, b, c).\n")

    print("Ingrese 3 valores para multiplicar:")
    a = read_int("Valor 1: ")
    b = read_int("Valor 2: ")
    c = read_int("Valor 3: ")

    arguments = [a, b, c]
    result = multiply(*arguments)

    print(f"\nLista de argumentos: {arguments}")
    print(f"multiply(*arguments) = {result}")


def exercise_3():
    print("Combina dos diccionarios usando ** sin perder los originales.\n")

    dict_a = {"name": "Carlos", "age": 20}
    dict_b = {"city": "Guayaquil", "career": "Ingeniería"}

    merged = {**dict_a, **dict_b}

    print(f"dict_a:   {dict_a}")
    print(f"dict_b:   {dict_b}")
    print(f"combinado: {merged}")


def extra_exercise():
    print("Desempaqueta una tupla en varias variables (ejercicio extra).\n")

    point = (5, 10, 15)
    x, y, z = point

    print(f"Tupla: {point}")
    print(f"x = {x}")
    print(f"y = {y}")
    print(f"z = {z}")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
