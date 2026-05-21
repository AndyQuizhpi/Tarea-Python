# FUNCIONES PARA MANEJAR LA PANTALLA DE LA CONSOLA

import os
import sys
import time


RESET = "\033[0m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
BOLD = "\033[1m"


def _write(text):
    """Escribe directamente a la consola real, sin pasar por redirecciones."""
    sys.__stdout__.write(text)
    sys.__stdout__.flush()


def clear_screen():
    """Limpia la pantalla de la consola."""
    os.system("cls" if os.name == "nt" else "clear")


def get_terminal_width():
    """Obtiene el ancho de la consola."""
    try:
        return os.get_terminal_size().columns
    except OSError:
        return 80


def center_x(width):
    """Calcula la posición x para centrar un bloque del ancho dado."""
    terminal_width = get_terminal_width()
    return max((terminal_width - width) // 2, 0) + 1


def move_cursor_to_column(column):
    """Mueve el cursor a una columna específica de la línea actual."""
    _write(f"\033[{column}G")


def erase_current_line():
    """Borra la línea donde está el cursor."""
    _write("\r\033[2K")


def erase_previous_line():
    """Sube una línea y la borra."""
    _write("\033[1A\033[2K")


def pause():
    """Pausa el programa hasta que el usuario presione Enter."""
    column = center_x(36)
    move_cursor_to_column(column)
    input("Presione Enter para continuar...")


def read_centered_input(prompt, validator, error_message):
    """
    Lee un dato desde consola con prompt centrado.
    Si el dato no es válido, muestra el error en rojo una sola vez,
    borra el campo y vuelve a pedirlo (sin duplicar líneas).
    """
    column = center_x(60)

    while True:
        move_cursor_to_column(column)
        user_value = input(prompt)

        try:
            return validator(user_value)
        except (ValueError, TypeError):
            # Borra la línea del input erróneo
            erase_previous_line()

            # Muestra el error en rojo, centrado
            move_cursor_to_column(column)
            _write(f"{RED}{error_message}{RESET}\n")

            time.sleep(1.2)

            # Borra el mensaje de error
            erase_previous_line()


class Frame:
    """Clase reutilizable para dibujar marcos centrados."""

    def __init__(self, width=70):
        self.width = width
        self.corner = "+"
        self.horizontal = "="
        self.vertical = "|"
        self.separator = "-"

    def _center_text(self, text):
        column = center_x(self.width + 2)
        _write(f"\033[{column}G{text}\n")

    def print_border(self):
        line = self.corner + self.horizontal * self.width + self.corner
        self._center_text(line)

    def print_separator(self):
        line = self.vertical + self.separator * self.width + self.vertical
        self._center_text(line)

    def print_empty_line(self):
        line = self.vertical + " " * self.width + self.vertical
        self._center_text(line)

    def print_text(self, text):
        content = f" {text}"
        line = self.vertical + content.ljust(self.width)[:self.width] + self.vertical
        self._center_text(line)

    def print_center_text(self, text):
        line = self.vertical + text.center(self.width)[:self.width] + self.vertical
        self._center_text(line)

    def print_title(self, title):
        self.print_border()
        self.print_center_text(f"{BOLD}{CYAN}{title.upper()}{RESET}")
        self.print_border()

    def print_option(self, number, text):
        self.print_text(f"{number}. {text}")

    def print_back_option(self):
        self.print_text("0. Volver")

    def print_exit_option(self):
        self.print_text("0. Salir")

    def print_multiline_text(self, text):
        lines = text.splitlines()

        if not lines:
            self.print_text("Sin contenido para mostrar.")
            return

        for line in lines:
            if not line.strip():
                self.print_empty_line()
                continue

            if len(line) <= self.width - 2:
                self.print_text(line)
            else:
                self._print_wrapped_line(line)

    def _print_wrapped_line(self, line):
        max_length = self.width - 2

        while len(line) > max_length:
            self.print_text(line[:max_length])
            line = line[max_length:]

        if line:
            self.print_text(line)

    def close(self):
        self.print_border()


def show_output_box(title, content):
    """Muestra el resultado de un ejercicio dentro de un marco."""
    frame = Frame(width=78)
    frame.print_title(title)
    frame.print_multiline_text(content)
    frame.close()
