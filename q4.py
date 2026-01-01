import networkx as nx

def find_business(g: nx.MultiGraph, uid: str) -> list[str]:
  
    if g is None or uid is None:
        return None

    if uid not in g:
        return []

    user_businesses = {
        v for v in g.neighbors(uid)
        if g.nodes[v].get("type") == "business"
    }

    co_reviewers = set()
    for b in user_businesses:
        for u in g.neighbors(b):
            if g.nodes[u].get("type") == "user" and u != uid:
                co_reviewers.add(u)

    candidate_businesses = set()
    for u in co_reviewers:
        for b in g.neighbors(u):
            if g.nodes[b].get("type") == "business":
                candidate_businesses.add(b)
                
    result = candidate_businesses - user_businesses

    return list(result)