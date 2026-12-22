from langgraph.graph import StateGraph, START, END  # StateGraph: constructor del grafo; START/END: nodos de entrada y salida
from estado import ChatState
from nodos import classify
from nodos import validate


builder = StateGraph(ChatState)
builder.add_node("validate", validate)
builder.add_node("classify", classify)
builder.add_edge(START, "validate")
builder.add_edge("validate", "classify")
builder.add_edge("classify", END)
graph = builder.compile()
estado = {"message":"how much does Luffy cost?"}


if __name__ == "__main__":
    resultado = graph.invoke(estado)
    print(resultado)
    