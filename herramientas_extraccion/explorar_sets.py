# requests permite hacer peticiones HTTP desde Python.
import requests
# json sirve para imprimir los datos con formato legible.
import json

# Dirección base de la API: todas las rutas cuelgan de aquí.
BASE = "https://optcgapi.com"
# Los identificadores de los dos sets que nos interesan, tal como los usa la API.
SETS = ["OP-18", "OP15-EB04"]

# Repite lo siguiente para cada set de la lista.
for set_id in SETS:
    # Pide las cartas de ese set; la ruta termina en barra, como en la documentación.
    respuesta = requests.get(BASE + "/api/sets/" + set_id + "/", timeout=30)
    # Muestra el set y el código de estado HTTP (200 significa que fue bien).
    print("---", set_id, "estado HTTP:", respuesta.status_code)
    # Si no fue bien, salta al siguiente set sin romper el programa.
    if respuesta.status_code != 200:
        continue
    # Convierte el texto JSON de la respuesta en listas y diccionarios de Python.
    datos = respuesta.json()
    # Muestra si es una lista o un diccionario y cuántos elementos tiene.
    print(type(datos).__name__, len(datos))
    # Si es una lista, coge la primera carta; si no, usa el dato tal cual.
    primero = datos[0] if isinstance(datos, list) else datos
    # Imprime esa primera carta con sangría (solo los primeros 1.500 caracteres).
    print(json.dumps(primero, indent=2, ensure_ascii=False)[:1500])