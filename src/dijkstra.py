import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import json



def do_dijkstra_main(G, start, total_nodes):
    distances = {node: float('inf') for node in G.nodes}
    distances[start] = 0

    visited = [start]
    unvisited = [x for x in total_nodes if x not in visited]

    predecessor = {node: None for node in G.nodes()}
    visitation_path = [start]

    #functions
    def identify_neighbours(current_node):
        neighbours = list(G.neighbors(current_node))
        neighbour_info = {}

        for neighbour in neighbours:
            neighbour_info[neighbour] = (G[current_node][neighbour]['weight'])

        return neighbour_info

    def identify_unvisited():
        node_info = {}
        for node in unvisited:
            node_info[node] = distances[node]

        return node_info

    def update_distances(current_node):
        _dict = identify_neighbours(current_node)
        for neighbour in _dict:
            if neighbour in visited:
                pass
            else:
                if (_dict[neighbour]+distances[current_node])<distances[neighbour]:
                    distances[neighbour] = _dict[neighbour] + distances[current_node]
                    predecessor[neighbour] = current_node

    def choosing():
        _dict = identify_unvisited()
        next_node_weight = float('inf')
        next_node = None

        if all(value == float('inf') for value in _dict.values()):
            return None

        for neighbour in _dict:
            if neighbour in visited:
                pass
            else:
                if (_dict[neighbour])<next_node_weight:
                    next_node_weight = _dict[neighbour]
                    next_node = neighbour
                elif (_dict[neighbour])==next_node_weight:
                    if next_node is None or neighbour < next_node:
                        next_node_weight = _dict[neighbour]
                        next_node = neighbour
                    else:
                        pass

        visitation_path.append(next_node)
        return next_node

    def path_reconstruction(start,end):
        path = [end]
        node_in_loop = end
        while start not in path:
            path.append(predecessor[node_in_loop])
            node_in_loop = predecessor[node_in_loop]
        path.reverse()
        return path

    #main execution
    c=1
    current_node_loop = start
    end = start

    while c!=0:
        if unvisited==[]:
            c=0
            break
        update_distances(current_node_loop)
        current_node_loop = choosing()
        if current_node_loop==None:
            c=1
            break
        else:
            visited.append(current_node_loop)
            unvisited.remove(current_node_loop)
            end = current_node_loop


    return visitation_path, distances, path_reconstruction(start, end)

def to_json_safe(distances):
    """Turn float inf into the string "inf" (what the prompt asks for)."""
    return {node: ("inf" if d == float("inf") else d) for node, d in distances.items()}


def do_dijkstra(G, start, total_nodes):
    visitation, distances, path = do_dijkstra_main(G, start, total_nodes)
    return visitation, to_json_safe(distances), path
