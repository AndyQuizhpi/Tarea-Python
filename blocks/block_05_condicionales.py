# BLOQUE 5: CONDICIONALES

from utils.input_utils import read_int, read_grade, read_text


def exercise_1():
    print("Programa que determina si un número ingresado es par o impar.\n")

    number = read_int("Ingrese un número entero: ")

    if number % 2 == 0:
        print(f"\nEl número {number} es PAR.")
    else:
        print(f"\nEl número {number} es IMPAR.")


def exercise_2():
    print("Asigna calificación letra (A, B, C, D) según nota numérica de 0 a 100.\n")

    grade = read_grade("Ingrese la nota (0 a 100): ")

    if grade >= 90:
        letter = "A"
    elif grade >= 80:
        letter = "B"
    elif grade >= 70:
        letter = "C"
    else:
        letter = "D"

    print(f"\nCon una nota de {grade}, la calificación es: {letter}")


def exercise_3():
    print('Sistema de login: usuario == "admin" y password == "123".\n')

    username = read_text("Usuario: ", max_length=20)
    password = read_text("Contraseña: ", max_length=20)

    if username == "admin" and password == "123":
        print("\nBienvenido al sistema.")
    else:
        print("\nAcceso denegado. Usuario o contraseña incorrectos.")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3}
    selected = exercises.get(option)
    if selected:
        selected()
