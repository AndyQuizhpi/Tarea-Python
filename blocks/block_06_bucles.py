# BLOQUE 6: BUCLES

from utils.input_utils import read_int_range


def exercise_1():
    print("Imprime los números del 1 al N usando while.\n")

    limit = read_int_range("Ingrese el límite N (entre 1 y 50): ", 1, 50)

    counter = 1
    print(f"\nNúmeros del 1 al {limit}:")
    while counter <= limit:
        print(f"  {counter}")
        counter += 1


def exercise_2():
    print("Recorre una lista de frutas con enumerate() e imprime índice y nombre.\n")

    fruits = ["manzana", "pera", "uva", "banana", "naranja"]

    print("Lista de frutas:")
    for index, fruit in enumerate(fruits, start=1):
        print(f"  {index}. {fruit}")


def exercise_3():
    print("Crea una lista de cuadrados de pares del 1 al N usando list comprehension.\n")

    limit = read_int_range("Ingrese el límite N (entre 2 y 50): ", 2, 50)

    even_squares = [number ** 2 for number in range(1, limit + 1) if number % 2 == 0]

    print(f"\nCuadrados de los pares entre 1 y {limit}:")
    print(even_squares)


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3}
    selected = exercises.get(option)
    if selected:
        selected()
