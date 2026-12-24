
import networkx as nx
import graph_generator


def test_graph_generation():
    G, start, nodes = graph_generator.generate(True, "medium")

    assert isinstance(G, nx.Graph)
    assert len(nodes) >= 5
    assert len(nodes) <= 16
    assert len(G.nodes) == len(nodes)


def test_node_names():
    G, start, nodes = graph_generator.generate(True, "low")

    assert start == "N0"
    assert set(nodes) == set(G.nodes)

    for node in nodes:
        assert node.startswith("N")


def test_edge_weights():
    G, start, nodes = graph_generator.generate(True, "medium")

    for u, v, data in G.edges(data=True):
        assert "weight" in data
        assert 1 <= data["weight"] <= 10


#checks connected graphs
def test_connected_graph():
    G, start, nodes = graph_generator.generate(True, "low")

    assert nx.is_connected(G)


#checks disconnected graphs
def test_disconnected_graph(monkeypatch):
    # Force n = 8, which creates two separate groups
    monkeypatch.setattr(graph_generator.random, "randint", lambda a, b: 8)

    G, start, nodes = graph_generator.generate(False, "medium")

    assert nx.number_connected_components(G) == 2


#checks if my p variable works
def test_density_effect(monkeypatch):
    # Fix graph size at 8 nodes
    monkeypatch.setattr(graph_generator.random, "randint", lambda a, b: 8)

    # Prevent random extra edges
    monkeypatch.setattr(graph_generator.random, "random", lambda: 1)

    G_low, _, _ = graph_generator.generate(True, "low")

    # Force all possible extra edges
    monkeypatch.setattr(graph_generator.random, "random", lambda: 0)

    G_high, _, _ = graph_generator.generate(True, "high")

    assert G_high.number_of_edges() > G_low.number_of_edges()
