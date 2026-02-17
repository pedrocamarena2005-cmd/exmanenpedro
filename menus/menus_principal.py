# MENÚ PRINCIPAL
#EJERCICIO 1:
def ej1_datos():
    dividendo = float(input("Escriba el dividendo: "))
    divisor = float(input("Escriba el divisor: "))
    return dividendo, divisor


def ej1_proceso(dividendo, divisor):
    if divisor == 0:
        return "No se puede dividir por cero"

    cociente = dividendo // divisor
    resto = dividendo % divisor

    if resto == 0:
        return f"La división es exacta. Cociente: {cociente}"
    else:
        return f"La división no es exacta. Cociente: {cociente} Resto: {resto}"


def ej1_resultados(mensaje):
    print(mensaje)


def ejercicio_1():
    dividendo, divisor = ej1_datos()
    mensaje = ej1_proceso(dividendo, divisor)
    ej1_resultados(mensaje)


#EJERCICIO 2: Ecuación A x + B = 0
def ej2_datos():
    print("ECUACIÓN A X + B = 0")
    a = float(input("Escriba el valor del coeficiente a: "))
    b = float(input("Escriba el valor del coeficiente b: "))
    return a, b


def ej2_proceso(a, b):
    if a == 0 and b == 0:
        return "Todos los números son solución"
    elif a == 0:
        return "La ecuación no tiene solución"
    else:
        x = -b / a
        return f"La ecuación tiene una solución: {x}"


def ej2_resultados(mensaje):
    print(mensaje)


def ejercicio_2():
    a, b = ej2_datos()
    mensaje = ej2_proceso(a, b)
    ej2_resultados(mensaje)


#EJERCICIO 3: Centímetros a km, m y cm
def ej3_datos():
    return float(input("Escriba la distancia en centímetros: "))


def ej3_proceso(cm):
    if cm <= 0:
        return None
    km = cm / 100000
    m = cm / 100
    return km, m, cm


def ej3_resultados(resultado):
    if resultado is None:
        print("Debe escribir una distancia mayor que cero")
    else:
        km, m, cm = resultado
        print("\nConversión de distancia:")
        print("Kilómetros:", km)
        print("Metros:", m)
        print("Centímetros:", cm)


def ejercicio_3():
    cm = ej3_datos()
    resultado = ej3_proceso(cm)
    ej3_resultados(resultado)
# MENÚ
def menu_principal():
    while True:
        print("        MENÚ PRINCIPAL        ")
        print("1) Ejercicio 1 - División")
        print("2) Ejercicio 2 - Ecuación AX + B = 0")
        print("3) Ejercicio 3 - Convertir cm a km/m/cm")
        print("0) Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            ejercicio_1()
        elif opcion == "2":
            ejercicio_2()
        elif opcion == "3":
            ejercicio_3()
        elif opcion == "0":
            print("Saliendo... 👋")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")


def main():
    menu_principal()


if __name__ == "__main__":
    main()