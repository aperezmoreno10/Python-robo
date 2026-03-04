# Ejercicio 3: Calculadora con Menú
# Usa if/elif/else para realizar diferentes operaciones matemáticas.

num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))
operacion = input("¿Qué operación quieres hacer? (suma/resta): ")

if operacion == "suma":
    resultado = num1 + num2
    print(f"El resultado de la suma es: {resultado}")
elif operacion == "resta":
    resultado = num1 - num2
    print(f"El resultado de la resta es: {resultado}")
else:
    print("Operación no reconocida. Por favor, elige 'suma' o 'resta'.")