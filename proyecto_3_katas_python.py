"""
Proyecto 3 - Katas Python
Autor: [Tu Nombre]
Descripción: Resolución de las 32 katas de Python solicitadas, incluyendo funciones,
lambdas, programación funcional (map, filter, reduce), manejo de excepciones,
POO (Arbol, UsuarioBanco) y validaciones.
"""

from functools import reduce
import math


# ==============================================================================
# Excepción personalizada para el ejercicio 10 (y reutilizable en promedio)
# ==============================================================================
class ListaVaciaError(Exception):
    """Excepción lanzada cuando se intenta calcular el promedio de una lista vacía."""


# ------------------------------------------------------------------------------
# 1. Escribe una función que reciba una cadena de texto como parámetro y
# devuelva un diccionario con las frecuencias de cada letra en la cadena. Los
# espacios no deben ser considerados.
# ------------------------------------------------------------------------------
def frecuencia_letras(texto: str) -> dict[str, int]:
    """Devuelve un diccionario con la frecuencia de cada carácter sin espacios."""
    frecuencias: dict[str, int] = {}
    for caracter in texto:
        if caracter.isspace():
            continue
        frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias


# ------------------------------------------------------------------------------
# 2. Dada una lista de números, obtén una nueva lista con el doble de cada
# valor. Usa la función map().
# ------------------------------------------------------------------------------
def doble_de_lista(numeros: list[float]) -> list[float]:
    """Devuelve una nueva lista con el doble de cada número usando map()."""
    return list(map(lambda n: n * 2, numeros))


# ------------------------------------------------------------------------------
# 3. Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras de
# la lista original que contengan la palabra objetivo.
# ------------------------------------------------------------------------------
def palabras_que_contienen(palabras: list[str], objetivo: str) -> list[str]:
    """Devuelve las palabras que contienen objetivo como subcadena."""
    return [palabra for palabra in palabras if objetivo in palabra]


# ------------------------------------------------------------------------------
# 4. Genera una función que calcule la diferencia entre los valores de dos
# listas. Usa la función map().
# ------------------------------------------------------------------------------
def diferencia_listas(lista1: list[float], lista2: list[float]) -> list[float]:
    """Calcula la diferencia elemento a elemento (lista1 - lista2) con map()."""
    return list(map(lambda par: par[0] - par[1], zip(lista1, lista2)))


# ------------------------------------------------------------------------------
# 5. Escribe una función que tome una lista de números como parámetro y un valor
# opcional nota_aprobado (por defecto 5). La función debe calcular la media de
# los números en la lista y determinar si la media es mayor o igual que
# nota_aprobado. Si es así, el estado será "aprobado"; de lo contrario,
# "suspenso". La función debe devolver una tupla que contenga la media y el
# estado.
# ------------------------------------------------------------------------------
def evaluar_media(numeros: list[float], nota_aprobado: float = 5.0) -> tuple[float, str]:
    """Calcula la media y devuelve (media, 'aprobado'|'suspenso')."""
    if not numeros:
        raise ListaVaciaError("No se puede calcular la media de una lista vacía.")
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return (media, estado)


# ------------------------------------------------------------------------------
# 6. Escribe una función que calcule el factorial de un número de manera
# recursiva.
# ------------------------------------------------------------------------------
def factorial_recursivo(n: int) -> int:
    """Calcula n! de forma recursiva para enteros no negativos."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("El factorial solo está definido para enteros >= 0.")
    if n in (0, 1):
        return 1
    return n * factorial_recursivo(n - 1)


# ------------------------------------------------------------------------------
# 7. Genera una función que convierta una lista de tuplas a una lista de
# strings. Usa la función map().
# ------------------------------------------------------------------------------
def tuplas_a_strings(tuplas: list[tuple]) -> list[str]:
    """Convierte cada tupla de la lista en un string usando map()."""
    return list(map(str, tuplas))


# ------------------------------------------------------------------------------
# 8. Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja
# esas excepciones de manera adecuada y muestra un mensaje indicando si la
# división fue exitosa o no.
# ------------------------------------------------------------------------------
def dividir_numeros_usuario() -> float | None:
    """Solicita dos números, intenta dividirlos y reporta el resultado."""
    try:
        numerador = float(input("Introduce el numerador: ").strip())
        denominador = float(input("Introduce el denominador: ").strip())
        resultado = numerador / denominador
    except ValueError:
        print("La división no fue exitosa: debes introducir valores numéricos.")
        return None
    except ZeroDivisionError:
        print("La división no fue exitosa: no se puede dividir entre cero.")
        return None
    else:
        print(f"La división fue exitosa. Resultado: {resultado}")
        return resultado


# ------------------------------------------------------------------------------
# 9. Escribe una función que tome una lista de nombres de mascotas como
# parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en
# España. La lista de mascotas a excluir es ["Mapache", "Tigre",
# "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter().
# ------------------------------------------------------------------------------
MASCOTAS_PROHIBIDAS = {"Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"}


def filtrar_mascotas_permitidas(mascotas: list[str]) -> list[str]:
    """Devuelve una lista excluyendo las mascotas prohibidas en España."""
    return list(filter(lambda m: m not in MASCOTAS_PROHIBIDAS, mascotas))


# ------------------------------------------------------------------------------
# 10. Escribe una función que reciba una lista de números y calcule su
# promedio. Si la lista está vacía, lanza una excepción personalizada y maneja
# el error adecuadamente.
# ------------------------------------------------------------------------------
def calcular_promedio_seguro(numeros: list[float]) -> float | None:
    """Calcula el promedio o captura ListaVaciaError si la lista está vacía."""
    try:
        if not numeros:
            raise ListaVaciaError("La lista está vacía; no se puede calcular el promedio.")
        return sum(numeros) / len(numeros)
    except ListaVaciaError as error:
        print(f"[Error] {error}")
        return None


# ------------------------------------------------------------------------------
# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el
# usuario ingresa un valor no numérico o un valor fuera del rango esperado (por
# ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
# ------------------------------------------------------------------------------
def pedir_edad_usuario() -> int | None:
    """Solicita la edad al usuario y valida que sea un entero entre 0 y 120."""
    try:
        edad = int(input("Introduce tu edad: ").strip())
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120.")
    except ValueError as error:
        print(f"[Error] Edad no válida: {error}")
        return None
    else:
        print(f"Edad registrada: {edad}")
        return edad


# ------------------------------------------------------------------------------
# 12. Genera una función que, al recibir una frase, devuelva una lista con la
# longitud de cada palabra. Usa la función map().
# ------------------------------------------------------------------------------
def longitudes_palabras(frase: str) -> list[int]:
    """Devuelve la longitud de cada palabra en la frase usando map()."""
    return list(map(len, frase.split()))


# ------------------------------------------------------------------------------
# 13. Genera una función que, para un conjunto de caracteres, devuelva una lista
# de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden
# estar repetidas. Usa la función map().
# ------------------------------------------------------------------------------
def letras_mayus_minus(caracteres: set[str] | list[str]) -> list[tuple[str, str]]:
    """Devuelve tuplas (MAYUS, minus) para letras únicas usando map()."""
    letras_unicas = sorted({c.lower() for c in caracteres if c.isalpha()})
    return list(map(lambda c: (c.upper(), c.lower()), letras_unicas))


# ------------------------------------------------------------------------------
# 14. Crea una función que retorne las palabras de una lista que comiencen con
# una letra en específico. Usa la función filter().
# ------------------------------------------------------------------------------
def palabras_por_letra(palabras: list[str], letra: str) -> list[str]:
    """Filtra las palabras que comienzan por la letra indicada (sin importar mayúsculas)."""
    objetivo = letra.lower()
    return list(filter(lambda p: p.lower().startswith(objetivo), palabras))


# ------------------------------------------------------------------------------
# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
# ------------------------------------------------------------------------------
sumar_tres_a_lista = lambda numeros: list(map(lambda n: n + 3, numeros))


# ------------------------------------------------------------------------------
# 16. Escribe una función que tome una cadena de texto y un número entero n
# como parámetros y devuelva una lista de todas las palabras que sean más
# largas que n. Usa la función filter().
# ------------------------------------------------------------------------------
def palabras_mas_largas_que(texto: str, n: int) -> list[str]:
    """Devuelve las palabras del texto cuya longitud sea estrictamente mayor que n."""
    return list(filter(lambda palabra: len(palabra) > n, texto.split()))


# ------------------------------------------------------------------------------
# 17. Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la
# función reduce().
# ------------------------------------------------------------------------------
def digitos_a_numero(digitos: list[int]) -> int:
    """Convierte una lista de dígitos en un número entero usando reduce()."""
    if not digitos:
        raise ValueError("La lista de dígitos no puede estar vacía.")
    return reduce(lambda acc, d: acc * 10 + d, digitos)


# ------------------------------------------------------------------------------
# 18. Escribe un programa en Python que cree una lista de diccionarios con
# información de estudiantes (nombre, edad, calificación) y use filter para
# extraer a los estudiantes con una calificación mayor o igual a 90.
# ------------------------------------------------------------------------------
def estudiantes_destacados(estudiantes: list[dict]) -> list[dict]:
    """Filtra estudiantes con calificación >= 90."""
    return list(filter(lambda est: est.get("calificacion", 0) >= 90, estudiantes))


# ------------------------------------------------------------------------------
# 19. Crea una función lambda que filtre los números impares de una lista dada.
# ------------------------------------------------------------------------------
filtrar_impares = lambda numeros: list(filter(lambda n: n % 2 != 0, numeros))


# ------------------------------------------------------------------------------
# 20. Para una lista con elementos de tipo integer y string, obtén una nueva
# lista solo con los valores int. Usa la función filter().
# ------------------------------------------------------------------------------
def solo_enteros(elementos: list) -> list[int]:
    """Filtra y devuelve únicamente los elementos de tipo int (excluyendo bool)."""
    # Nota: en Python bool es subclase de int, por eso comprobamos type(x) is int
    return list(filter(lambda x: type(x) is int, elementos))


# ------------------------------------------------------------------------------
# 21. Crea una función que calcule el cubo de un número dado mediante una
# función lambda.
# ------------------------------------------------------------------------------
cubo = lambda x: x ** 3


# ------------------------------------------------------------------------------
# 22. Dada una lista numérica, obtén el producto total de los valores. Usa la
# función reduce().
# ------------------------------------------------------------------------------
def producto_total(numeros: list[float]) -> float:
    """Calcula el producto de todos los elementos de una lista."""
    if not numeros:
        return 0
    return reduce(lambda acc, n: acc * n, numeros)


# ------------------------------------------------------------------------------
# 23. Concatena una lista de palabras. Usa la función reduce().
# ------------------------------------------------------------------------------
def concatenar_palabras(palabras: list[str], separador: str = "") -> str:
    """Concatena una lista de palabras usando reduce()."""
    if not palabras:
        return ""
    return reduce(lambda acc, p: f"{acc}{separador}{p}", palabras)


# ------------------------------------------------------------------------------
# 24. Calcula la diferencia total en los valores de una lista. Usa la función
# reduce().
# ------------------------------------------------------------------------------
def diferencia_total(numeros: list[float]) -> float:
    """Calcula la resta acumulada de izquierda a derecha usando reduce()."""
    if not numeros:
        raise ValueError("La lista no puede estar vacía.")
    return reduce(lambda acc, n: acc - n, numeros)


# ------------------------------------------------------------------------------
# 25. Crea una función que cuente el número de caracteres en una cadena de texto
# dada.
# ------------------------------------------------------------------------------
def contar_caracteres(texto: str) -> int:
    """Devuelve el número total de caracteres de una cadena."""
    return len(texto)


# ------------------------------------------------------------------------------
# 26. Crea una función lambda que calcule el resto de la división entre dos
# números dados.
# ------------------------------------------------------------------------------
resto_division = lambda a, b: a % b


# ------------------------------------------------------------------------------
# 27. Crea una función que calcule el promedio de una lista de números.
# ------------------------------------------------------------------------------
def promedio(numeros: list[float]) -> float:
    """Calcula el promedio aritmético de una lista no vacía."""
    if not numeros:
        raise ListaVaciaError("La lista está vacía.")
    return sum(numeros) / len(numeros)


# ------------------------------------------------------------------------------
# 28. Crea una función que busque y devuelva el primer elemento duplicado en
# una lista dada.
# ------------------------------------------------------------------------------
def primer_duplicado(elementos: list):
    """Devuelve el primer elemento que aparece repetido, o None si no hay."""
    vistos = set()
    for elem in elementos:
        if elem in vistos:
            return elem
        vistos.add(elem)
    return None


# ------------------------------------------------------------------------------
# 29. Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#' excepto los últimos cuatro.
# ------------------------------------------------------------------------------
def enmascarar(valor) -> str:
    """Convierte a string y oculta todo con '#' excepto los últimos 4 caracteres."""
    texto = str(valor)
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]


# ------------------------------------------------------------------------------
# 30. Crea una función que determine si dos palabras son anagramas, es decir,
# si están formadas por las mismas letras pero en diferente orden.
# ------------------------------------------------------------------------------
def son_anagramas(palabra1: str, palabra2: str) -> bool:
    """Comprueba si dos palabras son anagramas (ignorando espacios y mayúsculas)."""
    limpia1 = sorted(palabra1.replace(" ", "").lower())
    limpia2 = sorted(palabra2.replace(" ", "").lower())
    return limpia1 == limpia2


# ------------------------------------------------------------------------------
# 31. Crea una función que solicite al usuario ingresar una lista de nombres y
# luego un nombre para buscar en esa lista. Si el nombre está en la lista,
# imprime un mensaje indicando que fue encontrado; de lo contrario, lanza una
# excepción.
# ------------------------------------------------------------------------------
def buscar_nombre_usuario() -> None:
    """Pide una lista de nombres y un objetivo; lanza ValueError si no existe."""
    raw_lista = input("Introduce nombres separados por comas: ")
    nombres = [n.strip() for n in raw_lista.split(",") if n.strip()]
    objetivo = input("Nombre a buscar: ").strip()

    if objetivo in nombres:
        print(f"Nombre '{objetivo}' encontrado en la lista.")
    else:
        raise ValueError(f"El nombre '{objetivo}' no se encuentra en la lista.")


# ------------------------------------------------------------------------------
# 32. Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre en la lista y devuelva el puesto del empleado si se
# encuentra; de lo contrario, devuelve un mensaje indicando que la persona no
# trabaja aquí.
# ------------------------------------------------------------------------------
def buscar_puesto_empleado(nombre_completo: str, empleados: list[dict[str, str]]) -> str:
    """Busca un empleado por nombre completo y devuelve su puesto."""
    for emp in empleados:
        if emp.get("nombre", "").strip().lower() == nombre_completo.strip().lower():
            return emp.get("puesto", "Puesto no especificado")
    return "La persona no trabaja aquí."


# ------------------------------------------------------------------------------
# 33. Crea una función lambda que sume elementos correspondientes de dos listas
# dadas.
# ------------------------------------------------------------------------------
sumar_listas = lambda lista1, lista2: list(map(lambda par: par[0] + par[1], zip(lista1, lista2)))


# ------------------------------------------------------------------------------
# 34. Crea la clase Arbol
# ------------------------------------------------------------------------------
class Arbol:
    """Representa un árbol genérico con tronco y ramas."""

    def __init__(self) -> None:
        self.tronco: int = 1
        self.ramas: list[int] = []

    def crecer_tronco(self) -> None:
        """Aumenta la longitud del tronco en 1 unidad."""
        self.tronco += 1

    def nueva_rama(self) -> None:
        """Agrega una nueva rama de longitud 1."""
        self.ramas.append(1)

    def crecer_ramas(self) -> None:
        """Aumenta en 1 unidad la longitud de todas las ramas existentes."""
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion: int) -> None:
        """Elimina la rama en la posición indicada (índice 0-based)."""
        if posicion < 0 or posicion >= len(self.ramas):
            raise IndexError("Posición de rama fuera de rango.")
        self.ramas.pop(posicion)

    def info_arbol(self) -> dict:
        """Devuelve información del tronco, número de ramas y sus longitudes."""
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": list(self.ramas),
        }


# ------------------------------------------------------------------------------
# 35. Crea la clase UsuarioBanco
# ------------------------------------------------------------------------------
class UsuarioBanco:
    """Representa un usuario bancario con saldo y cuenta corriente."""

    def __init__(self, nombre: str, saldo: float, cuenta_corriente: bool) -> None:
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad: float) -> None:
        """Sustrae dinero del saldo; lanza ValueError si no es posible."""
        if cantidad <= 0:
            raise ValueError("La cantidad a retirar debe ser mayor que cero.")
        if cantidad > self.saldo:
            raise ValueError(f"{self.nombre} no tiene saldo suficiente para retirar {cantidad}.")
        self.saldo -= cantidad

    def agregar_dinero(self, cantidad: float) -> None:
        """Aumenta el saldo del usuario."""
        if cantidad <= 0:
            raise ValueError("La cantidad a agregar debe ser mayor que cero.")
        self.saldo += cantidad

    def transferir_dinero(self, origen: "UsuarioBanco", cantidad: float) -> None:
        """Transfiere dinero desde otro usuario (origen) hacia este usuario."""
        if not origen.cuenta_corriente or not self.cuenta_corriente:
            raise ValueError("Ambos usuarios deben tener cuenta corriente para transferir.")
        origen.retirar_dinero(cantidad)
        self.agregar_dinero(cantidad)


# ------------------------------------------------------------------------------
# 36. Crea una función llamada procesar_texto
# ------------------------------------------------------------------------------
def contar_palabras(texto: str) -> dict[str, int]:
    """Cuenta la frecuencia de cada palabra en el texto."""
    frecuencias: dict[str, int] = {}
    for palabra in texto.split():
        limpia = palabra.strip(".,;:!?()\"'").lower()
        if limpia:
            frecuencias[limpia] = frecuencias.get(limpia, 0) + 1
    return frecuencias


def reemplazar_palabras(texto: str, palabra_original: str, palabra_nueva: str) -> str:
    """Sustituye palabra_original por palabra_nueva en el texto."""
    return " ".join(
        palabra_nueva if p == palabra_original else p for p in texto.split()
    )


def eliminar_palabra(texto: str, palabra: str) -> str:
    """Elimina todas las apariciones de una palabra en el texto."""
    return " ".join(p for p in texto.split() if p != palabra)


def procesar_texto(texto: str, opcion: str, *args):
    """Procesa un texto según 'contar', 'reemplazar' o 'eliminar'."""
    if opcion == "contar":
        return contar_palabras(texto)
    if opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("La opción 'reemplazar' requiere (palabra_original, palabra_nueva).")
        return reemplazar_palabras(texto, args[0], args[1])
    if opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("La opción 'eliminar' requiere (palabra).")
        return eliminar_palabra(texto, args[0])
    raise ValueError(f"Opción no válida: '{opcion}'.")


# ------------------------------------------------------------------------------
# 37. Genera un programa que nos indique si es de noche, de día o de tarde
# según la hora proporcionada por el usuario.
# ------------------------------------------------------------------------------
def momento_del_dia(hora: int) -> str:
    """Devuelve 'día', 'tarde' o 'noche' según la hora (0-23)."""
    if hora < 0 or hora > 23:
        raise ValueError("La hora debe estar entre 0 y 23.")
    if 6 <= hora < 12:
        return "día"
    if 12 <= hora < 20:
        return "tarde"
    return "noche"


def programa_hora() -> None:
    """Solicita la hora al usuario e imprime el momento del día."""
    try:
        hora = int(input("Introduce la hora (0-23): ").strip())
        print(f"Es de {momento_del_dia(hora)}.")
    except ValueError as error:
        print(f"[Error] {error}")


# ------------------------------------------------------------------------------
# 38. Escribe un programa que determine qué calificación en texto tiene un
# alumno según su calificación numérica.
# Reglas: 0 - 69: insuficiente | 70 - 79: bien | 80 - 89: muy bien | 90 - 100: excelente
# ------------------------------------------------------------------------------
def calificacion_texto(nota: float) -> str:
    """Convierte una calificación numérica (0-100) a su equivalente en texto."""
    if nota < 0 or nota > 100:
        raise ValueError("La calificación debe estar entre 0 y 100.")
    if nota <= 69:
        return "insuficiente"
    if nota <= 79:
        return "bien"
    if nota <= 89:
        return "muy bien"
    return "excelente"


# ------------------------------------------------------------------------------
# 39. Escribe una función que tome dos parámetros: figura (una cadena que puede
# ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos
# necesarios para calcular el área de la figura).
# ------------------------------------------------------------------------------
def calcular_area(figura: str, datos: tuple) -> float:
    """Calcula el área de rectangulo (base, altura), circulo (radio,) o triangulo (base, altura)."""
    figura_norm = figura.strip().lower()
    if figura_norm == "rectangulo":
        base, altura = datos
        return base * altura
    if figura_norm == "circulo":
        (radio,) = datos
        return math.pi * (radio ** 2)
    if figura_norm == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    raise ValueError(f"Figura no soportada: '{figura}'.")


# ------------------------------------------------------------------------------
# 40. Escribe un programa en Python que utilice condicionales para determinar el
# monto final de una compra en una tienda en línea, después de aplicar un
# descuento.
# ------------------------------------------------------------------------------
def calcular_compra_online() -> float | None:
    """Solicita precio y cupón opcional para calcular el monto final."""
    try:
        precio = float(input("Precio original del artículo: ").strip())
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()
        if tiene_cupon in ("sí", "si", "s"):
            cupon = float(input("Valor del cupón de descuento: ").strip())
            if cupon > 0:
                precio_final = max(0.0, precio - cupon)
            else:
                print("Cupón no válido (debe ser mayor a 0). No se aplica descuento.")
                precio_final = precio
        elif tiene_cupon in ("no", "n"):
            precio_final = precio
        else:
            print("Respuesta no reconocida. No se aplica descuento.")
            precio_final = precio

        print(f"Precio final de la compra: {precio_final:.2f}")
        return precio_final
    except ValueError as error:
        print(f"[Error] {error}")
        return None


# ==============================================================================
# Pruebas y casos de uso (1 - 40)
# ==============================================================================
if __name__ == "__main__":
    print("1:", frecuencia_letras("hola mundo"))
    print("2:", doble_de_lista([1, 2, 3, 4]))
    print("3:", palabras_que_contienen(["programar", "gramo", "python", "programa"], "gram"))
    print("4:", diferencia_listas([10, 20, 30], [3, 5, 10]))
    print("5:", evaluar_media([6, 7, 8]))
    print("6:", factorial_recursivo(5))
    print("7:", tuplas_a_strings([(1, "a"), (2, "b")]))
    print("9:", filtrar_mascotas_permitidas(["Perro", "Mapache", "Gato", "Tigre", "Conejo"]))
    print("10 (vacía):", calcular_promedio_seguro([]))
    print("10 (válida):", calcular_promedio_seguro([10, 20, 30]))
    print("12:", longitudes_palabras("Aprender Python es divertido"))
    print("13:", letras_mayus_minus({"a", "A", "b", "c", "1"}))
    print("14:", palabras_por_letra(["Ana", "pedro", "Alfonso", "luis"], "a"))
    print("15:", sumar_tres_a_lista([1, 2, 3]))
    print("16:", palabras_mas_largas_que("Python es un lenguaje muy potente", 4))
    print("17:", digitos_a_numero([5, 7, 2]))
    print("18:", estudiantes_destacados([{"nombre": "Ana", "edad": 20, "calificacion": 95}, {"nombre": "Luis", "edad": 21, "calificacion": 82}]))
    print("19:", filtrar_impares([1, 2, 3, 4, 5, 6]))
    print("20:", solo_enteros([1, "dos", 3, True, "4", 5]))
    print("21:", cubo(3))
    print("22:", producto_total([2, 3, 4]))
    print("23:", concatenar_palabras(["Hola", "mundo", "Python"], " "))
    print("24:", diferencia_total([100, 20, 10]))
    print("25:", contar_caracteres("Python"))
    print("26:", resto_division(10, 3))
    print("27:", promedio([10, 20, 30]))
    print("28:", primer_duplicado(["a", "b", "c", "b", "a"]))
    print("29:", enmascarar("123456789"))
    print("30:", son_anagramas("roma", "amor"))
    print("32:", buscar_puesto_empleado("Ana García", [{"nombre": "Ana García", "puesto": "Data Engineer"}]))
    print("33:", sumar_listas([1, 2, 3], [4, 5, 6]))

    arbol = Arbol()
    arbol.crecer_tronco()
    arbol.nueva_rama()
    arbol.crecer_ramas()
    arbol.nueva_rama()
    arbol.nueva_rama()
    arbol.quitar_rama(2)
    print("34:", arbol.info_arbol())

    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)
    bob.agregar_dinero(20)
    try:
        alicia.transferir_dinero(bob, 80)
    except ValueError as err:
        print("35 (transferencia fallida esperada):", err)
    alicia.retirar_dinero(50)
    print("35 saldos:", alicia.saldo, bob.saldo)

    texto_ejemplo = "hola mundo hola python"
    print("36 contar:", procesar_texto(texto_ejemplo, "contar"))
    print("36 reemplazar:", procesar_texto(texto_ejemplo, "reemplazar", "hola", "adiós"))
    print("36 eliminar:", procesar_texto(texto_ejemplo, "eliminar", "mundo"))
    print("37:", momento_del_dia(15))
    print("38:", calificacion_texto(92))
    print("39:", calcular_area("rectangulo", (4, 5)))