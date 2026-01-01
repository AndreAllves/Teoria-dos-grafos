import networkx as nx

# A função gera um multigrafo a partir dos vértices(usuários) que revisaram um mesmo negócio, 
# onde os dois vértices são adjacentes quando revisaram o mesmo negócio.
def co_reviewers(g: nx.Graph | None) -> nx.MultiGraph | None:
    if g is None: return None
    if g.order() == 0: return None

    g_dest = nx.MultiGraph()

    # Para cada vértice do tipo business, pega seus vizinhos e adiciona em um multigrafo 
    for node in g.nodes:
        if g.nodes[node]['type'] == 'business':
            reviewers = []
            [reviewers.append(n) for n in g.neighbors(node)]
            g_dest.add_nodes_from(reviewers)
            conect_users(g, g_dest, reviewers, node)

    return g_dest

# Função auxiliar que conecta usuarios que revisaram um mesmo negócio, por arestas com id referente
# ao negócio revisado em comum
def conect_users(g_source: nx.Graph, g_dest: nx.MultiGraph, reviewers: list, node: str):
    for i in range(len(reviewers)):
        for j in range(i + 1, len(reviewers)):
            g_dest.add_edge(reviewers[i], reviewers[j], business=g_source.nodes[node]['business_id'])