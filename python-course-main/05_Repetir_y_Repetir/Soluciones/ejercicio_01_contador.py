# Ejercicio 1: Contador hasta N
# Pide un número y usa un bucle for para contar desde 1 hasta ese número.

print("--- Contador hasta N ---")
numero_limite_str = input("Introduce un número entero positivo: ")
numero_limite = int(numero_limite_str)

print(f"Contando desde 1 hasta {numero_limite}:")

# range(1, numero_limite + 1) genera una secuencia desde 1 hasta numero_limite
for numero in range(1, numero_limite + 1):
    print(numero)
