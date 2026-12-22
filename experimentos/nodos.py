# Importa ChatState del archivo estado.py, que está en la misma carpeta.
from estado import ChatState
from jev_falso import fake_jev

# Función que será el nodo Validar: recibe el estado y devuelve un diccionario de cambios.
def validate(state: ChatState) -> dict:
    if state.message.strip() != "":
        return {'valid': True}
    else:
        return {'valid': False}

# Función que será el nodo Clasificar: recibe el estado y devuelve un diccionario de cambios.
def classify(state: ChatState) -> dict:
    field, probability = fake_jev(state.message)
    return {"field": field, "probability": probability}

# Probando validate
if __name__ == "__main__":
    state = ChatState(message="how much does Luffy cost?")
    print(validate(state))
    secstate = ChatState(message="")
    print(validate(secstate))
    print(classify(state))