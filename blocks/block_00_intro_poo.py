# BLOQUE 0: INTRODUCCIÓN A LA PROGRAMACIÓN ORIENTADA A OBJETOS

from utils.input_utils import read_name, read_age


class Person:
    """Clase que representa a una persona con nombre y edad."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_information(self):
        print(f"Nombre: {self.name} | Edad: {self.age} años")


def exercise_1():
    print("Identifica 5 clases para modelar un sistema de biblioteca.\n")

    library_classes = ["Libro", "Usuario", "Prestamo", "Autor", "Categoria"]

    print("Clases sugeridas:")
    for class_name in library_classes:
        print(f"  - {class_name}")


def exercise_2():
    print("Crea la clase Persona con nombre y edad. Instancia 3 objetos.\n")

    people = []
    for index in range(1, 4):
        print(f"\n-- Persona {index} --")
        name = read_name(f"Nombre de la persona {index}: ")
        age = read_age(f"Edad de la persona {index}: ")
        people.append(Person(name, age))

    print("\nPersonas registradas:")
    for person in people:
        person.show_information()


def exercise_3():
    print("Explica con tus palabras la diferencia entre clase y objeto.\n")

    print("Una clase es un molde o plantilla: define qué atributos y")
    print("comportamientos tendrá algo. Por ejemplo, la clase Persona")
    print("indica que toda persona tendrá nombre y edad.\n")

    print("Un objeto es una instancia creada a partir de esa clase.")
    print("Por ejemplo, si creamos Person('Ana', 22) y Person('Luis', 30),")
    print("Ana y Luis son objetos distintos creados con la misma clase.")


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3}
    selected = exercises.get(option)
    if selected:
        selected()
