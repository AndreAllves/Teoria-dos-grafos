import networkx as nx

def business_graph (g: nx.MultiGraph, category = '') -> nx.Graph:
    # Casos de grafos None/vazio/category None
    if g is None or g.number_of_nodes() == 0 or category is None:
        return None
    
    # Novo grafo
    business_g = nx.Graph()
    
    # Filtra os negócios e adiciona na lista
    business = []
    for node, attrs in g.nodes(data=True):
        if attrs.get('type') == 'business':
            if category == '':
                business.append(node)
            else:
                categories = attrs.get('categories', '')
                if categories and category in categories:
                    business.append(node)
    
    # Adiciona os negócios filtrados como vértices do novo grafo
    for b in business: 
        business_g.add_node(b, **g.nodes[b])
    
    # Verifica conexões entre negócios (distância 2)
    verificar_conexoes_negocios(g, business, business_g)
    
    return business_g




def verificar_conexoes_negocios(g: nx.MultiGraph, business: list, business_g: nx.Graph):
    for i in range(len(business)):
        b1 = business[i]
        
        for j in range(i + 1, len(business)):
            b2 = business[j]
            
            # Busca os usuários que avaliaram cada negócio
            users1 = set(g.neighbors(b1))
            users2 = set(g.neighbors(b2))
            
            # Verifica se há usuários em comum
            bool = len(users1 & users2) > 0
            
            # Se há pelo menos 1 usuário em comum, conecta os negócios com uma aresta
            if bool:
                business_g.add_edge(b1, b2)