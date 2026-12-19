# re permite buscar patrones en textos (expresiones regulares).
import re
# requests permite hacer peticiones HTTP desde Python.
import requests
# Counter es un diccionario que cuenta cuántas veces aparece cada elemento.
from collections import Counter

# Dirección base de la API.
BASE = "https://optcgapi.com"
# Los dos sets que nos interesan.
SETS = ["OP-18", "OP15-EB04"]

# Contador vacío donde iremos sumando cada texto entre paréntesis.
contador = Counter()

# Repite lo siguiente para cada set.
for set_id in SETS:
    # Pide las cartas de ese set.
    respuesta = requests.get(BASE + "/api/sets/" + set_id + "/", timeout=30)
    # Si el servidor responde con error, el programa se detiene con un mensaje claro.
    respuesta.raise_for_status()
    # Convierte la respuesta en una lista de diccionarios (una carta por diccionario).
    cartas = respuesta.json()
    # Recorre todas las cartas del set.
    for carta in cartas:
        # findall devuelve el texto de cada paréntesis del nombre; el patrón captura lo que hay dentro de (...).
        for etiqueta in re.findall(r"\(([^()]*)\)", carta["card_name"]):
            # Suma una aparición a esa etiqueta.
            contador[etiqueta] += 1

# Ordena de más a menos frecuente (el signo menos invierte el orden) y, a igualdad, alfabéticamente.
for etiqueta, veces in sorted(contador.items(), key=lambda par: (-par[1], par[0])):
    # Imprime cuántas veces aparece y la etiqueta.
    print(veces, "|", etiqueta)