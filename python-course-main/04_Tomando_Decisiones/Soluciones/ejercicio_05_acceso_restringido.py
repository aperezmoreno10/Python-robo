# Ejercicio 5: Acceso a Área Restringida
# Usa el operador 'and' para verificar múltiples condiciones.

USUARIO_CORRECTO = "admin"
CONTRASENA_CORRECTA = "1234"

usuario = input("Nombre de usuario: ")
contrasena = input("Contraseña: ")

if usuario == USUARIO_CORRECTO and contrasena == CONTRASENA_CORRECTA:
    print("Acceso concedido. ¡Bienvenido al sistema!")
else:
    print("Acceso denegado. Usuario o contraseña incorrectos.")