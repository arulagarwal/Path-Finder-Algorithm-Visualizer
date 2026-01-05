def get_adjacency_list(G):
    return {
        u: [(v, min(data['length'] for data in G[u][v].values())) for v in G[u]]
        for u in G.nodes
    }

def get_positions(G):
    return {node: (data['x'], data['y']) for node, data in G.nodes(data=True)}