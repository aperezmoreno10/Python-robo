# Ejercicio 1: Mayor de Edad
# Pide la edad al usuario y le dice si es mayor de edad o no.

edad_str = input("¿Cuántos años tienes? ")
edad = int(edad_str)

# Si la edad es 18 o más, entra en el bloque del if.
if edad >= 18:
    print("Eres mayor de edad. ¡Puedes pasar!")
else: # Si no, entra en el bloque del else.
    print("Eres menor de edad. No puedes pasar.")