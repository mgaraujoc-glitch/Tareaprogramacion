"""Calculadora Avanzada con Historial"""

import math

# ---------------- FUNCIONES BÁSICAS ---------------- #

def sumar(x, y):
    return x + y

def restar(x, y):
    return x - y

def multiplicar(x, y):
    return x * y

def dividir(x, y):
    return "Error: División por cero" if y == 0 else x / y

def potencia(x, y):
    return x ** y

def modulo(x, y):
    return x % y

# ---------------- FUNCIONES TRIGONOMÉTRICAS Y LOGARITMO ---------------- #

def seno(x):
    return math.sin(math.radians(x))

def coseno(x):
    return math.cos(math.radians(x))

def tangente(x):
    return math.tan(math.radians(x))

def logaritmo(x):
    return math.log(x) if x > 0 else "Error: log indefinido para números ≤ 0"

# ---------------- HISTORIAL ---------------- #

historial = []

def agregar_historial(texto):
    historial.append(texto)

# ---------------- MENÚ PRINCIPAL ---------------- #

def mostrar_menu():
    print("\n========= CALCULADORA AVANZADA =========")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Módulo")
    print("7. Seno")
    print("8. Coseno")
    print("9. Tangente")
    print("10. Ver historial")
    print("11. Logaritmo natural")
    print("12. Salir")
    print("========================================")

# ---------------- PROGRAMA PRINCIPAL ---------------- #

def calculadora_avanzada():
    print("Bienvenido a la Calculadora Avanzada")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-12): ")

        # Salir
        if opcion == "12":
            print("Gracias por usar la calculadora. ¡Hasta luego!")
            break

        # Operaciones con dos números
        if opcion in ["1", "2", "3", "4", "5", "6"]:
            try:
                n1 = float(input("Ingresa el primer número: "))
                n2 = float(input("Ingresa el segundo número: "))
            except ValueError:
                print("Error: Ingresa valores numéricos válidos.")
                continue

            if opcion == "1":
                r = sumar(n1, n2)
                print("Resultado:", r)
                agregar_historial(f"Suma: {n1} + {n2} = {r}")

            elif opcion == "2":
                r = restar(n1, n2)
                print("Resultado:", r)
                agregar_historial(f"Resta: {n1} - {n2} = {r}")

            elif opcion == "3":
                r = multiplicar(n1, n2)
                print("Resultado:", r)
                agregar_historial(f"Multiplicación: {n1} * {n2} = {r}")

            elif opcion == "4":
                r = dividir(n1, n2)
                print("Resultado:", r)
                agregar_historial(f"División: {n1} / {n2} = {r}")

            elif opcion == "5":
                r = potencia(n1, n2)
                print("Resultado:", r)
                agregar_historial(f"Potencia: {n1}^{n2} = {r}")

            elif opcion == "6":
                r = modulo(n1, n2)
                print("Resultado:", r)
                agregar_historial(f"Módulo: {n1} % {n2} = {r}")

        # Operaciones de un solo número
        elif opcion in ["7", "8", "9", "11"]:
            try:
                if opcion == "11":
                    n = float(input("Ingresa un número positivo: "))
                else:
                    n = float(input("Ingresa un ángulo en grados: "))
            except ValueError:
                print("Error: Ingresa un valor numérico válido.")
                continue

            if opcion == "7":
                r = seno(n)
                print("Seno:", r)
                agregar_historial(f"Seno: sin({n}) = {r}")

            elif opcion == "8":
                r = coseno(n)
                print("Coseno:", r)
                agregar_historial(f"Coseno: cos({n}) = {r}")

            elif opcion == "9":
                r = tangente(n)
                print("Tangente:", r)
                agregar_historial(f"Tangente: tan({n}) = {r}")

            elif opcion == "11":
                r = logaritmo(n)
                print("Logaritmo:", r)
                agregar_historial(f"Logaritmo: log({n}) = {r}")

        # Ver historial
        elif opcion == "10":
            if len(historial) == 0:
                print("No hay operaciones todavía.")
            else:
                print("\n----- HISTORIAL -----")
                for h in historial:
                    print(h)
                print("----------------------")

        else:
            print("Opción no válida, intenta nuevamente.")

# Ejecutar
calculadora_avanzada()