#Tablas de verdad

A = True
B = True
C = True
print("------Banco-----")
if A and B:
    print("verdadero")
elif A and B or C:
    print("Segunda condicion")
else:
    print("Falos")

print("------Banco-----")

edad = 0 # Cero, None, ""
ingresos = 0
reporte = ""
fiador = ""

edad = int(input("Ingrese su edad:\n "))
ingresos = float(input("Ingrese sus ingresos mensuales:\n"))

fiador = input("Tiene fiador?: (SI/NO)\n")
fiador = input("Esta usted reportado?: (SI/NO)\n").upper()

tieneEded = (edad >= 18 and edad < 75)
#ingresos = (ingresos >=200000.0)

tieneFiador = None

if fiador.upper() == "SI" or ingresos >= 200000.0:
    tieneFiador = True
else:
    tieneFiador = False

tieneReorte = (reporte == "SI")

creditoAprobado = tieneFiador and tieneReorte and tieneEded

if creditoAprobado:
    creditoAprobado = "Felicitsciones"
else:
    creditoAprobado = "Lo sentimos"

print("Edad:", tieneEded)
print("Fiador o Ingresos:", tieneFiador)
print("Reporte:", tieneReorte)
print(f"Estado de su credito: {creditoAprobado}. :)" )

