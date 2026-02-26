def main():
    print("INICIO PROGRAMA")
    producto = {}

    nombre = input("Ingrese el nombre del producto:\n")
    precio = float(input("Ingese el prcio:\n"))
    cantidad = int(input("ingrese la cantidad"))


    producto["Nombre"] = nombre
    producto["precio"] = precio
    producto["cantidad"] = cantidad
    print("El diccionario es:", producto["Nombre"])


if __name__ == '__main__':
    main() 