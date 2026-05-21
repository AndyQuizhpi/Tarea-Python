# BLOQUE 9: TUPLAS

from utils.input_utils import read_int


def exercise_1():
    print("Crea una tupla con 4 elementos. Intenta modificar el primero y observa el error.\n")

    fixed_tuple = (10, 20, 30, 40)
    print(f"Tupla original: {fixed_tuple}")

    try:
        fixed_tuple[0] = 99
    except TypeError as error:
        print(f"\nError capturado al intentar modificar: {error}")
        print("Las tuplas son inmutables: no se pueden cambiar sus elementos.")


def exercise_2():
    print("Usa unpacking para asignar (a, b, *resto) a partir de una tupla.\n")

    values = (100, 200, 300, 400)
    print(f"Tupla original: {values}")

    a, b, *remainder = values
    print(f"\nDesempaquetado:")
    print(f"  a = {a}")
    print(f"  b = {b}")
    print(f"  resto = {remainder}")


def exercise_3():
    print("Recorre una lista de coordenadas (tuplas) e imprime x e y.\n")

    coordinates = []
    for index in range(1, 4):
        print(f"\n-- Coordenada {index} --")
        x = read_int(f"Valor x de la coordenada {index}: ")
        y = read_int(f"Valor y de la coordenada {index}: ")
        coordinates.append((x, y))

    print("\nCoordenadas ingresadas:")
    for x, y in coordinates:
        print(f"  x = {x}, y = {y}")


def extra_exercise():
    print("Convierte una tupla a lista, modifícala y conviértela de nuevo a tupla.\n")

    original_tuple = (1, 2, 3, 4)
    print(f"Tupla original: {original_tuple}")

    temporary_list = list(original_tuple)
    temporary_list.append(5)
    new_tuple = tuple(temporary_list)

    print(f"Lista temporal modificada: {temporary_list}")
    print(f"Nueva tupla: {new_tuple}")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
