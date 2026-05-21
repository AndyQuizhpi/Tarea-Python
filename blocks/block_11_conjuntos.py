# BLOQUE 11: CONJUNTOS (SET)

from utils.input_utils import read_int_range, read_int


def _read_set(label, quantity):
    """Lee `quantity` enteros del usuario y los devuelve como set."""
    print(f"\n-- {label} --")
    values = set()
    for index in range(1, quantity + 1):
        values.add(read_int(f"Elemento {index}: "))
    return values


def exercise_1():
    print("Crea dos conjuntos y calcula unión, intersección y diferencia.\n")

    quantity = read_int_range("¿Cuántos elementos tendrá cada conjunto? (2 a 6): ", 2, 6)

    set_a = _read_set("Conjunto A", quantity)
    set_b = _read_set("Conjunto B", quantity)

    print(f"\nA = {set_a}")
    print(f"B = {set_b}")
    print(f"\nUnión        (A | B) = {set_a | set_b}")
    print(f"Intersección (A & B) = {set_a & set_b}")
    print(f"Diferencia   (A - B) = {set_a - set_b}")


def exercise_2():
    print("Elimina los duplicados de una lista usando set.\n")

    numbers = [1, 2, 2, 3, 3, 3, 4]
    print(f"Lista con duplicados: {numbers}")

    without_duplicates = sorted(set(numbers))
    print(f"Sin duplicados:       {without_duplicates}")


def exercise_3():
    print("Calcula (A | B) - (A & B) y explica el resultado.\n")

    set_a = {1, 2, 3, 4}
    set_b = {3, 4, 5, 6}

    union = set_a | set_b
    intersection = set_a & set_b
    result = union - intersection

    print(f"A = {set_a}")
    print(f"B = {set_b}")
    print(f"A | B = {union}")
    print(f"A & B = {intersection}")
    print(f"(A | B) - (A & B) = {result}")
    print(f"\nEste resultado equivale a la diferencia simétrica (A ^ B):")
    print(f"A ^ B = {set_a ^ set_b}")
    print("Son los elementos que están en A o en B, pero no en ambos.")


def extra_exercise():
    print("Verifica si un conjunto es subconjunto de otro (ejercicio extra).\n")

    small_set = {1, 2}
    large_set = {1, 2, 3, 4, 5}

    print(f"small_set = {small_set}")
    print(f"large_set = {large_set}")
    print(f"\n¿small_set es subconjunto de large_set? {small_set.issubset(large_set)}")
    print(f"¿large_set es superconjunto de small_set? {large_set.issuperset(small_set)}")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
