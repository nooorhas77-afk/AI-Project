import heapq
from graph import get_neighbors, get_distance, get_heuristic_table

# Greedy Best-First Search algorithm, using heuristic values for the goal city
def greedy_search(start, goal):
    heuristic = get_heuristic_table(goal)


    # Initialize frontier and visited set, then add the start city
    frontier = []
    visited = set()
    heapq.heappush(frontier, (heuristic[start], start, [start]))


   # Select the city with the lowest heuristic value and skip previously visited cities
    while frontier:
        h, current, path = heapq.heappop(frontier)

        if current in visited:
            continue

        visited.add(current)


        # Check if the goal is reached, calculate the total distance, and return the results
        if current == goal:
            total_distance = 0

            for i in range(len(path) - 1):
                total_distance += get_distance(path[i], path[i + 1])

            return path, total_distance, len(visited)


        # Add unvisited neighboring cities to the frontier based on their heuristic values
        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                heapq.heappush(frontier, (
                    heuristic[neighbor],
                    neighbor,
                    path + [neighbor]
                ))

    # Return an empty path if no route is found
    return [], 0, len(visited)


# Test the algorithm independently
if __name__ == "__main__":
    start = "Jeddah"
    goal = "Riyadh"

    path, total_distance, explored_count = greedy_search(start, goal)

    print("Algorithm: Greedy Best-First Search")
    print("Start:", start)
    print("Goal:", goal)
    print("Path:", " -> ".join(path))
    print("Total Distance:", total_distance, "km")
    print("Explored Cities:", explored_count)