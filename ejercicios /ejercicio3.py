# DATOS
def datos():
    return float(input("Escriba la distancia en centímetros: "))
# PROCESO
def proceso(cm):
    if cm <= 0:
        return None

    km = cm / 100000
    m = cm / 100
    return km, m, cm
# RESULTADOS
def resultados(resultado):
    if resultado is None:
        print("Debe escribir una distancia mayor que cero")
    else:
        km, m, cm = resultado
        print("\nConversión de distancia:")
        print("Kilómetros:", km)
        print("Metros:", m)
        print("Centímetros:", cm)
# LLAMAR FUNCIÓN
def main():
    cm = datos()
    resultado = proceso(cm)
    resultados(resultado)


main()