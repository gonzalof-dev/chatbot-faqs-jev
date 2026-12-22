# Simula a JEV: recibe el mensaje y devuelve (dato detectado, probabilidad).
def fake_jev(message: str) -> tuple[str | None, float]:
    pool = ["cost", "power", "ability", "color", "type"]
    words_message = message.strip("?¿!¡.,").lower().split()
    for i in words_message:
        if i in pool:
            return (i, 1)
        else:
            continue
    return (None, 1)

if __name__ == "__main__":
    print(fake_jev("yellow Luffy cost"))
    print(fake_jev("hello there"))