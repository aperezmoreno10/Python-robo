# Ejercicio 4: Calificador de Notas
# Demuestra una cadena de if/elif/else para evaluar rangos.

nota = int(input("Introduce tu nota (del 1 al 10): "))

if nota >= 9:
    print("¡Sobresaliente! ¡Excelente trabajo!")
elif nota >= 7:
    print("Notable. ¡Buen trabajo!")
elif nota >= 5:
    print("Aprobado. ¡Suficiente para pasar!")
else:
    print("Suspendido. Necesitas estudiar un poco más.")