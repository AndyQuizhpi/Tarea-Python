# MENÚ DE BLOQUES Y EJERCICIOS

from menus.menu_base import MenuBase
from core.screen import clear_screen, pause, Frame
from utils.input_utils import read_option

from blocks import block_00_intro_poo
from blocks import block_01_constructor
from blocks import block_02_tipos_datos
from blocks import block_03_operadores
from blocks import block_04_entrada_salida
from blocks import block_05_condicionales
from blocks import block_06_bucles
from blocks import block_07_funciones
from blocks import block_08_listas
from blocks import block_09_tuplas
from blocks import block_10_diccionarios
from blocks import block_11_conjuntos
from blocks import block_12_excepciones
from blocks import block_13_decoradores
from blocks import block_14_unpacking
from blocks import block_15_orden_superior
from blocks import block_16_archivos_json
from blocks import block_17_mixins


# Bloques que NO tienen ejercicio extra de práctica (bloques 0 a 6 según la guía)
BLOCKS_WITHOUT_EXTRA = {
    block_00_intro_poo,
    block_01_constructor,
    block_02_tipos_datos,
    block_03_operadores,
    block_04_entrada_salida,
    block_05_condicionales,
    block_06_bucles,
}


class BlockMenu(MenuBase):
    """Menú para seleccionar bloques y ejercicios."""

    def __init__(self):
        super().__init__("Menú de bloques")

        self.blocks = {
            1:  {"title": "Bloque 0 - Introducción a la POO",        "module": block_00_intro_poo,      "exercise_count": 3},
            2:  {"title": "Bloque 1 - Constructor __init__",         "module": block_01_constructor,    "exercise_count": 4},
            3:  {"title": "Bloque 2 - Variables y tipos de datos",   "module": block_02_tipos_datos,    "exercise_count": 3},
            4:  {"title": "Bloque 3 - Operadores",                   "module": block_03_operadores,     "exercise_count": 3},
            5:  {"title": "Bloque 4 - Entrada y salida",             "module": block_04_entrada_salida, "exercise_count": 3},
            6:  {"title": "Bloque 5 - Condicionales",                "module": block_05_condicionales,  "exercise_count": 3},
            7:  {"title": "Bloque 6 - Bucles",                       "module": block_06_bucles,         "exercise_count": 3},
            8:  {"title": "Bloque 7 - Funciones",                    "module": block_07_funciones,      "exercise_count": 4},
            9:  {"title": "Bloque 8 - Listas",                       "module": block_08_listas,         "exercise_count": 4},
            10: {"title": "Bloque 9 - Tuplas",                       "module": block_09_tuplas,         "exercise_count": 4},
            11: {"title": "Bloque 10 - Diccionarios",                "module": block_10_diccionarios,   "exercise_count": 4},
            12: {"title": "Bloque 11 - Conjuntos",                   "module": block_11_conjuntos,      "exercise_count": 4},
            13: {"title": "Bloque 12 - Excepciones",                 "module": block_12_excepciones,    "exercise_count": 4},
            14: {"title": "Bloque 13 - Decoradores",                 "module": block_13_decoradores,    "exercise_count": 4},
            15: {"title": "Bloque 14 - Unpacking",                   "module": block_14_unpacking,      "exercise_count": 4},
            16: {"title": "Bloque 15 - Funciones de orden superior", "module": block_15_orden_superior, "exercise_count": 4},
            17: {"title": "Bloque 16 - Archivos y JSON",             "module": block_16_archivos_json,  "exercise_count": 4},
            18: {"title": "Bloque 17 - Mixins",                      "module": block_17_mixins,         "exercise_count": 4},
        }

    def show(self):
        while True:
            self.show_header()

            for number, block in self.blocks.items():
                self.frame.print_option(number, block["title"])

            self.frame.print_back_option()
            self.frame.close()

            valid_options = list(self.blocks.keys()) + [0]
            print()
            option = read_option("Seleccione una opción: ", valid_options)

            if option == 0:
                break

            self.show_exercise_menu(self.blocks[option])

    def show_exercise_menu(self, selected_block):
        while True:
            clear_screen()
            frame = Frame()
            frame.print_title(selected_block["title"])

            exercise_count = selected_block["exercise_count"]
            module = selected_block["module"]

            for number in range(1, exercise_count + 1):
                if number == exercise_count and module not in BLOCKS_WITHOUT_EXTRA:
                    frame.print_option(number, "Ejercicio extra de práctica")
                else:
                    frame.print_option(number, f"Ejercicio {number}")

            frame.print_back_option()
            frame.close()

            valid_options = list(range(1, exercise_count + 1)) + [0]
            print()
            option = read_option("Seleccione una opción: ", valid_options)

            if option == 0:
                break

            self.run_exercise(selected_block, option)

    def run_exercise(self, selected_block, option):
        """Ejecuta un ejercicio mostrando el título enmarcado arriba y la
        interacción del ejercicio justo debajo."""

        clear_screen()

        # Marco con el título arriba (centrado)
        frame = Frame()
        is_extra = (
            option == selected_block["exercise_count"]
            and selected_block["module"] not in BLOCKS_WITHOUT_EXTRA
        )
        label = "Ejercicio extra de práctica" if is_extra else f"Ejercicio {option}"
        frame.print_title(f"{selected_block['title']} - {label}")

        print()

        # Ejecuta el ejercicio: sus prints e inputs aparecen aquí abajo
        try:
            selected_block["module"].run_exercise(option)
        except Exception as error:
            print(f"\nOcurrió un error inesperado: {error}")

        print()
        pause()
