
import networkx as nx
import matplotlib.pyplot as plt


# Draw the graph and highlight the selected route
def draw_graph(graph, path=None, color="red", title="Route"):

    # Create an undirected graph
    G = nx.Graph()

    # Add cities and roads with their distances
    for city in graph:
        for neighbor, distance in graph[city].items():
            G.add_edge(city, neighbor, weight=distance)

    # Create the figure size
    plt.figure(figsize=(10, 8))

    # Set the positions of the cities
    pos = nx.spring_layout(G, seed=42)

    # Draw the graph with city names
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightblue",
        node_size=2500,
        font_size=8
    )

    # Get the distances between cities
    edge_labels = nx.get_edge_attributes(G, "weight")

    # Display the distances on the roads
    nx.draw_networkx_edge_labels(
        G,
        pos,
        edge_labels=edge_labels
    )

    # Highlight the selected route if it exists
    if path and len(path) > 1:
        path_edges = []

        # Create the route edges
        for i in range(len(path) - 1):
            path_edges.append((path[i], path[i + 1]))

        # Draw the route using the selected color
        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=path_edges,
            edge_color=color,
            width=4
        )

    # Add the graph title
    plt.title(title)

    # Display the graph
    plt.show()
