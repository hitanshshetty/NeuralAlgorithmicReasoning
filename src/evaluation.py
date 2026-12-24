import networkx as nx
import dijkstra


#primary metric
def overall_accuracy(G, llmdata, start):
    visitation_path, dijkstra_distances, dijkstra_path = dijkstra.do_dijkstra(G, start, list(G.nodes))
    if set(llmdata["distances"].keys()) != set(G.nodes):
        raise ValueError("Parsing error: Distance dictionary does not match graph nodes")
    correct = 0

    if dijkstra_path==(llmdata["final_path"]) and visitation_path == llmdata["visitation_order"]:
        for i in dijkstra_distances:
            if dijkstra_distances[i]==(llmdata["distances"])[i]:
                correct+=1

    if correct==len(dijkstra_distances):
        return 1
    else:
        return 0

#secondary metrics
def distance_accuracy(G, llmdata, start):
    visitation_path, dijkstra_distances, dijkstra_path = dijkstra.do_dijkstra(G, start, list(G.nodes))
    if set(llmdata["distances"].keys()) != set(G.nodes):
        raise ValueError("Parsing error: Distance dictionary does not match graph nodes")
    correct = 0
    total = len(list(G.nodes))

    for i in dijkstra_distances:
        if dijkstra_distances[i]==(llmdata["distances"])[i]:
            correct+=1

    return correct/total

def final_path_accuracy(G, llmdata, start):
    visitation_path, dijkstra_distances, dijkstra_path = dijkstra.do_dijkstra(G, start, list(G.nodes))
    if set(llmdata["distances"].keys()) != set(G.nodes):
        raise ValueError("Parsing error: Distance dictionary does not match graph nodes")
    if llmdata["final_path"]==dijkstra_path:
        return 1
    else:
        return 0

def visitation_order_accuracy(G, llmdata, start):
    visitation_path, dijkstra_distances, dijkstra_path = dijkstra.do_dijkstra(G, start, list(G.nodes))
    if set(llmdata["distances"].keys()) != set(G.nodes):
        raise ValueError("Parsing error: Distance dictionary does not match graph nodes")
    if llmdata["visitation_order"]==visitation_path:
        return 1
    else:
        return 0