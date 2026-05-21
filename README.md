# Guía Práctica Experimental 1 - Programación Orientada a Objetos en Python

Proyecto de la guía práctica de POO con los bloques 0 a 17. El programa se ejecuta desde un menú principal en consola y permite recorrer los bloques de la guía y sus ejercicios uno por uno.

---

## Cómo ejecutar

Desde la carpeta raíz del proyecto:

```bash
python main.py
```

Requisitos: Python 3.10 o superior. No se usan librerías externas, solo módulos de la librería estándar (`os`, `sys`, `time`, `re`, `json`, `functools`).

---

## Estructura del proyecto

```
guia_poo_python/
├── main.py                  # Punto de entrada del programa
├── core/
│   └── screen.py            # Marcos, colores, entrada centrada, limpieza de pantalla
├── menus/
│   ├── menu_base.py         # Clase base reutilizable de menús
│   ├── main_menu.py         # Menú principal
│   └── block_menu.py        # Menú de bloques y de ejercicios
├── utils/
│   └── input_utils.py       # Validadores de entrada (enteros con rango, edad, email, etc.)
├── blocks/
│   ├── block_00_intro_poo.py
│   ├── block_01_constructor.py
│   ├── block_02_tipos_datos.py
│   ├── block_03_operadores.py
│   ├── block_04_entrada_salida.py
│   ├── block_05_condicionales.py
│   ├── block_06_bucles.py
│   ├── block_07_funciones.py
│   ├── block_08_listas.py
│   ├── block_09_tuplas.py
│   ├── block_10_diccionarios.py
│   ├── block_11_conjuntos.py
│   ├── block_12_excepciones.py
│   ├── block_13_decoradores.py
│   ├── block_14_unpacking.py
│   ├── block_15_orden_superior.py
│   ├── block_16_archivos_json.py
│   └── block_17_mixins.py
├── data/                    # Archivos generados por los ejercicios (txt, json)
└── README.md
```

Decisiones de diseño:
- Carpetas y nombres de archivos, clases, variables y funciones en inglés. Mensajes al usuario en español.
- Cada bloque expone una única función pública `run_exercise(option)` que el menú llama. El menú no sabe internamente qué hace cada ejercicio: simplemente le pasa el número.
- Todas las entradas pasan por `utils/input_utils.py`. Eso garantiza que el mensaje de error de validación aparezca **una sola vez**, en rojo, debajo del prompt, se borre solo después de un instante y permita reintentar sin acumular líneas en pantalla.
- Los bloques 0 a 6 muestran 3 ejercicios. A partir del bloque 7, cada bloque incluye un ejercicio extra de práctica como cuarta opción, tal como exige la guía.

---

## Validaciones implementadas

Cada entrada del usuario tiene una validación pensada para que no se pueda romper el programa ni introducir valores fuera de lógica:

- **Enteros y decimales**: rechaza texto no numérico.
- **Rangos lógicos**: edad entre 1 y 120, nota entre 0 y 100, factoriales hasta 20 (más arriba el resultado se vuelve impráctico), límites razonables en bucles para no llenar la consola.
- **Texto**: no se acepta vacío, hay un largo máximo configurable.
- **Nombres**: solo letras y espacios, entre 2 y 40 caracteres.
- **Correo electrónico**: validado con una expresión regular que exige `usuario@dominio.extension`.
- **Precios**: no pueden ser negativos.
- **Opciones de menú**: solo se aceptan números dentro del conjunto válido en cada pantalla.

Cuando la validación falla, el programa borra la línea del input incorrecto, muestra el mensaje de error en rojo en su lugar, espera 1.2 segundos, borra también el mensaje y vuelve a pedir el dato. No se duplican mensajes ni se acumulan líneas.

---

## Documentación del uso de IA por ejercicio

A continuación, para cada ejercicio, se documenta la IA utilizada y los prompts principales tal como exige la sección final de la guía.

> **IA utilizada en todos los ejercicios:** Claude (Anthropic).
> Los prompts a continuación son los textos reales que se usaron para entender el tema y luego para pedirle a la IA un ejercicio similar de práctica.

### Bloque 0 - Introducción a la POO

**Ejercicio 1 — 5 clases para un sistema de biblioteca**
- Prompt para entender: "Explícame con un ejemplo qué clases típicas modelarías en un sistema de biblioteca y por qué."
- Prompt para proceso similar: "Dame un ejercicio parecido pero con un sistema de tienda online, sin darme la respuesta."

**Ejercicio 2 — Clase Persona, 3 instancias**
- Prompt para entender: "Explícame el constructor `__init__` y qué significa `self`, con ejemplo de una clase Persona."
- Prompt para proceso similar: "Propón un ejercicio parecido con una clase Animal donde yo lo resuelva solo."

**Ejercicio 3 — Diferencia entre clase y objeto**
- Prompt para entender: "Explícame la diferencia entre clase y objeto con una analogía simple."
- Prompt para proceso similar: "Dame otra analogía distinta y una pregunta de reflexión sobre la diferencia."

### Bloque 1 - Constructor `__init__`

**Ejercicio 1 — Producto con código, nombre y precio**
- Prompt para entender: "¿Cómo se definen atributos en el constructor y por qué se usa `self`? Muestra ejemplo con Producto."
- Prompt para proceso similar: "Plantéame un ejercicio con clase Libro (título, autor, páginas) para que lo resuelva yo."

**Ejercicio 2 — Validar precio no negativo**
- Prompt para entender: "Explícame cómo validar datos en el constructor para que no se creen objetos inválidos."
- Prompt para proceso similar: "Propón un ejercicio donde una clase Cuenta no permita saldo negativo."

**Ejercicio 3 — Estudiante con `notas=None`**
- Prompt para entender: "¿Por qué es peligroso usar listas como valor por defecto en parámetros? Muéstrame el patrón correcto con `None`."
- Prompt para proceso similar: "Dame un ejercicio similar con clase Carrito y lista de productos."

**Ejercicio 4 — `@classmethod from_dictionary`**
- Prompt para entender: "Explica qué hace `@classmethod` y para qué sirve un constructor alternativo."
- Prompt para proceso similar: "Propón un ejercicio donde una clase Auto se cree desde un diccionario."

### Bloque 2 - Variables y tipos de datos

**Ejercicio 1 — Variables de cada tipo**
- Prompt para entender: "Resume los tipos simples y complejos de Python con un ejemplo de cada uno."
- Prompt para proceso similar: "Pídeme declarar variables de cada tipo pero en el contexto de una receta de cocina."

**Ejercicio 2 — Lista, primer, último y slice**
- Prompt para entender: "Explica cómo funciona el slicing en Python: índices negativos, inicio:fin."
- Prompt para proceso similar: "Dame ejercicios de slicing con una cadena de texto larga."

**Ejercicio 3 — Clase que usa str, list y dict**
- Prompt para entender: "Muestra cómo combinar varios tipos de datos dentro de un método de clase."
- Prompt para proceso similar: "Propón una clase Inventario con texto, lista y diccionario."

### Bloque 3 - Operadores

**Ejercicio 1 — Operadores aritméticos**
- Prompt para entender: "Lista todos los operadores aritméticos de Python con un ejemplo de cada uno."
- Prompt para proceso similar: "Hazme un ejercicio donde ingrese dos números y vea todos los operadores."

**Ejercicio 2 — `==` vs `is`**
- Prompt para entender: "Explícame la diferencia entre `==` y `is` con un ejemplo donde claramente difieran."
- Prompt para proceso similar: "Plantéame un caso con dos diccionarios idénticos para distinguir contenido y referencia."

**Ejercicio 3 — Precedencia de operadores**
- Prompt para entender: "Explica el orden de precedencia de operadores en Python con un ejemplo paso a paso."
- Prompt para proceso similar: "Dame otra expresión compleja y pídeme que la evalúe sin ejecutar."

### Bloque 4 - Entrada y salida

**Ejercicio 1 — `input` y `print` con f-string**
- Prompt para entender: "Explícame `input`, `print` y f-strings, con un ejemplo de saludo personalizado."
- Prompt para proceso similar: "Dame un ejercicio de bienvenida pero con más campos: nombre, ciudad, hobby."

**Ejercicio 2 — Suma y promedio**
- Prompt para entender: "¿Por qué `input` devuelve siempre str? Muestra el casting con `int` y `float`."
- Prompt para proceso similar: "Plantéame un ejercicio de calcular el promedio de 3 notas."

**Ejercicio 3 — Sin convertir, `numero + '5'`**
- Prompt para entender: "Explícame por qué `int + str` falla pero `str + str` los concatena."
- Prompt para proceso similar: "Dame un caso donde la concatenación accidental cause un bug típico."

### Bloque 5 - Condicionales

**Ejercicio 1 — Par o impar**
- Prompt para entender: "Explícame el operador módulo y cómo usarlo para par/impar."
- Prompt para proceso similar: "Propón un ejercicio que diga si un número es múltiplo de otro."

**Ejercicio 2 — Calificación letra**
- Prompt para entender: "Muestra cómo usar `if/elif/else` para asignar una letra a una nota."
- Prompt para proceso similar: "Dame un ejercicio que clasifique IMC en bajo, normal, alto, obeso."

**Ejercicio 3 — Login básico**
- Prompt para entender: "Explica el operador `and` y cómo combinarlo con comparaciones de strings."
- Prompt para proceso similar: "Plantea un login con tres niveles: admin, usuario y visitante."

### Bloque 6 - Bucles

**Ejercicio 1 — `while` del 1 al N**
- Prompt para entender: "Diferencia entre `for` y `while`, con un ejemplo de cada uno."
- Prompt para proceso similar: "Dame un ejercicio de countdown desde N hasta 0 con `while`."

**Ejercicio 2 — `enumerate` sobre lista de frutas**
- Prompt para entender: "Explica para qué sirve `enumerate` y por qué se prefiere a `range(len(...))`."
- Prompt para proceso similar: "Dame un ejercicio de listar materias con su número de orden usando enumerate."

**Ejercicio 3 — Cuadrados de pares con list comprehension**
- Prompt para entender: "Explica list comprehension con condicional `if`."
- Prompt para proceso similar: "Pídeme una comprensión para los cubos de los impares."

### Bloque 7 - Funciones

**Ejercicio 1 — Doble de un número**
- Prompt para entender: "Explica `def`, `return` y parámetros con un ejemplo simple."
- Prompt para proceso similar: "Dame un ejercicio de función `media(a, b)` que devuelva el promedio."

**Ejercicio 2 — Suma con `*args`**
- Prompt para entender: "Explica `*args` y muéstrame cómo aceptar un número variable de argumentos."
- Prompt para proceso similar: "Pídeme una función `maximo(*valores)` sin usar `max()` directo."

**Ejercicio 3 — Factorial recursivo**
- Prompt para entender: "Explícame recursividad con caso base e iteración recursiva en factorial."
- Prompt para proceso similar: "Dame un ejercicio recursivo para calcular Fibonacci."

**Ejercicio extra — Triple de un número**
- Prompt para entender: "Refuerza el concepto de función con retorno con otro ejemplo."
- Prompt para proceso similar: "Plantea una función `potencia(base, exp)` sin usar `**`."

### Bloque 8 - Listas

**Ejercicio 1 — `append` + `sort`**
- Prompt para entender: "Explica los métodos `append` y `sort` con ejemplos."
- Prompt para proceso similar: "Pídeme un ejercicio que agregue palabras y las ordene alfabéticamente."

**Ejercicio 2 — Suma, máximo, mínimo**
- Prompt para entender: "Muestra las funciones `sum`, `max` y `min` sobre listas."
- Prompt para proceso similar: "Dame un ejercicio de calcular promedio, max y min de notas."

**Ejercicio 3 — Asignación vs copia**
- Prompt para entender: "Explica por qué `copia = lista` no crea una copia independiente."
- Prompt para proceso similar: "Hazme un ejercicio que demuestre el mismo efecto con diccionarios."

**Ejercicio extra — `copy()` real**
- Prompt para entender: "¿Qué diferencia hay entre `lista.copy()`, `list(lista)` y `copy.deepcopy`?"
- Prompt para proceso similar: "Dame un ejercicio donde una lista anidada necesite deepcopy."

### Bloque 9 - Tuplas

**Ejercicio 1 — Tupla inmutable**
- Prompt para entender: "Explica por qué las tuplas son inmutables y para qué se usan."
- Prompt para proceso similar: "Pídeme un ejercicio donde compruebe que una tupla no se puede modificar."

**Ejercicio 2 — Unpacking con `*resto`**
- Prompt para entender: "Explica el unpacking de Python con el operador `*`."
- Prompt para proceso similar: "Dame un ejercicio para extraer primero, último y el resto de una tupla."

**Ejercicio 3 — Recorrer coordenadas**
- Prompt para entender: "Muestra cómo recorrer una lista de tuplas con unpacking en el `for`."
- Prompt para proceso similar: "Plantea recorrer una lista de pares (nombre, edad)."

**Ejercicio extra — Convertir tupla a lista**
- Prompt para entender: "Explica cómo modificar 'temporalmente' una tupla."
- Prompt para proceso similar: "Pídeme un ejercicio que añada un elemento al final de una tupla."

### Bloque 10 - Diccionarios

**Ejercicio 1 — Diccionario persona**
- Prompt para entender: "Explica `[]` y `get()` para acceder a un dict."
- Prompt para proceso similar: "Dame un dict de un libro y pídeme acceder a varias claves."

**Ejercicio 2 — Iterar con `items()`**
- Prompt para entender: "Muestra `keys()`, `values()` e `items()`."
- Prompt para proceso similar: "Pídeme recorrer un dict de notas e imprimir cada materia y nota."

**Ejercicio 3 — Referencia vs copia en diccionarios**
- Prompt para entender: "¿Por qué `copia = dict_original` no crea un nuevo diccionario?"
- Prompt para proceso similar: "Plantea un caso similar con diccionarios anidados."

**Ejercicio extra — `dict.copy()` real**
- Prompt para entender: "Muestra cómo hacer una copia independiente de un diccionario."
- Prompt para proceso similar: "Pídeme una copia profunda con un dict que contenga listas."

### Bloque 11 - Conjuntos

**Ejercicio 1 — Unión, intersección, diferencia**
- Prompt para entender: "Explica los operadores `|`, `&`, `-` y `^` entre sets."
- Prompt para proceso similar: "Dame un ejercicio con sets de estudiantes que toman cada materia."

**Ejercicio 2 — Eliminar duplicados**
- Prompt para entender: "Muestra cómo `set` elimina duplicados de una lista."
- Prompt para proceso similar: "Pídeme un ejercicio para encontrar palabras únicas en una frase."

**Ejercicio 3 — Diferencia simétrica**
- Prompt para entender: "Explica la diferencia simétrica y cuándo se usa."
- Prompt para proceso similar: "Plantea encontrar los elementos exclusivos de dos sets."

**Ejercicio extra — `issubset`/`issuperset`**
- Prompt para entender: "Explica `issubset`, `issuperset` y `isdisjoint`."
- Prompt para proceso similar: "Pídeme verificar si un conjunto de ingredientes está dentro de otro."

### Bloque 12 - Excepciones

**Ejercicio 1 — `ValueError` en `int()`**
- Prompt para entender: "Explica `try/except` con `ValueError`."
- Prompt para proceso similar: "Pídeme captar excepciones al convertir texto a `float`."

**Ejercicio 2 — `IndexError`**
- Prompt para entender: "¿Cuándo ocurre `IndexError` y cómo se previene?"
- Prompt para proceso similar: "Plantea acceder al último elemento de una lista vacía."

**Ejercicio 3 — `ValueError` y `ZeroDivisionError`**
- Prompt para entender: "Muestra cómo manejar múltiples excepciones en un solo bloque."
- Prompt para proceso similar: "Pídeme un ejercicio que divida tres números con manejo múltiple."

**Ejercicio extra — `KeyError`**
- Prompt para entender: "Explica `KeyError` y por qué `dict.get()` lo evita."
- Prompt para proceso similar: "Plantea un acceso a clave inexistente con dos formas distintas de evitarlo."

### Bloque 13 - Decoradores

**Ejercicio 1 — Decorador anuncio**
- Prompt para entender: "Explica qué es un decorador y muestra un ejemplo `@announce`."
- Prompt para proceso similar: "Pídeme un decorador que mida tiempo de ejecución."

**Ejercicio 2 — Decorador valida positivo**
- Prompt para entender: "Muestra un decorador que valide argumentos antes de ejecutar."
- Prompt para proceso similar: "Plantea un decorador que rechace cadenas vacías."

**Ejercicio 3 — `@log_call` sobre suma**
- Prompt para entender: "Explica decoradores que loggean entradas y salidas."
- Prompt para proceso similar: "Pídeme un decorador que guarde el historial de llamadas en una lista."

**Ejercicio extra — Contador de llamadas**
- Prompt para entender: "¿Cómo persiste estado un decorador entre llamadas?"
- Prompt para proceso similar: "Plantea un decorador que limite el número máximo de llamadas."

### Bloque 14 - Unpacking

**Ejercicio 1 — `primera, *mitad, ultima`**
- Prompt para entender: "Explica unpacking con `*` en posición intermedia."
- Prompt para proceso similar: "Pídeme un ejercicio donde extraiga primero, segundo y resto."

**Ejercicio 2 — `*lista` al llamar función**
- Prompt para entender: "Diferencia entre `*args` al definir y `*lista` al llamar."
- Prompt para proceso similar: "Plantea pasar una lista de 4 valores a una función de 4 parámetros."

**Ejercicio 3 — Combinar dicts con `**`**
- Prompt para entender: "Muestra cómo combinar diccionarios con `**`."
- Prompt para proceso similar: "Pídeme combinar tres diccionarios con prioridad de uno sobre los otros."

**Ejercicio extra — Tupla a tres variables**
- Prompt para entender: "Repaso de unpacking básico."
- Prompt para proceso similar: "Plantea desempaquetar coordenadas 3D."

### Bloque 15 - Funciones de orden superior

**Ejercicio 1 — `map(+1)`**
- Prompt para entender: "Explica `map` y `lambda` con un ejemplo simple."
- Prompt para proceso similar: "Pídeme aplicar `map` para pasar nombres a mayúsculas."

**Ejercicio 2 — `filter` mayores a umbral**
- Prompt para entender: "Explica `filter` con un predicado lambda."
- Prompt para proceso similar: "Plantea filtrar las palabras de más de 5 letras de una lista."

**Ejercicio 3 — `reduce` multiplicación**
- Prompt para entender: "Explica `reduce` y cómo acumula valores."
- Prompt para proceso similar: "Pídeme un `reduce` que concatene una lista de strings."

**Ejercicio extra — Combinar map y filter**
- Prompt para entender: "Muestra cómo encadenar `filter` y `map`."
- Prompt para proceso similar: "Plantea obtener el doble de los números impares."

### Bloque 16 - Archivos y JSON

**Ejercicio 1 — Escribir y leer texto**
- Prompt para entender: "Explica `open`, modos `r/w/a` y `with`."
- Prompt para proceso similar: "Pídeme un ejercicio que añada líneas en modo `a` sin sobrescribir."

**Ejercicio 2 — Guardar coordenadas en JSON**
- Prompt para entender: "Explica `json.dump` y `json.load` con un dict simple."
- Prompt para proceso similar: "Plantea guardar y leer un dict de configuración."

**Ejercicio 3 — Lista de usuarios en JSON**
- Prompt para entender: "Muestra cómo serializar y deserializar una lista de objetos."
- Prompt para proceso similar: "Pídeme guardar una lista de mascotas con nombre y edad."

**Ejercicio extra — Lista de productos**
- Prompt para entender: "¿Cómo se manejan caracteres especiales con `ensure_ascii=False`?"
- Prompt para proceso similar: "Plantea guardar una lista de libros con título y autor."

### Bloque 17 - Mixins

**Ejercicio 1 — `AverageMixin`**
- Prompt para entender: "Explica qué es un mixin y por qué no se instancia solo."
- Prompt para proceso similar: "Pídeme un `SumMixin` que sume cualquier lista numérica."

**Ejercicio 2 — `ValidationMixin`**
- Prompt para entender: "Muestra cómo un mixin puede validar varios campos."
- Prompt para proceso similar: "Plantea un mixin que valide cédula con dígito verificador."

**Ejercicio 3 — `ExportMixin`**
- Prompt para entender: "Explica cómo un mixin agrega capacidades de exportación reutilizables."
- Prompt para proceso similar: "Pídeme un mixin que exporte también a formato Markdown."

**Ejercicio extra — `AverageMixin` con otra clase**
- Prompt para entender: "Refuerza el concepto reutilizando el mixin en otro contexto."
- Prompt para proceso similar: "Plantea reutilizar `AverageMixin` para una clase de Empleado y sueldos."

---

## Metodología de uso de IA

Por instrucción de la guía, la IA se usa como herramienta de aprendizaje, no de copia. Para cada ejercicio el ciclo aplicado fue:

1. Pedirle a la IA que **explique** el concepto y el ejercicio original.
2. Pedirle un **ejercicio similar** para practicar.
3. **Resolver yo mismo** ese ejercicio similar.
4. Repetir el ciclo si quedaron dudas.

El objetivo es entender el porqué del código, no solo el qué.
