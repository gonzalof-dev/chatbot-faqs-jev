# requests permite hacer peticiones HTTP desde Python.
import requests
# Counter es un diccionario que cuenta cuántas veces aparece cada elemento.
from collections import Counter

# Dirección base de la API.
BASE = "https://optcgapi.com"
# Los dos sets que nos interesan.
SETS = ["OP-18", "OP15-EB04"]

# Aquí juntaremos las cartas de los dos sets en una sola lista.
cartas = []

# Repite lo siguiente para cada set.
for set_id in SETS:
    # Pide las cartas de ese set.
    respuesta = requests.get(BASE + "/api/sets/" + set_id + "/", timeout=30)
    # Si el servidor responde con error, el programa se detiene con un mensaje claro.
    respuesta.raise_for_status()
    # Añade las cartas de este set a la lista común.
    cartas.extend(respuesta.json())

# Campos numéricos: queremos ver solo los valores que NO son un número entero normal.
for campo in ["card_cost", "card_power"]:
    # Cuenta los valores raros: los que no son texto formado solo por dígitos.
    raros = Counter(repr(c[campo]) for c in cartas if not (isinstance(c[campo], str) and c[campo].isdigit()))
    # Muestra el nombre del campo y sus valores raros con cuántas veces salen.
    print(campo, "valores no numéricos:", dict(raros))

# Campos de categoría: queremos ver todos los valores distintos que existen.
for campo in ["card_type", "card_color"]:
    # Cuenta cada valor distinto del campo (repr deja ver comillas, vacíos y None).
    valores = Counter(repr(c[campo]) for c in cartas)
    # Muestra el campo y todos sus valores con cuántas veces salen.
    print(campo, "valores:", dict(valores))