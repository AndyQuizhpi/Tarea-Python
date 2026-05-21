# FUNCIONES REUTILIZABLES PARA VALIDAR ENTRADAS DEL USUARIO

import re
from core.screen import read_centered_input


# Patrón de email: algo@algo.algo
_EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def read_option(message, valid_options):
    """Lee una opción del menú y valida que esté permitida."""

    def validate(value):
        value = value.strip()
        if not value.isdigit():
            raise ValueError
        option = int(value)
        if option not in valid_options:
            raise ValueError
        return option

    return read_centered_input(
        message,
        validate,
        "Opción no válida. Intente nuevamente."
    )


def read_int(message):
    """Lee un número entero válido."""

    def validate(value):
        return int(value.strip())

    return read_centered_input(
        message,
        validate,
        "Debe ingresar un número entero válido."
    )


def read_int_range(message, minimum, maximum):
    """Lee un entero dentro de un rango lógico (incluye los extremos)."""

    def validate(value):
        number = int(value.strip())
        if number < minimum or number > maximum:
            raise ValueError
        return number

    return read_centered_input(
        message,
        validate,
        f"Debe ingresar un entero entre {minimum} y {maximum}."
    )


def read_positive_int(message):
    """Lee un entero mayor o igual a cero."""

    def validate(value):
        number = int(value.strip())
        if number < 0:
            raise ValueError
        return number

    return read_centered_input(
        message,
        validate,
        "Debe ingresar un entero igual o mayor a cero."
    )


def read_float(message):
    """Lee un número decimal válido."""

    def validate(value):
        return float(value.strip())

    return read_centered_input(
        message,
        validate,
        "Debe ingresar un número válido."
    )


def read_float_range(message, minimum, maximum):
    """Lee un decimal dentro de un rango lógico."""

    def validate(value):
        number = float(value.strip())
        if number < minimum or number > maximum:
            raise ValueError
        return number

    return read_centered_input(
        message,
        validate,
        f"Debe ingresar un número entre {minimum} y {maximum}."
    )


def read_positive_float(message):
    """Lee un decimal mayor o igual a cero."""

    def validate(value):
        number = float(value.strip())
        if number < 0:
            raise ValueError
        return number

    return read_centered_input(
        message,
        validate,
        "Debe ingresar un número igual o mayor a cero."
    )


def read_text(message, max_length=60):
    """Lee un texto no vacío con largo máximo razonable."""

    def validate(value):
        text = value.strip()
        if not text:
            raise ValueError
        if len(text) > max_length:
            raise ValueError
        return text

    return read_centered_input(
        message,
        validate,
        f"Debe ingresar un texto no vacío (máximo {max_length} caracteres)."
    )


def read_name(message):
    """Lee un nombre (solo letras y espacios, 2 a 40 caracteres)."""

    def validate(value):
        text = value.strip()
        if len(text) < 2 or len(text) > 40:
            raise ValueError
        # Solo letras (con acentos) y espacios
        for character in text:
            if not (character.isalpha() or character.isspace()):
                raise ValueError
        return text

    return read_centered_input(
        message,
        validate,
        "Debe ingresar un nombre de 2 a 40 letras."
    )


def read_age(message):
    """Lee una edad lógica (1 a 120 años)."""
    return read_int_range(message, 1, 120)


def read_grade(message):
    """Lee una nota numérica de 0 a 100."""
    return read_float_range(message, 0, 100)


def read_email(message):
    """Lee un correo con formato válido."""

    def validate(value):
        email = value.strip()
        if not _EMAIL_REGEX.match(email):
            raise ValueError
        return email

    return read_centered_input(
        message,
        validate,
        "Debe ingresar un correo válido (ejemplo: usuario@dominio.com)."
    )


def read_yes_no(message):
    """Lee una confirmación s/n y devuelve True o False."""

    def validate(value):
        answer = value.strip().lower()
        if answer in ("s", "si", "sí", "y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        raise ValueError

    return read_centered_input(
        message,
        validate,
        "Responda con 's' para sí o 'n' para no."
    )
