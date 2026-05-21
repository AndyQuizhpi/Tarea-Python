# BLOQUE 12: EXCEPCIONES

from utils.input_utils import read_text


def exercise_1():
    print("Captura ValueError al intentar convertir un texto a int.\n")

    raw_value = read_text("Ingrese algo (puede ser texto o número): ", max_length=20)

    try:
        number = int(raw_value)
        print(f"\nConversión exitosa: {number} es un entero válido.")
    except ValueError:
        print(f"\nError capturado: '{raw_value}' no se puede convertir a entero.")


def exercise_2():
    print("Captura IndexError al acceder a lista[5] en una lista de 3 elementos.\n")

    numbers = [10, 20, 30]
    print(f"Lista: {numbers}")

    try:
        print(f"Intento de acceder a numbers[5]: {numbers[5]}")
    except IndexError as error:
        print(f"\nError capturado: {error}")
        print("La posición 5 no existe en una lista de solo 3 elementos.")


def exercise_3():
    print("Maneja tanto ValueError como ZeroDivisionError en una división.\n")

    first_raw = read_text("Ingrese el numerador: ", max_length=10)
    second_raw = read_text("Ingrese el denominador: ", max_length=10)

    try:
        first_number = int(first_raw)
        second_number = int(second_raw)
        result = first_number / second_number
        print(f"\nResultado: {first_number} / {second_number} = {result}")
    except ValueError:
        print("\nError: ambos valores deben ser enteros.")
    except ZeroDivisionError:
        print("\nError: no se puede dividir entre cero.")


def extra_exercise():
    print("Captura KeyError al acceder a una clave inexistente (ejercicio extra).\n")

    student = {"name": "Carlos", "age": 20}
    print(f"Diccionario: {student}")

    try:
        print(f"Intento de acceder a student['city']: {student['city']}")
    except KeyError as error:
        print(f"\nError capturado: la clave {error} no existe en el diccionario.")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
