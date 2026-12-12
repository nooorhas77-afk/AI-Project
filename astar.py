import heapq
from graph import get_neighbors, get_distance, heuristic
# A* Search Algorithm
def astar_search(start, goal):

    frontier = []
    best_g = {start: 0}
    visited = set()

    initial_h = heuristic(start, goal)

    heapq.heappush(
        frontier, (initial_h, 0, start, [start])
    )

    while frontier:

        f_score, g_score, current, path = heapq.heappop(frontier)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            return path, g_score, len(visited)

        for neighbor in get_neighbors(current):

            if neighbor in visited:
                continue

            tentative_g = g_score + get_distance(current, neighbor)

            if neighbor not in best_g or tentative_g < best_g[neighbor]:

                best_g[neighbor] = tentative_g

                f_neighbor = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(
                    frontier,
                    (f_neighbor, tentative_g, neighbor, path + [neighbor])
                )

    return [], 0, len(visited)

# Test A* independently
if __name__ == "__main__":

    test_cases = [
        ("Jeddah", "Riyadh"),
        ("Al Baha", "Dammam"),
        ("Makkah", "Buraidah")
    ]

    for start, goal in test_cases:

        path, total_distance, explored_count = astar_search(start, goal)

        print("Algorithm: A* Search")
        print("Start:", start)
        print("Goal:", goal)
        print("Path:", " -> ".join(path))
        print("Total Distance:", total_distance, "km")
        print("Explored Cities:", explored_count)
        print("-" * 40)
