"""
Programa: Calculadora básica
Autor: Ale Gonzalez
Descripción: Calculadora con operaciones básicas usando menú.
"""


def sumar(a, b):
    """Retorna la suma de dos números."""
    return a + b


def restar(a, b):
    """Retorna la resta de dos números."""
    return a - b


def multiplicar(a, b):
    """Retorna la multiplicación de dos números."""
    return a * b


def dividir(a, b):
    """Retorna la división de dos números."""
    if b == 0:
        return "Error: no se puede dividir entre cero"
    return a / b


def mostrar_menu():
    """Muestra el menú de opciones."""
    print("\nCALCULADORA")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Salir")


def main():
    """Función principal del programa."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "5":
            print("Programa finalizado")
            break

        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))

        if opcion == "1":
            print("Resultado:", sumar(num1, num2))

        elif opcion == "2":
            print("Resultado:", restar(num1, num2))

        elif opcion == "3":
            print("Resultado:", multiplicar(num1, num2))

        elif opcion == "4":
            print("Resultado:", dividir(num1, num2))

        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()