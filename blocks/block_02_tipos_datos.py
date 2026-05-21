# BLOQUE 2: VARIABLES Y TIPOS DE DATOS

from utils.input_utils import read_text, read_int


class DataExample:
    """Contiene un método que usa str, list y dict."""

    def show_data(self, text, numbers, person):
        print(f"Texto: {text}")
        print(f"  Primer carácter: {text[0]}")

        print(f"\nLista: {numbers}")
        print(f"  Último elemento: {numbers[-1]}")

        print(f"\nDiccionario: {person}")
        first_key = next(iter(person))
        print(f"  Valor de la clave '{first_key}': {person[first_key]}")


def exercise_1():
    print("Declara una variable de cada tipo simple y complejo e imprímelas.\n")

    integer_number = 25
    decimal_number = 3.75
    text = "Hola Python"
    is_active = True
    empty_value = None

    fruits = ["manzana", "pera", "uva"]
    coordinates = (10, 20)
    person = {"name": "Ana", "age": 21}
    unique_numbers = {1, 2, 3, 3, 4}

    print(f"int  -> {integer_number}")
    print(f"float-> {decimal_number}")
    print(f"str  -> {text}")
    print(f"bool -> {is_active}")
    print(f"None -> {empty_value}")
    print(f"list -> {fruits}")
    print(f"tuple-> {coordinates}")
    print(f"dict -> {person}")
    print(f"set  -> {unique_numbers}")


def exercise_2():
    print("Crea una lista con 5 elementos. Imprime el primero, el último y lista[1:4].\n")

    numbers = []
    for index in range(1, 6):
        numbers.append(read_int(f"Ingrese el número {index} de la lista: "))

    print(f"\nLista completa: {numbers}")
    print(f"Primer elemento (lista[0]): {numbers[0]}")
    print(f"Último elemento (lista[-1]): {numbers[-1]}")
    print(f"Sublista lista[1:4]: {numbers[1:4]}")


def exercise_3():
    print("Crea una clase con un método que use un str, una list y un dict.\n")

    word = read_text("Ingrese una palabra: ", max_length=20)

    numbers = [10, 20, 30, 40]
    person = {"name": "Carlos", "age": 20, "city": "Guayaquil"}

    DataExample().show_data(word, numbers, person)


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3}
    selected = exercises.get(option)
    if selected:
        selected()
