#calculadra simple

def calcular(valor1, valor2, parametro):
    if parametro == "+":
        resultado = valor1 + valor2 

    elif parametro == "-":
        resultado = valor1 - valor2

    elif parametro == "*":
        resultado = valor1 * valor2
    
    elif parametro == "/":
        resultado = valor1 / valor2

    else:
      print('El parametro ingresado no es valido')
      #return"SI"
    
    print('El resultado de la operacion es: ', resultado)
    #return "OK"

numero1 = 0
numero2 = 0
parametro = ""


mensaje = """
    Ingrese el simbolo de la operacion que quiere realizar:
    Sumar: +
    Restar: -
    multiplicar: *
    Dividir: /
"""


 #varible_salida = "SI"


"""while(varible_salida != "OK"):  
     parametro = input (mensaje) 
     varible_salida = calcular(numero1, numero2, parametro)"""

for i in range(1,3):
  numero1 = int(input("Ingrese un numero a operar: "))
  numero2 = int(input("Ingrese un segundo numero a operar: "))
  parametro = input (mensaje) 

 

calcular(numero1, numero2, parametro)
