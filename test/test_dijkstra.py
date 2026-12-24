
import networkx as nx
from dijkstra import do_dijkstra


def test_simple_graph():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A1", "A2", 4),
        ("A1", "A3", 2),
        ("A3", "A2", 1),
        ("A2", "A4", 5),
        ("A3", "A4", 8)
    ])

    total_nodes = list(G.nodes)

    visitation_path, distances, path = do_dijkstra(G, "A1", total_nodes)

    assert distances == {
        "A1": 0,
        "A2": 3,
        "A3": 2,
        "A4": 8
    }

    assert path == ["A1", "A3", "A2", "A4"]


def test_single_node():
    G = nx.Graph()
    G.add_node("A1")

    visitation_path, distances, path = do_dijkstra(G, "A1", list(G.nodes))

    assert distances == {"A1": 0}
    assert path == ["A1"]


def test_disconnected_graph():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A1", "A2", 3),
        ("A3", "A4", 5)
    ])

    visitation_path, distances, path = do_dijkstra(G, "A1", list(G.nodes))

    assert distances["A1"] == 0
    assert distances["A2"] == 3
    assert distances["A3"] == float("inf")
    assert distances["A4"] == float("inf")

    assert path == ["A1", "A2"]


def test_indirect_shortest_path():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A1", "A2", 10),
        ("A1", "A3", 2),
        ("A3", "A2", 3)
    ])

    visitation_path, distances, path = do_dijkstra(G, "A1", list(G.nodes))

    assert distances["A2"] == 5
    assert path == ["A1", "A3", "A2"]


def test_tie_breaking():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A1", "A2", 1),
        ("A1", "A3", 1)
    ])

    visitation_path, distances, path = do_dijkstra(G, "A1", list(G.nodes))

    assert distances["A2"] == 1
    assert distances["A3"] == 1

    # A2 is visited before A3 due to tie-breaking
    assert path == ["A1", "A3"]


def test_zero_weight_edges():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A1", "A2", 0),
        ("A2", "A3", 2),
        ("A1", "A3", 5)
    ])

    visitation_path, distances, path = do_dijkstra(G, "A1", list(G.nodes))

    assert distances["A2"] == 0
    assert distances["A3"] == 2
    assert path == ["A1", "A2", "A3"]


def test_different_starting_node():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A1", "A2", 4),
        ("A2", "A3", 1),
        ("A1", "A3", 10)
    ])

    visitation_path, distances, path = do_dijkstra(G, "A3", list(G.nodes))

    assert distances["A3"] == 0
    assert distances["A2"] == 1
    assert distances["A1"] == 5
    assert path == ["A3", "A2", "A1"]


def test_multiple_shortest_paths():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("A1", "A2", 1),
        ("A1", "A3", 1),
        ("A2", "A4", 2),
        ("A3", "A4", 2)
    ])

    visitation_path, distances, path = do_dijkstra(G, "A1", list(G.nodes))

    assert distances["A4"] == 3
    assert path == ["A1", "A3", "A4"]

def test_lexicographical_tie_breaking():
    G = nx.Graph()
    G.add_weighted_edges_from([
        ("K", "Z", 3),
        ("K", "A", 3),
        ("Z", "M", 2),
        ("A", "M", 2)
    ])

    visitation_path, distances, path = do_dijkstra(G, "K", list(G.nodes))

    assert distances == {
        "K": 0,
        "Z": 3,
        "A": 3,
        "M": 5
    }

def test_visitation_path():

    G = nx.Graph()

    G.add_weighted_edges_from([
    ("N1", "N2", 10),
    ("N1", "N3", 2),
    ("N3", "N2", 3),
    ("N2", "N4", 2),
    ("N3", "N4", 10),
    ("N4", "N5", 1),
    ("N3", "N5", 12)
    ])

    start = "N1"
    total_nodes = list(G.nodes())

    visitation_path, distances, path = do_dijkstra(G, start, total_nodes)

    expected = ["N1", "N3", "N2", "N4", "N5"]

    assert visitation_path == expected