def menu ():
    print("Seleccione una opción: ")
    print("1. Sumar")
    print("2. Restar")
    print("3. División")
    print("4. Multiplicación")
    print("5. Salir")

    op = input("Ingrese su opción: ")

    return op

def sumar (num1, num2):
    return num1 + num2

def restar (num1, num2):
    return num1 - num2

def division (num1, num2):
    return num1 / num2

def mult (num1, num2):
    return num1 * num2

if __name__ == "__main__":
    print ("***C A L C U L A D O R A ***")

    op = menu()

    if op == "1":
        num1 = int(input("Ingrese el 1er número: "))
        num2 = int(input("Ingrese el 2do número: "))

        resultado = round (sumar(num1, num2), 2)

        print(f"La suma de {num1} + {num2} = {resultado}")

    elif op == "2":
        num1 = int(input("Ingrese el 1er número: "))
        num2 = int(input("Ingrese el 2do número: "))

        resultado = round (restar(num1, num2), 2)

        print(f"La resta de {num1} - {num2} = {resultado}")

    elif op == "3":
        num1 = int(input("Ingrese el 1er número: "))
        num2 = int(input("Ingrese el 2do número: "))

        try:
            resultado = round(division(num1, num2), 2)
            print(f"La división de {num1} / {num2} = {resultado}")
        except ZeroDivisionError:
            print("Error: No se puede dividir entre 0.")


    elif op == "4":
        num1 = int(input("Ingrese el 1er número: "))
        num2 = int(input("Ingrese el 2do número: "))

        resultado = round (mult(num1, num2), 2)

        print(f"La Multiplicación de {num1} x {num2} = {resultado}")

    elif op == "5":
        print("Saliendo del programa...")

    else:
        print("Opción no válida. Por favor, seleccione una opción válida.")

