# DATOS
def datos():
    print("ECUACIÓN A X + B = 0")
    a = float(input("Escriba el valor del coeficiente a: "))
    b = float(input("Escriba el valor del coeficiente b: "))
    return a, b
# PROCESO
def proceso(a, b):

    if a == 0 and b == 0:
        return "Todos los números son solución"

    elif a == 0:
        return "La ecuación no tiene solución"

    else:
        x = -b / a
        return f"La ecuación tiene una solución: {x}"
# RESULTADOS
def resultados(mensaje):
    print(mensaje)
# LLAMAR FUNCIÓN
def main():
    a, b = datos()
    mensaje = proceso(a, b)
    resultados(mensaje)


main()