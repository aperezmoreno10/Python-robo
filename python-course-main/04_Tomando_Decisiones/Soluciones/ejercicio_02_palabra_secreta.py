# Ejercicio 2: Adivina la Palabra Secreta
# Compara la entrada del usuario con un valor predefinido.

PALABRA_SECRETA = "python"

intento = input("Adivina la palabra secreta (pista: es un lenguaje de programación): ")

if intento == PALABRA_SECRETA:
    print("¡Felicidades! Has adivinado la palabra secreta.")
else:
    print(f"Lo siento, '{intento}' no es la palabra correcta. ¡Inténtalo de nuevo!")