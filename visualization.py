import networkx as nx
import matplotlib.pyplot as plt


def draw_graph(graph, path=None, color="red", title="Route"):
    G = nx.Graph()

    for city in graph:
        for neighbor, distance in graph[city].items():
            G.add_edge(city, neighbor, weight=distance)

    plt.figure(figsize=(10, 8))

    pos = nx.spring_layout(G, seed=42)

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=2500,
        font_size=8
    )

    edge_labels = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels
    )

    if path and len(path) > 1:
        path_edges = []

        for i in range(len(path) - 1):
            path_edges.append((path[i], path[i + 1]))

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=path_edges,
            edge_color=color,
            width=4
        )

    plt.title(title)
    plt.show()
    