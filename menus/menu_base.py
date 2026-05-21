# CLASE BASE PARA LOS MENÚS

from core.screen import clear_screen, Frame
from utils.input_utils import read_option


class MenuBase:
    """Clase base reutilizable para crear menús."""

    def __init__(self, title):
        self.title = title
        self.frame = Frame()

    def show_header(self):
        clear_screen()
        self.frame = Frame()
        self.frame.print_title(self.title)

    def get_option(self, valid_options):
        print()
        return read_option("Seleccione una opción: ", valid_options)
