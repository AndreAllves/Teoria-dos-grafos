import networkx as nx

import networkx as nx

def intergraph_users(g1, g2):
    if g1 is None or g2 is None:
        return None
    if len(g1.nodes) == 0 or len(g2.nodes) == 0:
        return None
    
    G = nx.Graph()

    users_g1 = {u for u in g1.nodes if g1.nodes[u].get("type") == "user"}
    users_g2 = {u for u in g2.nodes if g2.nodes[u].get("type") == "user"}

    common_users = users_g1 & users_g2

    if not common_users:
        return G  

    for u in common_users:
        G.add_node(u, **g1.nodes[u])

    for u in common_users:
    
        for v in g1.neighbors(u):
            if g1.nodes[v].get("type") == "business":
                if not G.has_node(v):
                    G.add_node(v, **g1.nodes[v])
                G.add_edge(u, v)

        for v in g2.neighbors(u):
            if g2.nodes[v].get("type") == "business":
                if not G.has_node(v):
                    G.add_node(v, **g2.nodes[v])
                G.add_edge(u, v)

    return G