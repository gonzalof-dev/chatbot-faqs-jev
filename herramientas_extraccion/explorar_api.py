# requests permite hacer peticiones HTTP desde Python.
import requests
# json sirve para imprimir los datos con formato legible.
import json

# Dirección base de la API: todas las rutas cuelgan de aquí.
BASE = "https://optcgapi.com"

# Pedimos la lista de todos los sets; timeout=30 evita quedarse esperando si no responde.
respuesta = requests.get(BASE + "/api/allSets/", timeout=30)
# Si el servidor responde con error (404, 500...), el programa se detiene con un mensaje claro.
respuesta.raise_for_status()
# Convierte el texto JSON de la respuesta en listas y diccionarios de Python.
datos = respuesta.json()

# Muestra el tipo de dato (lista o diccionario) y cuántos elementos tiene.
print(type(datos).__name__, len(datos))
# Recorre cada set de la lista, uno por uno.
for conjunto in datos:
    # Imprime el identificador y el nombre en una sola línea, separados por un guion.
    print(conjunto["set_id"], "-", conjunto["set_name"])