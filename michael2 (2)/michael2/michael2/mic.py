def saludar(nombre):
    print("Hola mudo", nombre)


for numero in  range(1,3):
    print(numero)
    print("----------")
    nombre = input("Ingrese su nombre: ")
    if nombre.lower() == "salir":
        break
    saludar(nombre)


while(True):
    nombre = input("Ingrese su nombre: ")


# lower() Pasar minisculas
#upper() Pasar minisculas
# strip() Quitar espacios    
    if nombre.lower() == "salir":
        break

    saludar(nombre)