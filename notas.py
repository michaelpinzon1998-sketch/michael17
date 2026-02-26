
estudiantes =[
    {"Nombre": "juan", "Notas": [3.0, 4.5, 4.0]},
    {"Nombre": "Maria", "Notas": [4.0, 5.5, 3.0]},
    {"Nombre": "Fabio", "Notas": [3.6, 4.2, 3.5]}
]
print("--- Datos cargados ---")
print(f"Tota de estudiantes:{len(estudiantes)}")

def calcular_promedio(lista_notas):
    if len(lista_notas) == 0:
        return 0
    
    suma = 0
    for nota in lista_notas:
        suma += nota

    promedio = suma / len(lista_notas)  
    return promedio 
 


print("Prueba promedio juan", calcular_promedio(estudiantes[0]["Notas"]))