# JUEGO DEL AHORCADO
# Programa organizado en 3 capas, igual que el diagrama de arquitectura:
#   1) CAPA DE DATOS         (la información)
#   2) CAPA DE LÓGICA        (las reglas del juego)
#   3) CAPA DE PRESENTACIÓN  (lo que ve el jugador)

import random

# =====================================================
# 1) CAPA DE DATOS
# =====================================================

# Lista de palabras posibles
PALABRAS = ["python", "teclado", "programa", "variable", "software",
            "algoritmo", "diagrama", "computadora"]

# Cantidad de errores permitidos (cada error agrega una parte al muñeco)
INTENTOS_TOTALES = 5

# Estado de la partida: palabra secreta, letras usadas e intentos
estado = {"palabra": "", "letras": [], "intentos": INTENTOS_TOTALES}


def elegir_palabra():
    # Caso de uso: ELEGIR PALABRA (el sistema la escoge al inicio)
    estado["palabra"] = random.choice(PALABRAS)
    estado["letras"] = []
    estado["intentos"] = INTENTOS_TOTALES


# =====================================================
# 2) CAPA DE LÓGICA
# =====================================================

def restar_intento():
    # Caso de uso: RESTAR INTENTO
    estado["intentos"] = estado["intentos"] - 1


def verificar_letra(letra):
    # VERIFICADOR - Caso de uso: VERIFICAR LETRA
    # Devuelve: "repetida", "acierto" o "fallo"
    if letra in estado["letras"]:
        return "repetida"            # una letra repetida NO cuenta como error
    estado["letras"].append(letra)   # guardamos la letra usada
    if letra in estado["palabra"]:
        return "acierto"
    restar_intento()
    return "fallo"


def progreso_palabra():
    # Caso de uso: ACTUALIZAR PROGRESO DE PALABRA
    # Muestra las letras acertadas y guiones en las que faltan
    texto = ""
    for letra in estado["palabra"]:
        if letra in estado["letras"]:
            texto = texto + letra + " "
        else:
            texto = texto + "_ "
    return texto


def gano():
    # REGLA: se gana cuando ya no quedan guiones (Caso de uso: GANAR PARTIDA)
    return "_" not in progreso_palabra()


def perdio():
    # REGLA: se pierde cuando no quedan intentos (Caso de uso: PERDER PARTIDA)
    return estado["intentos"] == 0


def jugar_partida():
    # CONTROLADOR: coordina todo el juego (Caso de uso: INICIAR JUEGO)
    elegir_palabra()
    while True:
        mostrar_pantalla()

        if gano():
            print("¡GANASTE! La palabra era:", estado["palabra"])
            break
        if perdio():
            print("PERDISTE. La palabra era:", estado["palabra"])
            break

        letra = pedir_letra()                # Caso de uso: INGRESAR LETRA
        resultado = verificar_letra(letra)

        if resultado == "repetida":
            print("Ya usaste esa letra (no pierdes intento).")
        elif resultado == "acierto":
            print("¡Bien! La letra está en la palabra.")
        else:
            print("Esa letra no está. Se agrega una parte al muñeco.")


# =====================================================
# 3) CAPA DE PRESENTACIÓN
# =====================================================

# Dibujo del muñeco: empieza solo con la cabeza y suma una parte por error
MUNECO = [
    ["  O   |", "      |", "      |"],     # 0 errores: solo la cabeza
    ["  O   |", "  |   |", "      |"],     # 1 error: cuerpo
    ["  O   |", " /|   |", "      |"],     # 2 errores: brazo izquierdo
    ["  O   |", " /|\\  |", "      |"],    # 3 errores: brazo derecho
    ["  O   |", " /|\\  |", " /    |"],    # 4 errores: pierna izquierda
    ["  O   |", " /|\\  |", " / \\  |"],   # 5 errores: pierna derecha (completo)
]


def mostrar_muneco():
    # Caso de uso: COLOCAR PARTE DEL CUERPO AL MUÑECO
    errores = INTENTOS_TOTALES - estado["intentos"]
    print("  +---+")
    print("  |   |")
    for linea in MUNECO[errores]:
        print(linea)
    print("      |")
    print("=========")


def mostrar_pantalla():
    # PANTALLA DEL JUEGO: muñeco, palabra, intentos y letras usadas
    print()
    mostrar_muneco()
    print("Palabra:", progreso_palabra())
    print("Intentos restantes:", estado["intentos"])
    print("Letras usadas:", ", ".join(estado["letras"]))


def pedir_letra():
    # ENTRADA DE LETRAS: pide una letra hasta que sea válida
    while True:
        letra = input("Ingresa una letra: ").lower()
        if len(letra) == 1 and letra.isalpha():
            return letra
        print("Debes ingresar una sola letra.")


def menu_principal():
    # MENÚ PRINCIPAL: iniciar, reiniciar y salir
    partidas_jugadas = 0
    while True:
        print()
        print("=== JUEGO DEL AHORCADO ===")
        if partidas_jugadas == 0:
            print("1. Iniciar juego")
        else:
            print("1. Reiniciar juego")
        print("2. Salir del juego")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            jugar_partida()
            partidas_jugadas = partidas_jugadas + 1
        elif opcion == "2":
            print("¡Hasta pronto!")   # Caso de uso: SALIR DEL JUEGO
            break
        else:
            print("Opción no válida.")


# Aquí empieza el programa
menu_principal()
