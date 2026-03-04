# Ejercicio 2: Resumen de Compra
# El objetivo es combinar str, int y float en un solo programa.

print("--- Resumen de Compra ---")

# Pedimos el nombre del producto (str)
nombre_producto = input("¿Qué producto estás comprando? ")

# Pedimos el precio, que puede tener decimales (float)
precio_producto = float(input(f"¿Cuál es el precio de un/a {nombre_producto}? "))

# Pedimos la cantidad, que es un número entero (int)
cantidad = int(input(f"¿Cuántos/as {nombre_producto} quieres comprar? "))

# Calculamos el coste total
coste_total = precio_producto * cantidad

# Mostramos el resumen final
print(f"\n--- Ticket ---")
print(f"Producto: {nombre_producto}")
print(f"Total: {cantidad} x {precio_producto} € = {coste_total:.2f} €")