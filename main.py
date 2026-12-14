from graph import graph
from greedy import greedy_search
from astar import astar_search
from comparison import run_comparison
from visualization import draw_graph


print("=" * 50)
print("ROUTE FINDER")
print("=" * 50)

start = input("Enter start city: ")
goal = input("Enter destination city: ")

# Run Greedy
g_path, g_distance, g_explored = greedy_search(start, goal)

# Run A*
a_path, a_distance, a_explored = astar_search(start, goal)

print("\n----- GREEDY SEARCH -----")
print("Path:", " -> ".join(g_path))
print("Distance:", g_distance, "km")
print("Explored Cities:", g_explored)

print("\n----- A* SEARCH -----")
print("Path:", " -> ".join(a_path))
print("Distance:", a_distance, "km")
print("Explored Cities:", a_explored)

print("\n----- COMPARISON -----")
run_comparison()

# Draw Greedy route
draw_graph(
    graph,
    g_path,
    color="blue",
    title="Greedy Route"
)

# Draw A* route
draw_graph(
    graph,
    a_path,
    color="red",
    title="A* Route"
)