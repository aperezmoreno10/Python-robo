# Ejercicio 2: Mini Calculadora de Suma
# El objetivo es pedir dos números, sumarlos y mostrar el resultado.

# 1. Pedimos el primer número.
numero_uno_str = input("Introduce el primer número: ")

# 2. Pedimos el segundo número.
numero_dos_str = input("Introduce el segundo número: ")

# 3. Convertimos el texto a números enteros (int) y los sumamos.
resultado = int(numero_uno_str) + int(numero_dos_str)

# 4. Mostramos el resultado de una forma clara.
print(f"La suma de {numero_uno_str} y {numero_dos_str} es: {resultado}")

