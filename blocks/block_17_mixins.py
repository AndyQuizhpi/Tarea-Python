# BLOQUE 17: MIXINS

import json
import re

from utils.input_utils import (
    read_name,
    read_age,
    read_email,
    read_grade,
    read_int_range,
    read_text,
    read_positive_float,
)


_EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


class AverageMixin:
    """Mixin para calcular el promedio de una lista de notas."""

    def calculate_average(self, grades):
        if not grades:
            return 0.0
        return sum(grades) / len(grades)


class ValidationMixin:
    """Mixin para validar datos de un usuario."""

    def validate_email(self, email):
        return bool(_EMAIL_REGEX.match(email or ""))

    def validate_age(self, age):
        return isinstance(age, int) and age >= 18


class ExportMixin:
    """Mixin para exportar datos en formato JSON y CSV."""

    def export_json(self, data):
        return json.dumps(data, indent=4, ensure_ascii=False)

    def export_csv(self, data):
        if not data:
            return ""

        headers = list(data[0].keys())
        lines = [",".join(headers)]

        for item in data:
            row = [str(item.get(header, "")) for header in headers]
            lines.append(",".join(row))

        return "\n".join(lines)


class Student(AverageMixin):
    """Estudiante que usa AverageMixin."""

    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def show_average(self):
        average = self.calculate_average(self.grades)
        print(f"Estudiante: {self.name}")
        print(f"Notas: {self.grades}")
        print(f"Promedio final: {average:.2f}")


class User(ValidationMixin):
    """Usuario que usa ValidationMixin."""

    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age

    def register(self):
        email_ok = self.validate_email(self.email)
        age_ok = self.validate_age(self.age)

        print(f"Usuario: {self.name}")
        print(f"Correo:  {self.email}")
        print(f"Edad:    {self.age}")

        if email_ok and age_ok:
            print("\nDatos válidos. Usuario registrado correctamente.")
        else:
            print("\nDatos inválidos. No se pudo registrar el usuario:")
            if not email_ok:
                print("  - El correo no tiene un formato válido.")
            if not age_ok:
                print("  - La edad debe ser entero igual o mayor a 18.")


class Report(ExportMixin):
    """Reporte que usa ExportMixin."""

    def __init__(self, data):
        self.data = data

    def show_json(self):
        print(self.export_json(self.data))

    def show_csv(self):
        print(self.export_csv(self.data))


def exercise_1():
    print("AverageMixin: calcula el promedio de un estudiante.\n")

    name = read_name("Nombre del estudiante: ")
    quantity = read_int_range("¿Cuántas notas tiene? (1 a 8): ", 1, 8)

    grades = []
    for index in range(1, quantity + 1):
        grades.append(read_grade(f"Nota {index} (0 a 100): "))

    student = Student(name, grades)
    print()
    student.show_average()


def exercise_2():
    print("ValidationMixin: valida correo y edad de un usuario.\n")

    name = read_name("Nombre del usuario: ")
    email = read_email("Correo del usuario: ")
    age = read_age("Edad del usuario: ")

    user = User(name, email, age)
    print()
    user.register()


def exercise_3():
    print("ExportMixin: exporta una lista de productos a JSON y CSV.\n")

    quantity = read_int_range("¿Cuántos productos exportará? (2 a 4): ", 2, 4)

    products = []
    for index in range(1, quantity + 1):
        print(f"\n-- Producto {index} --")
        code = read_text(f"Código del producto {index}: ", max_length=10)
        name = read_text(f"Nombre del producto {index}: ", max_length=40)
        price = read_positive_float(f"Precio del producto {index}: ")
        products.append({"code": code, "name": name, "price": price})

    report = Report(products)

    print("\nFormato JSON:")
    report.show_json()

    print("\nFormato CSV:")
    report.show_csv()


def extra_exercise():
    print("Combina AverageMixin con datos predefinidos (ejercicio extra).\n")

    student = Student("María", [10, 9, 8, 10])
    student.show_average()


def run_exercise(option):
    exercises = {1: exercise_1, 2: exercise_2, 3: exercise_3, 4: extra_exercise}
    selected = exercises.get(option)
    if selected:
        selected()
