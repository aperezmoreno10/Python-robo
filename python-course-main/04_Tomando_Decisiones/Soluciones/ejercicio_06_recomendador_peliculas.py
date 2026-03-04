# Ejercicio 6: Recomendador de Películas
# Un ejemplo práctico y divertido de if/elif/else.

print("--- Recomendador de Películas ---")
genero = input("¿Qué género te apetece ver hoy? (acción, comedia, drama): ")

if genero.lower() == "acción":
    print("Te recomiendo 'John Wick'. ¡Mucha adrenalina!")
elif genero.lower() == "comedia":
    print("¿Qué tal 'Superbad'? ¡Risas aseguradas!")
elif genero.lower() == "drama":
    print("Te recomiendo 'Forrest Gump'. ¡Prepara los pañuelos!")
else:
    print(f"No tengo recomendaciones para el género '{genero}', pero buscaré algunas.")