# json permite leer el catálogo que generó el script anterior.
import json
# requests permite hacer peticiones HTTP desde Python.
import requests
# defaultdict es un diccionario que crea solo una lista vacía cuando una clave aún no existe.
from collections import defaultdict

# Dirección base de la API.
BASE = "https://optcgapi.com"
# Los dos sets que nos interesan.
SETS = ["OP-18", "OP15-EB04"]
# Las mismas etiquetas de variante que usa el script de extracción (D15).
ETIQUETAS_VARIANTE = [
    "Alternate Art",
    "SP",
    "Dash Pack",
    "Manga",
    "Gold",
    "Holy Knights of God Super-Alt Art",
    "Super Leader Alternate Art",
    "TR",
]

# Para cada código, la lista de entradas que tiene en la API: (set, nombre, power).
por_codigo = defaultdict(list)

# Repite lo siguiente para cada set.
for set_id in SETS:
    # Pide las cartas de ese set a la API.
    respuesta = requests.get(BASE + "/api/sets/" + set_id + "/", timeout=30)
    # Si el servidor responde con error, el programa se detiene con un mensaje claro.
    respuesta.raise_for_status()
    # Recorre cada entrada y la apunta bajo su código.
    for entrada in respuesta.json():
        # Añade (set, nombre, power) a la lista de ese código.
        por_codigo[entrada["card_set_id"]].append((set_id, entrada["card_name"], entrada["card_power"]))

# Lee el catálogo guardado y se queda solo con el conjunto de sus códigos.
with open("datos/catalogo.json", encoding="utf-8") as archivo:
    # Conjunto de códigos que sí están en el catálogo.
    guardados = {carta["code"] for carta in json.load(archivo)}

# Muestra los totales: códigos distintos en la API y códigos en el catálogo.
print("Códigos distintos en la API:", len(por_codigo))
print("Códigos en el catálogo:", len(guardados))

# Busca los códigos que están en la API pero no en el catálogo.
desaparecidos = [codigo for codigo in por_codigo if codigo not in guardados]
# Muestra cuántos son.
print("Códigos que están en la API y NO en el catálogo:", len(desaparecidos))
# Imprime cada uno con todas sus entradas, para ver por qué se perdió.
for codigo in sorted(desaparecidos):
    # Imprime el código.
    print("  ", codigo)
    # Imprime cada entrada de ese código con su set, nombre y power.
    for set_id, nombre, power in por_codigo[codigo]:
        print("      ", set_id, "|", nombre, "| power:", power)

# Busca los códigos con 2 o más entradas que NO terminan en etiqueta de variante (los "repetidos" de D24).
print("Códigos con más de una entrada sin etiqueta de variante:")
# Recorre todos los códigos en orden.
for codigo in sorted(por_codigo):
    # Se queda con las entradas cuyo nombre no termina en una etiqueta de variante.
    base = [e for e in por_codigo[codigo] if not any(e[1].endswith("(" + t + ")") for t in ETIQUETAS_VARIANTE)]
    # Si hay dos o más, las muestra.
    if len(base) >= 2:
        # Imprime el código.
        print("  ", codigo)
        # Imprime cada entrada con su set, nombre y power.
        for set_id, nombre, power in base:
            print("      ", set_id, "|", nombre, "| power:", power)