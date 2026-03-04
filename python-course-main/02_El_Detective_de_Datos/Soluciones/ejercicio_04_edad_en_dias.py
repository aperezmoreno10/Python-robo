# Ejercicio 4: Calculadora de Edad en Días
# El objetivo es pedir la edad en años y devolver una aproximación en días.

print("--- Calculadora de Edad en Días ---")

edad_en_anios_str = input("¿Cuántos años tienes? ")

dias_aproximados = int(edad_en_anios_str) * 365

print(f"¡Increíble! Has vivido aproximadamente {dias_aproximados} días.")
print("(Sin contar los años bisiestos, ¡claro!)")

