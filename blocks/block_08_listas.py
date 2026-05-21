# BLOQUE 8: LISTAS

from utils.input_utils import read_int, read_int_range


def exercise_1():
    print("Crea una lista, agrégale 3 elementos con append(), ordénala y muéstrala.\n")

    numbers = []
    for index in range(1, 4):
        numbers.append(read_int(f"Ingrese el número {index}: "))

    print(f"\nLista antes de ordenar: {numbers}")
    numbers.sort()
    print(f"Lista después de ordenar: {numbers}")


def exercise_2():
    print("Calcula suma, máximo y mínimo de una lista ingresada.\n")

    quantity = read_int_range("¿Cuántos números tendrá la lista? (3 a 10): ", 3, 10)

    numbers = []
    for index in range(1, quantity + 1):
        numbers.append(read_int(f"Número {index}: "))

    print(f"\nLista: {numbers}")
    print(f"Suma:    {sum(numbers)}")
    print(f"Máximo:  {max(numbers)}")
    print(f"Mínimo:  {min(numbers)}")


def exercise_3():
    print("¿Qué pasa si haces copia = lista y luego copia.append(4)?\n")

    numbers = [1, 2, 3]
    copy_reference = numbers

    print(f"Lista original: {numbers}")
    print(f"copy_reference (asignación directa): {copy_reference}")

    copy_reference.append(4)

    print(f"\nDespués de copy_reference.append(4):")
    print(f"  numbers:        {numbers}")
    print(f"  copy_reference: {copy_reference}")

    print("\nExplicación:")
    print("Una asignación directa no crea una nueva lista; ambas variables")
    print("apuntan al mismo objeto en memoria. Para una copia independiente")
    print("hay que usar lista.copy() o list(lista).")


def extra_exercise():
    print("Demuestra una copia independiente con copy() (ejercicio extra).\n")

    numbers = [10, 20, 30]
    independent_copy = numbers.copy()

    print(f"Original antes:    {numbers}")
    print(f"Copia antes:       {independent_copy}")

    independent_copy.append(40)

    print(f"\nDespués de modificar solo la copia:")
    print(f"  Original:  {numbers}")
    print(f"  Copia:     {independent_copy}")
    print("\nLa original no cambió porque copy() crea un objeto nuevo.")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
