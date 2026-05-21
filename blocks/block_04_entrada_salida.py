# BLOQUE 4: ENTRADA Y SALIDA

from utils.input_utils import read_name, read_age, read_float, read_text


def exercise_1():
    print("Solicita nombre y edad y muestra un mensaje personalizado con f-string.\n")

    name = read_name("Ingrese su nombre: ")
    age = read_age("Ingrese su edad: ")

    print(f"\nHola {name}, tienes {age} años. ¡Bienvenido al curso de POO!")


def exercise_2():
    print("Lee dos números, calcula su suma y promedio, e imprímelos.\n")

    first_number = read_float("Ingrese el primer número: ")
    second_number = read_float("Ingrese el segundo número: ")

    total = first_number + second_number
    average = total / 2

    print(f"\nSuma:     {total}")
    print(f"Promedio: {average}")


def exercise_3():
    print('Sin convertir el input, imprime el resultado de número + "5". ¿Qué pasa?\n')

    number_text = read_text("Ingrese un número (se tratará como texto): ", max_length=10)
    result = number_text + "5"

    print(f"\nResultado tal cual: {result}")
    print("\nExplicación:")
    print("input() siempre devuelve un str. Al concatenarlo con '5'")
    print("Python no suma, simplemente une los textos.")
    print(f"Por eso ingresar 10 produce '105' y no 15.")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3}
    selected = exercises.get(option)
    if selected:
        selected()
