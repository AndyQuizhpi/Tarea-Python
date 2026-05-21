# BLOQUE 16: ARCHIVOS Y JSON

import json
import os

from utils.input_utils import (
    read_text,
    read_name,
    read_age,
    read_int_range,
    read_positive_float,
)


DATA_FOLDER = "data"


def _ensure_data_folder():
    """Crea la carpeta data si no existe."""
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)


def exercise_1():
    print("Escribe un texto en un archivo y léelo.\n")

    _ensure_data_folder()
    file_path = os.path.join(DATA_FOLDER, "ejemplo.txt")

    line = read_text("Ingrese el texto que desea guardar en el archivo: ", max_length=80)

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(line + "\n")
    except OSError as error:
        print(f"\nNo se pudo escribir el archivo: {error}")
        return

    print(f"\nTexto guardado en: {file_path}")

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
    except OSError as error:
        print(f"\nNo se pudo leer el archivo: {error}")
        return

    print("Contenido leído del archivo:")
    print(content.strip())


def exercise_2():
    print('Guarda un punto (x, y) en JSON y vuelve a cargarlo.\n')

    _ensure_data_folder()
    file_path = os.path.join(DATA_FOLDER, "coordinates.json")

    x = read_int_range("Coordenada x (-1000 a 1000): ", -1000, 1000)
    y = read_int_range("Coordenada y (-1000 a 1000): ", -1000, 1000)

    data = {"x": x, "y": y}

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError as error:
        print(f"\nNo se pudo escribir el JSON: {error}")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            loaded = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"\nNo se pudo leer el JSON: {error}")
        return

    print(f"\nGuardado en: {file_path}")
    print(f"Datos cargados desde JSON: {loaded}")
    print(f"Valor de x: {loaded['x']}")
    print(f"Valor de y: {loaded['y']}")


def exercise_3():
    print("Guarda una lista de usuarios en JSON, cárgala y recórrela con for.\n")

    _ensure_data_folder()
    file_path = os.path.join(DATA_FOLDER, "users.json")

    quantity = read_int_range("¿Cuántos usuarios desea registrar? (2 a 5): ", 2, 5)

    users = []
    for index in range(1, quantity + 1):
        print(f"\n-- Usuario {index} --")
        name = read_name(f"Nombre del usuario {index}: ")
        age = read_age(f"Edad del usuario {index}: ")
        users.append({"name": name, "age": age})

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(users, file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"\nNo se pudo escribir el JSON: {error}")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            loaded_users = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"\nNo se pudo leer el JSON: {error}")
        return

    print(f"\nUsuarios guardados en: {file_path}")
    print("\nRecorriendo usuarios cargados:")
    for user in loaded_users:
        print(f"  Nombre: {user['name']:20s} | Edad: {user['age']}")


def extra_exercise():
    print("Guarda una lista de productos en JSON y muestra cada producto (ejercicio extra).\n")

    _ensure_data_folder()
    file_path = os.path.join(DATA_FOLDER, "products.json")

    quantity = read_int_range("¿Cuántos productos desea registrar? (2 a 5): ", 2, 5)

    products = []
    for index in range(1, quantity + 1):
        print(f"\n-- Producto {index} --")
        code = read_text(f"Código del producto {index}: ", max_length=10)
        name = read_text(f"Nombre del producto {index}: ", max_length=40)
        price = read_positive_float(f"Precio del producto {index}: ")
        products.append({"code": code, "name": name, "price": price})

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(products, file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"\nNo se pudo escribir el JSON: {error}")
        return

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            loaded_products = json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        print(f"\nNo se pudo leer el JSON: {error}")
        return

    print(f"\nProductos guardados en: {file_path}\n")
    for product in loaded_products:
        print(f"  Código: {product['code']:8s} | Nombre: {product['name']:20s} | Precio: ${product['price']:.2f}")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
