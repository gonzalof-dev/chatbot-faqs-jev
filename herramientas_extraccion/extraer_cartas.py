# json permite escribir el catálogo en formato JSON.
import json
# re permite buscar y quitar patrones en los textos (expresiones regulares).
import re
# requests permite hacer peticiones HTTP desde Python.
import requests
# Path permite crear carpetas y escribir archivos de forma sencilla.
from pathlib import Path

# Dirección base de la API.
BASE = "https://optcgapi.com"
# Los dos sets que nos interesan (D8).
SETS = ["OP-18", "OP15-EB04"]
# Etiquetas de variante que NO entran en el catálogo (D15).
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
# Patrón de un desempate: un paréntesis que contiene solo un número (084) o un código (OP15-113) (D16 y D17).
PATRON_DESEMPATE = re.compile(r"\s*\((?:\d+|[A-Z]+\d*-\d+)\)")
# Archivo donde se guardará el catálogo (D25).
SALIDA = Path("datos/catalogo.json")

# Contadores para el resumen final.
leidas = 0
descartadas_variante = 0
descartadas_power = 0
descartadas_repetidas = 0
etiqueta_no_final = 0
sin_habilidad = 0

# Lista donde irán las cartas ya limpias.
catalogo = []
# Conjunto con los códigos que ya hemos guardado (sirve para detectar repetidos, D24).
codigos_vistos = set()

# Repite lo siguiente para cada set.
for set_id in SETS:
    # Pide las cartas de ese set a la API.
    respuesta = requests.get(BASE + "/api/sets/" + set_id + "/", timeout=30)
    # Si el servidor responde con error, el programa se detiene con un mensaje claro.
    respuesta.raise_for_status()
    # Convierte la respuesta en una lista de diccionarios (una entrada por diccionario).
    entradas = respuesta.json()

    # Recorre todas las entradas del set, una a una.
    for entrada in entradas:
        # Suma una al contador de entradas leídas.
        leidas += 1
        # Nombre tal cual lo da la API.
        nombre = entrada["card_name"]

        # Mira si el nombre TERMINA en una etiqueta de variante (D15, opción B).
        es_variante = any(nombre.endswith("(" + etiqueta + ")") for etiqueta in ETIQUETAS_VARIANTE)
        # Si es variante, la descarta y pasa a la siguiente entrada.
        if es_variante:
            # Suma una al contador de variantes descartadas.
            descartadas_variante += 1
            # Salta al principio del bucle con la siguiente entrada.
            continue
        # Cuenta las entradas que llevan una etiqueta de variante en medio del nombre (no al final): se quedan, pero lo avisamos.
        if any("(" + etiqueta + ")" in nombre for etiqueta in ETIQUETAS_VARIANTE):
            # Suma una al contador de avisos.
            etiqueta_no_final += 1

        # Lee el power tal cual lo da la API (texto, None u otra cosa).
        power = entrada["card_power"]
        # Si el power no es None y no son solo dígitos, se descarta la entrada (D19).
        if power is not None and not power.isdigit():
            # Suma una al contador de descartadas por power.
            descartadas_power += 1
            # Salta a la siguiente entrada.
            continue

        # Lee el código de la carta.
        codigo = entrada["card_set_id"]
        # Si ya hemos guardado una carta con ese código, descarta esta (se conserva la primera, D24).
        if codigo in codigos_vistos:
            # Suma una al contador de repetidas.
            descartadas_repetidas += 1
            # Salta a la siguiente entrada.
            continue
        # Apunta el código como visto.
        codigos_vistos.add(codigo)

        # Quita del nombre los desempates con número o código (D16 y D17) y los espacios sobrantes.
        nombre_limpio = PATRON_DESEMPATE.sub("", nombre).strip()

        # Lee el coste tal cual lo da la API.
        coste = entrada["card_cost"]
        # Si hay coste, lo convierte a número entero (D18); si es None, se queda como None (null).
        if coste is not None:
            # int() falla con un error claro si el coste no es un número.
            coste = int(coste)
        # Si hay power, lo convierte a número entero (D18); si es None, se queda como None (null).
        if power is not None:
            # int() convierte el texto "5000" en el número 5000.
            power = int(power)

        # Separa el color en trozos por los espacios: "Blue Red" pasa a ["Blue", "Red"] (D20).
        colores = entrada["card_color"].split()
        # Si hay más de dos colores, el esquema (dos campos) no sirve: el programa se detiene.
        if len(colores) > 2:
            # Lanza un error que explica qué carta lo causa.
            raise ValueError("Carta con más de dos colores: " + codigo + " " + entrada["card_color"])

        # Lee el texto de la habilidad tal cual lo da la API (D23).
        habilidad = entrada["card_text"]
        # Cuenta las cartas sin texto de habilidad (None o vacío) para el resumen.
        if not habilidad:
            # Suma una al contador de cartas sin habilidad.
            sin_habilidad += 1

        # Construye la carta con los nombres de campo decididos (D10, D20, D21).
        carta = {
            "code": codigo,
            "name": nombre_limpio,
            "type": entrada["card_type"],
            "color_1": colores[0],
            "color_2": colores[1] if len(colores) == 2 else None,
            "cost": coste,
            "power": power,
            "ability": habilidad,
        }
        # Añade la carta a la lista del catálogo.
        catalogo.append(carta)

# Crea la carpeta datos/ si no existe (si ya existe, no pasa nada).
SALIDA.parent.mkdir(exist_ok=True)
# Abre el archivo de salida para escribir, en UTF-8 para conservar bien los caracteres.
with open(SALIDA, "w", encoding="utf-8") as archivo:
    # Escribe la lista como JSON legible (indent=2) y sin convertir las letras especiales en códigos.
    json.dump(catalogo, archivo, indent=2, ensure_ascii=False)

# Resumen final: cuántas entradas se han leído y qué ha pasado con cada una.
print("Entradas leídas:", leidas)
print("Descartadas por variante (D15):", descartadas_variante)
print("Descartadas por power no numérico (D19):", descartadas_power)
print("Descartadas por código repetido (D24):", descartadas_repetidas)
print("Cartas guardadas:", len(catalogo), "en", SALIDA)
# Avisos informativos: no cambian el resultado, solo lo que conviene mirar.
print("Aviso: cartas con etiqueta de variante que no está al final del nombre:", etiqueta_no_final)
print("Aviso: cartas sin texto de habilidad:", sin_habilidad)
# Lista los nombres que aún llevan algún paréntesis (los que D17 deja en el nombre).
print("Aviso: nombres que aún llevan paréntesis:")
for carta in catalogo:
    # Si el nombre contiene un paréntesis, lo muestra con su código.
    if "(" in carta["name"]:
        # Imprime el código y el nombre.
        print("  ", carta["code"], "|", carta["name"])