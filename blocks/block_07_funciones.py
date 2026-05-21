# BLOQUE 7: FUNCIONES

from utils.input_utils import read_int, read_int_range


def double_number(value):
    """Devuelve el doble de un número."""
    return value * 2


def sum_numbers(*numbers):
    """Suma todos los números recibidos como argumentos."""
    return sum(numbers)


def factorial(number):
    """Calcula el factorial de un número usando recursividad."""
    if number < 0:
        raise ValueError("No se puede calcular el factorial de un número negativo.")
    if number == 0:
        return 1
    return number * factorial(number - 1)


def triple_number(value):
    """Devuelve el triple de un número."""
    return value * 3


def exercise_1():
    print("Función que calcula el doble de un número.\n")

    number = read_int("Ingrese un número: ")
    print(f"\nEl doble de {number} es: {double_number(number)}")


def exercise_2():
    print("Función que suma todos los elementos de una lista con *args.\n")

    quantity = read_int_range("¿Cuántos números desea sumar? (1 a 10): ", 1, 10)

    numbers = []
    for index in range(1, quantity + 1):
        numbers.append(read_int(f"Ingrese el número {index}: "))

    print(f"\nNúmeros ingresados: {numbers}")
    print(f"Suma total: {sum_numbers(*numbers)}")


def exercise_3():
    print("Función recursiva para calcular el factorial de n.\n")

    # Límite lógico: factorial(20) es razonable; arriba se vuelve enorme
    number = read_int_range("Ingrese un entero entre 0 y 20: ", 0, 20)
    print(f"\nEl factorial de {number} es: {factorial(number)}")


def extra_exercise():
    print("Función que calcula el triple de un número (ejercicio extra).\n")

    number = read_int("Ingrese un número: ")
    print(f"\nEl triple de {number} es: {triple_number(number)}")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
