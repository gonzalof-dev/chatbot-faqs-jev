# Importa ChatState del archivo estado.py, que está en la misma carpeta.
from estado import ChatState

# Función que será el nodo Validar: recibe el estado y devuelve un diccionario de cambios.
def validate(state: ChatState) -> dict:
    if state.message.strip() != "":
        return {'valid': True}
    else:
        return {'valid': False}

# Probando validate
if __name__ == "__main__":
    state = ChatState(message="how much does Luffy cost?")
    print(validate(state))
    secstate = ChatState(message="")
    print(validate(secstate))