# Ejercicio 1: Calculadora de IMC (Índice de Masa Corporal)
# El objetivo es usar float para cálculos con decimales.

print("--- Calculadora de Índice de Masa Corporal (IMC) ---")

# Pedimos el peso. Usamos float() porque el peso puede tener decimales (ej: 70.5)
peso_str = input("Introduce tu peso en kilogramos (ej: 70.5): ")
peso = float(peso_str)

# Pedimos la altura. Usamos float() porque la altura se mide en metros (ej: 1.75)
altura_str = input("Introduce tu altura en metros (ej: 1.75): ")
altura = float(altura_str)

# Calculamos el IMC: peso / (altura * altura)
imc = peso / (altura ** 2)

# Mostramos el resultado. Usamos un f-string para formatear el número a 2 decimales.
print(f"\nTu peso es {peso} kg y tu altura es {altura} m.")
print(f"Tu Índice de Masa Corporal es: {imc:.2f}")