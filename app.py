def menu ():
    print("Seleccione una opción: ")
    print("1. Sumar")
    print("2. Salir")

    op = input("Ingrese su opción: ")

    return op

def sumar (num1, num2):
    return num1 + num2

if __name__ == "__main__":
    print ("***C A L C U L A D O R A ***")

    op = menu()

    if op == "1":
        num1 = float(input("Ingrese el 1er número: "))
        num2 = float(input("Ingrese el 2do número: "))

        resultado = round (sumar(num1, num2), 2)

        print(f"La suma de {num1} + {num2} = {resultado}")

    elif op == "2":
        print("Saliendo del programa...")

    else:
        print("Opción no válida. Por favor, seleccione una opción válida.")
