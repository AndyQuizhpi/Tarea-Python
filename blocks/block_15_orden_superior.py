# BLOQUE 15: FUNCIONES DE ORDEN SUPERIOR

from functools import reduce
from utils.input_utils import read_int, read_int_range


def _read_list(quantity):
    """Lee una lista de enteros."""
    numbers = []
    for index in range(1, quantity + 1):
        numbers.append(read_int(f"Número {index}: "))
    return numbers


def exercise_1():
    print("Usa map() para incrementar en 1 cada elemento de una lista.\n")

    quantity = read_int_range("¿Cuántos números tendrá la lista? (2 a 8): ", 2, 8)
    numbers = _read_list(quantity)

    incremented = list(map(lambda value: value + 1, numbers))

    print(f"\nLista original:    {numbers}")
    print(f"Después de map +1: {incremented}")


def exercise_2():
    print("Usa filter() para obtener los mayores a un umbral.\n")

    quantity = read_int_range("¿Cuántos números tendrá la lista? (2 a 8): ", 2, 8)
    numbers = _read_list(quantity)
    threshold = read_int("Ingrese el umbral: ")

    greater = list(filter(lambda value: value > threshold, numbers))

    print(f"\nLista original: {numbers}")
    print(f"Mayores a {threshold}: {greater}")


def exercise_3():
    print("Usa reduce() para multiplicar todos los elementos de una lista.\n")

    quantity = read_int_range("¿Cuántos números tendrá la lista? (2 a 6): ", 2, 6)
    numbers = _read_list(quantity)

    product = reduce(lambda accumulator, value: accumulator * value, numbers)

    print(f"\nLista: {numbers}")
    print(f"Producto de todos los elementos: {product}")


def extra_exercise():
    print("Combina filter() y map() para obtener el cuadrado de los pares (ejercicio extra).\n")

    numbers = [1, 2, 3, 4, 5, 6]

    even_squares = list(map(lambda value: value ** 2, filter(lambda value: value % 2 == 0, numbers)))

    print(f"Lista: {numbers}")
    print(f"Cuadrados de los pares: {even_squares}")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
