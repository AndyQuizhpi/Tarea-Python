# BLOQUE 13: DECORADORES

from utils.input_utils import read_int


def announce(function):
    """Decorador que anuncia el inicio y fin de la función."""
    def wrapper(*args, **kwargs):
        print(f"[Iniciando '{function.__name__}']")
        result = function(*args, **kwargs)
        print(f"[Finalizó '{function.__name__}']")
        return result
    return wrapper


def require_positive(function):
    """Decorador que valida que el argumento sea positivo antes de ejecutar."""
    def wrapper(value):
        if value < 0:
            print(f"Error: el valor debe ser positivo. Se recibió {value}.")
            return None
        return function(value)
    return wrapper


def log_call(function):
    """Decorador que imprime los argumentos y el resultado."""
    def wrapper(*args, **kwargs):
        print(f"Llamando a {function.__name__} con args={args}")
        result = function(*args, **kwargs)
        print(f"Resultado: {result}")
        return result
    return wrapper


@announce
def say_hello():
    print("Hola desde la función decorada.")


@require_positive
def square(value):
    return value ** 2


@log_call
def add(a, b):
    return a + b


def exercise_1():
    print('Decorador que imprime un mensaje antes y después de la función.\n')
    say_hello()


def exercise_2():
    print("Decorador que valida que el argumento sea positivo antes de calcular su cuadrado.\n")

    number = read_int("Ingrese un número entero: ")
    result = square(number)

    if result is not None:
        print(f"\nEl cuadrado de {number} es {result}.")


def exercise_3():
    print("Analiza @log_call sobre la función suma(a, b).\n")

    a = read_int("Ingrese a: ")
    b = read_int("Ingrese b: ")

    print()
    add(a, b)


def extra_exercise():
    print("Decorador que mide cuántas veces se ha llamado a una función (ejercicio extra).\n")

    def count_calls(function):
        function.call_count = 0
        def wrapper(*args, **kwargs):
            function.call_count += 1
            print(f"[Llamada #{function.call_count}]")
            return function(*args, **kwargs)
        return wrapper

    @count_calls
    def greet(name):
        print(f"Hola, {name}.")

    greet("Carlos")
    greet("María")
    greet("Andrés")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
