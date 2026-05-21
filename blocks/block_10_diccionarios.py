# BLOQUE 10: DICCIONARIOS

from utils.input_utils import read_name, read_age, read_text


def exercise_1():
    print("Crea un dict persona con nombre, edad y ciudad. Accede con [] y con get().\n")

    name = read_name("Nombre: ")
    age = read_age("Edad: ")
    city = read_text("Ciudad: ", max_length=30)

    person = {"name": name, "age": age, "city": city}

    print(f"\nDiccionario creado: {person}")
    print("\nAcceso con []:")
    print(f"  person['name'] = {person['name']}")
    print(f"  person['age']  = {person['age']}")

    print("\nAcceso con get():")
    print(f"  person.get('city')        = {person.get('city')}")
    print(f"  person.get('phone', 'N/D')= {person.get('phone', 'N/D')}")


def exercise_2():
    print("Itera sobre los items del dict e imprime cada clave y valor.\n")

    person = {"nombre": "María", "edad": 22, "ciudad": "Quito", "carrera": "Ingeniería"}

    print(f"Diccionario: {person}\n")
    print("Recorrido con .items():")
    for key, value in person.items():
        print(f"  {key:10s} -> {value}")


def exercise_3():
    print('¿Qué pasa si haces copy_data = data y luego copy_data["b"] = 2?\n')

    data = {"a": 1}
    copy_data = data

    print(f"Antes:")
    print(f"  data:      {data}")
    print(f"  copy_data: {copy_data}")

    copy_data["b"] = 2

    print(f"\nDespués de copy_data['b'] = 2:")
    print(f"  data:      {data}")
    print(f"  copy_data: {copy_data}")

    print("\nExplicación:")
    print("Ambas variables apuntan al mismo diccionario; modificar 'copy_data'")
    print("también modifica 'data'. Para evitarlo se usa data.copy().")


def extra_exercise():
    print("Demuestra la copia independiente con .copy() (ejercicio extra).\n")

    data = {"a": 1}
    independent_copy = data.copy()

    independent_copy["b"] = 2

    print(f"data:             {data}")
    print(f"independent_copy: {independent_copy}")
    print("\nLa copia es independiente: la original no se ve afectada.")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
