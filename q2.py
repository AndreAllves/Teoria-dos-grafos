import networkx as nx

def get_business(g: nx.MultiGraph) -> dict[str, list[str]] | None:
    # Caso 1: grafo inexistente ou vazio
    if g is None or g.number_of_nodes() == 0:
        return None

    resultado = {}

    for node, attrs in g.nodes(data=True):

        # Ignorar nós sem tipo ou cujo tipo != 'business'
        if attrs.get("type") != "business":
            continue

        # Cidade obrigatória
        cidade = attrs.get("city")
        if cidade is None:
            continue

        # Adiciona cidade no dicionário se ainda não existir
        if cidade not in resultado:
            resultado[cidade] = []

        # Inserir o ID do nó (node), não o label
        resultado[cidade].append(node)

    return resultado