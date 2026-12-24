import networkx as nx

def edge_in_text(G):
    nodes = list(G.nodes())
    text = "Nodes: " + ", ".join(nodes) + "\n"
    text+='\n'
    for u, v, data in G.edges(data=True):
        text+=f"Edges:- {u}----{v}: weight is {data['weight']}\n"

    return text

def prompt_to_zero_shot(G, start):
    if start not in G:
        raise ValueError("Starting node does not exist in graph")

    prompt = f"Your job is to execute Dijkstra's algorithm.\n"
    prompt+=f"Return: \n1. Shortest distance of each node from starting node (write the string \"inf\" if node is unreachable from starting node) \n"
    prompt+=f"2. Return the path of shortest distance from starting node to the last visited node that is reachable. When two or more unvisited nodes have equal tentative distances, visit the lexicographically smallest node first. Apply this rule consistently throughout the algorithm. \n"
    prompt += """
    Return your answer in valid JSON with exactly these keys:

    {
        "visitation_order": [],
        "distances": {},
        "final_path": []
    }

    Requirements:
    - visitation_order: List of nodes in the order they are visited by Dijkstra's algorithm. It should contain only reachable nodes
    - distances: Map every node to its shortest distance from the starting node. Use the string \"inf\" for unreachable nodes. Include all nodes, reachable and unreachable.
    - final_path: The shortest path from the starting node to the final node in visitation_order.
    - If the starting node is the only reachable node, final_path should contain only the starting node.
    - Do not include explanations, comments, or Markdown code fences.
    - At each step, select the unvisited reachable node with the smallest tentative distance.
    - Update the tentative distances of its unvisited neighbours.
    - Stop when no unvisited reachable nodes remain.
    - Initialize the starting node's distance to 0 and all other nodes' distances to infinity.
    - A node must only appear in visitation_order if it is reachable from the starting node.
    - Never visit a node whose tentative distance is infinity.
    - Only update a neighbour's tentative distance if the newly calculated distance is strictly smaller than its current tentative distance.
    """

    prompt += f"\nYou are given an undirected non-negative weighted graph: \n{edge_in_text(G)} \nStart: {start}"

    return prompt

def prompt_to_few_shot(G, start):
    if start not in G:
        raise ValueError("Starting node does not exist in graph")

    prompt = f"Your job is to execute Dijkstra's algorithm.\n"
    prompt+=f"Return: \n1. Shortest distance of each node from starting node (write the string \"inf\" if node is unreachable from starting node) \n"
    prompt+=f"2. Return the path of shortest distance from starting node to the last visited node that is reachable. When two or more unvisited nodes have equal tentative distances, visit the lexicographically smallest node first. Apply this rule consistently throughout the algorithm. \n"
    prompt += """
    Return your answer in valid JSON with exactly these keys:

    {
        "visitation_order": [],
        "distances": {},
        "final_path": []
    }

    Requirements:
    - visitation_order: List of nodes in the order they are visited by Dijkstra's algorithm. It should contain only reachable nodes
    - distances: Map every node to its shortest distance from the starting node. Use the string \"inf\" for unreachable nodes. Include all nodes, reachable and unreachable.
    - final_path: The shortest path from the starting node to the final node in visitation_order.
    - If the starting node is the only reachable node, final_path should contain only the starting node.
    - Do not include explanations, comments, or Markdown code fences.
    - At each step, select the unvisited reachable node with the smallest tentative distance.
    - Update the tentative distances of its unvisited neighbours.
    - Stop when no unvisited reachable nodes remain.
    - Initialize the starting node's distance to 0 and all other nodes' distances to infinity.
    - A node must only appear in visitation_order if it is reachable from the starting node.
    - Never visit a node whose tentative distance is infinity.
    - Only update a neighbour's tentative distance if the newly calculated distance is strictly smaller than its current tentative distance.


    Example 1:
    Nodes: N1, N2, N3, N4

    Edges:
    N1 -- N2 (weight: 2)
    N1 -- N3 (weight: 5)
    N2 -- N3 (weight: 1)
    N3 -- N4 (weight: 3)
    N2 -- N4 (weight: 8)

    Start: N1

    Output 1:
    {
    "visitation_order": ["N1", "N2", "N3", "N4"],
    "distances": {
        "N1": 0,
        "N2": 2,
        "N3": 3,
        "N4": 6
    },
    "final_path": ["N1", "N2", "N3", "N4"]
    }

    Example 2:
    Nodes: N1, N2, N3, N4, N5

    Edges:
    N1 -- N2 (weight: 10)
    N1 -- N3 (weight: 2)
    N3 -- N2 (weight: 3)
    N2 -- N4 (weight: 2)
    N3 -- N4 (weight: 10)
    N4 -- N5 (weight: 1)
    N3 -- N5 (weight: 12)

    Start: N1

    Output 2:
    {
    "visitation_order": ["N1", "N3", "N2", "N4", "N5"],
    "distances": {
        "N1": 0,
        "N2": 5,
        "N3": 2,
        "N4": 7,
        "N5": 8
    },
    "final_path": ["N1", "N3", "N2", "N4", "N5"]
    }

    Example 3:
    Nodes: N1, N2, N3, N4, N5, N6

    Edges:
    N1 -- N2 (weight: 3)
    N1 -- N3 (weight: 3)
    N2 -- N4 (weight: 2)
    N3 -- N4 (weight: 1)
    N2 -- N5 (weight: 5)
    N3 -- N5 (weight: 4)
    N4 -- N6 (weight: 2)
    N5 -- N6 (weight: 3)

    Start: N1

    Output 3:
    {
    "visitation_order": ["N1", "N2", "N3", "N4", "N6", "N5"],
    "distances": {
        "N1": 0,
        "N2": 3,
        "N3": 3,
        "N4": 4,
        "N5": 7,
        "N6": 6
    },
    "final_path": ["N1", "N3", "N5"]
    }
    """

    prompt += f"\nYou are given an undirected non-negative weighted graph: \n{edge_in_text(G)} \nStart: {start}"

    return prompt

