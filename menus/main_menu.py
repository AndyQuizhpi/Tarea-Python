# MENÚ PRINCIPAL DEL PROGRAMA

from menus.menu_base import MenuBase
from menus.block_menu import BlockMenu
from core.screen import clear_screen


class MainMenu(MenuBase):
    """Menú principal del sistema."""

    def __init__(self):
        super().__init__("Deber de POO en Python")

    def show(self):
        while True:
            self.show_header()

            self.frame.print_option(1, "Ejercicios por bloque")
            self.frame.print_option(2, "Salir")
            self.frame.close()

            option = self.get_option([1, 2])

            if option == 1:
                BlockMenu().show()
            elif option == 2:
                clear_screen()
                print("Programa finalizado. ¡Hasta luego!")
                break
