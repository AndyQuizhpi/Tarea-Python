# BLOQUE 1: EL CONSTRUCTOR __init__

from utils.input_utils import read_text, read_positive_float, read_name, read_age


class Product:
    """Clase que representa un producto con código, nombre y precio."""

    def __init__(self, code, name, price):
        if price < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.code = code
        self.name = name
        self.price = price

    def show_information(self):
        print(f"Código: {self.code}")
        print(f"Nombre: {self.name}")
        print(f"Precio: ${self.price:.2f}")


class Student:
    """Clase que representa a un estudiante con nombre y lista de notas."""

    def __init__(self, name, grades=None):
        self.name = name
        self.grades = grades if grades is not None else []

    def show_information(self):
        print(f"Nombre: {self.name}")
        print(f"Notas: {self.grades if self.grades else 'sin notas registradas'}")

    @classmethod
    def from_dictionary(cls, data):
        return cls(data["name"], data.get("grades", []))


def exercise_1():
    print("Crea la clase Producto con código, nombre y precio. Instancia 2 productos.\n")

    products = []
    for index in range(1, 3):
        print(f"\n-- Producto {index} --")
        code = read_text(f"Código del producto {index}: ", max_length=10)
        name = read_text(f"Nombre del producto {index}: ", max_length=40)
        price = read_positive_float(f"Precio del producto {index}: ")
        products.append(Product(code, name, price))

    print("\nProductos registrados:")
    for product in products:
        print()
        product.show_information()


def exercise_2():
    print("Agrega validación para que el precio no sea negativo.\n")
    print("Intentaremos crear un producto con precio negativo (debe fallar):\n")

    try:
        product = Product("P003", "Teclado", -15)
        product.show_information()
    except ValueError as error:
        print(f"Validación funcionó. Error capturado: {error}")

    print("\nAhora un producto con precio válido:\n")
    product = Product("P004", "Monitor", 250)
    product.show_information()


def exercise_3():
    print("Crea Estudiante con nombre y notas=None. Si no hay notas, inicia lista vacía.\n")

    name = read_name("Nombre del estudiante: ")
    student = Student(name)

    print("\nEstudiante creado sin pasar notas:")
    student.show_information()

    print("\nEjemplo con notas iniciales pasadas al constructor:")
    student_with_grades = Student("María", [9, 8, 10])
    student_with_grades.show_information()


def exercise_4():
    print("Agrega un @classmethod desde_diccionario que cree un Estudiante desde un dict.\n")

    name = read_name("Nombre del estudiante: ")
    age = read_age("Edad del estudiante: ")

    student_data = {"name": name, "grades": [], "age": age}
    student = Student.from_dictionary(student_data)

    print("\nEstudiante creado desde un diccionario:")
    student.show_information()
    print(f"Edad almacenada en el diccionario original: {student_data['age']}")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: exercise_4}
    selected = exercises.get(option)
    if selected:
        selected()
