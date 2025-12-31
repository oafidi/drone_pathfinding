def node_with_minimal_distance(unvisited_nodes, shortest_paths):
    minimal_node = unvisited_nodes[0]
    minimal_distance = shortest_paths[minimal_node][0]

    for node in unvisited_nodes:
        if (shortest_paths[node][0] < minimal_distance):
            minimal_distance = shortest_paths[node][0]
            minimal_node = node
    return (minimal_node)

def dijkstra_algo(graph_adj, src, destination):
    shortest_paths = {}
    unvisited_nodes = list(graph_adj.keys())

    for node in list(graph_adj.keys()):
        if node == src:
            shortest_paths[node] = [0, None]
        else :
            shortest_paths[node] = [float('inf'), None]
    
    current_node = src
    while (True):
        for adj_node in graph_adj[current_node]["connections"]:
            if (adj_node[0] in unvisited_nodes):
                distance = float(shortest_paths[current_node][0]) + float(adj_node[1])
                if (shortest_paths[adj_node[0]][0] > distance):
                    shortest_paths[adj_node[0]][0] = distance
                    shortest_paths[adj_node[0]][1] = current_node
        unvisited_nodes.remove(current_node)
        if (len(unvisited_nodes) == 0):
            break
        current_node = node_with_minimal_distance(unvisited_nodes, shortest_paths)
    
    previous_node = destination
    short_path = []
    while (previous_node != src):
        short_path.append(previous_node)
        previous_node = shortest_paths[previous_node][1]
    short_path.append(src)
    short_path.reverse()
    return (short_path)
