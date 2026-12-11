def pedir_numero(mensaje):
    return float(input(mensaje))

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    return a / b

num1 = pedir_numero("¿Primer numero? -> ")
num2 = pedir_numero("¿Segundo numero? -> ")
print("Suma:",suma(num1, num2), "Resta:",resta(num1, num2), "Multiplicación:",multiplicacion(num1, num2), "División:",division(num1, num2))