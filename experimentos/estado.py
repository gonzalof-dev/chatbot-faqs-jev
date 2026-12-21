# Importa BaseModel, la clase de Pydantic de la que heredan todos los modelos.
from pydantic import BaseModel


# Declara el estado del grafo: un modelo con los campos que viajarán por los nodos.
class ChatState(BaseModel):
    # La pregunta del usuario: es obligatorio, porque sin ella no hay nada que procesar.
    message: str
    # Resultado de Validar: True o False; empieza en None porque aún no se ha ejecutado.
    valid: bool | None = None
    # El dato que se pide (cost, power...), lo escribirá Clasificar; empieza vacío.
    field: str | None = None
    # La probabilidad que da JEV para ese dato, entre 0 y 1; empieza vacía.
    probability: float | None = None
    # La decisión de Política (responder, aclarar o rechazar); empieza vacía.
    action: str | None = None
    # El texto final que se devuelve al usuario, lo escribirá Responder; empieza vacío.
    answer: str | None = None

# Este bloque solo se ejecuta si lanzas este archivo directamente, no si otro archivo lo importa.
if __name__ == "__main__":
    # Crea un estado inicial solo con el mensaje; el resto de campos se queda en None.
    state = ChatState(message="how much does Luffy cost?")
    # Imprime el estado tal cual.
    print(state)
    # Imprime el mismo estado convertido en un diccionario.
    print(state.model_dump())
    # Probando validate
    print(validate(state))