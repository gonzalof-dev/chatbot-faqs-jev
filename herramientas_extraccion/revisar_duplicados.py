# requests permite hacer peticiones HTTP desde Python.
import requests
# defaultdict es un diccionario que crea solo la lista vacía la primera vez que se usa una clave.
from collections import defaultdict

# Dirección base de la API.
BASE = "https://optcgapi.com"
# Los dos sets que nos interesan.
SETS = ["OP-18", "OP15-EB04"]

# Repite lo siguiente para cada set.
for set_id in SETS:
    # Pide las cartas de ese set.
    respuesta = requests.get(BASE + "/api/sets/" + set_id + "/", timeout=30)
    # Si el servidor responde con error, el programa se detiene con un mensaje claro.
    respuesta.raise_for_status()
    # Convierte la respuesta en una lista de diccionarios (una carta por diccionario).
    cartas = respuesta.json()

    # Agrupará las cartas por código: la clave es el código y el valor, la lista de entradas con ese código.
    por_codigo = defaultdict(list)
    # Recorre todas las cartas del set.
    for carta in cartas:
        # Añade la carta a la lista de su código.
        por_codigo[carta["card_set_id"]].append(carta)

    # Imprime el set como encabezado.
    print("---", set_id)
    # Compara cuántas entradas hay con cuántos códigos distintos.
    print("entradas:", len(cartas), "| códigos distintos:", len(por_codigo))

    # Contador para enseñar solo unos pocos duplicados.
    mostrados = 0
    # Recorre cada código con su lista de entradas.
    for codigo, grupo in por_codigo.items():
        # Si el código tiene más de una entrada y aún no hemos enseñado 3...
        if len(grupo) > 1 and mostrados < 3:
            # Imprime el código repetido.
            print(codigo)
            # Recorre las entradas repetidas de ese código.
            for carta in grupo:
                # Imprime nombre, rareza y los primeros 40 caracteres del texto (or "" evita fallar si no hay texto).
                print("   ", carta["card_name"], "|", carta["rarity"], "|", (carta["card_text"] or "")[:40])
            # Suma uno al contador.
            mostrados += 1