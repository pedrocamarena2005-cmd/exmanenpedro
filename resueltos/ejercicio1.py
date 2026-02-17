# DATOS
def datos():
    dividendo = float(input("Escriba el dividendo: "))
    divisor = float(input("Escriba el divisor: "))
    return dividendo, divisor
# PROCESO
def proceso(dividendo, divisor):

    if divisor == 0:
        return None, None, "No se puede dividir por cero"

    cociente = dividendo // divisor
    resto = dividendo % divisor

    if resto == 0:
        mensaje = f"La división es exacta. Cociente: {cociente}"
    else:
        mensaje = f"La división no es exacta. Cociente: {cociente} Resto: {resto}"

    return cociente, resto, mensaje
# RESULTADOS
def resultados(mensaje):
    print(mensaje)
# LLAMAR FUNCIÓN
def main():
    dividendo, divisor = datos()
    cociente, resto, mensaje = proceso(dividendo, divisor)
    resultados(mensaje)


main()