
estudiantes =[
    {"Nombre": "juan", "Notas": [3.0, 4.5, 4.0]},
    {"Nombre": "Maria", "Notas": [3.0, 4.5, 4.0]},
    {"Nombre": "Fabio", "Notas": [3.0, 4.5, 4.0]}
]
print("--- Datos cargados ---")
print(f"Tota de estudiantes:{len(estudiantes)}")

def reporte(estudiantes):
    print("---REPORTE FINAL---")
    for est in estudiantes:
        suma = sum(est["Notas"])
        prom = suma / len(est["Notas"])


        if prom >= 3.0:
           estado = "APROBADO"
        else:
            estado = "REPROBADO"

        print(f"Estudiante: {est["Notas"]} su estado es:{estado}")


reporte(estudiantes)       