
from graph import graph, get_distance
from greedy import greedy_search
from astar import astar_search


# Test cases
TEST_CASES = [
    ("Jeddah", "Riyadh"),
    ("Al Baha", "Dammam"),
    ("Makkah", "Buraidah"),
    ("Riyadh", "Riyadh")
]


# Check if the returned path is valid
def validate_path(path, start, goal):

    if not path:
        return False

    if path[0] != start or path[-1] != goal:
        return False

    for city1, city2 in zip(path, path[1:]):
        if city2 not in graph.get(city1, {}):
            return False

    return True


# Calculate the actual distance of a path
def calculate_path_distance(path):

    total_distance = 0

    for city1, city2 in zip(path, path[1:]):
        total_distance += get_distance(city1, city2)

    return total_distance


# Compare total distances
def get_distance_winner(greedy_distance, astar_distance):

    if greedy_distance < astar_distance:
        return "Greedy"

    elif astar_distance < greedy_distance:
        return "A*"

    else:
        return "Tie"


# Compare explored cities
def get_exploration_winner(greedy_count, astar_count):

    if greedy_count < astar_count:
        return "Greedy"

    elif astar_count < greedy_count:
        return "A*"

    else:
        return "Tie"


# Run all test cases
def run_comparison():

    results = []

    print("=" * 75)
    print("GREEDY vs A* - TESTING AND COMPARISON")
    print("=" * 75)

    for test_number, (start, goal) in enumerate(TEST_CASES, 1):

        print(f"\nTest Case {test_number}: {start} -> {goal}")
        print("-" * 75)

        # Run Greedy
        greedy_path, greedy_distance, greedy_explored = greedy_search(start, goal)

        # Run A*
        astar_path, astar_distance, astar_explored = astar_search(start, goal)

        # Validate paths
        greedy_valid = validate_path(greedy_path, start, goal)
        astar_valid = validate_path(astar_path, start, goal)

        # Recalculate distances
        greedy_checked = (
            calculate_path_distance(greedy_path)
            if greedy_valid else 0
        )

        astar_checked = (
            calculate_path_distance(astar_path)
            if astar_valid else 0
        )

        # Verify returned distances
        greedy_distance_ok = (
            greedy_valid and greedy_distance == greedy_checked
        )

        astar_distance_ok = (
            astar_valid and astar_distance == astar_checked
        )

        # Display Greedy results
        print("\nGreedy Results:")
        print("Path:", " -> ".join(greedy_path) if greedy_path else "No path")
        print("Total Distance:", greedy_distance, "km")
        print("Explored Cities:", greedy_explored)
        print("Valid Path:", greedy_valid)
        print("Distance Verified:", greedy_distance_ok)

        # Display A* results
        print("\nA* Results:")
        print("Path:", " -> ".join(astar_path) if astar_path else "No path")
        print("Total Distance:", astar_distance, "km")
        print("Explored Cities:", astar_explored)
        print("Valid Path:", astar_valid)
        print("Distance Verified:", astar_distance_ok)

        # Compare results
        distance_winner = get_distance_winner(
            greedy_checked, astar_checked
        )

        exploration_winner = get_exploration_winner(
            greedy_explored, astar_explored
        )

        results.append({
            "test": f"{start} -> {goal}",
            "greedy_distance": greedy_checked,
            "astar_distance": astar_checked,
            "greedy_explored": greedy_explored,
            "astar_explored": astar_explored,
            "greedy_valid": greedy_valid,
            "astar_valid": astar_valid,
            "distance_winner": distance_winner,
            "exploration_winner": exploration_winner
        })

    # Print comparison table
    print("\n" + "=" * 100)
    print("FINAL COMPARISON TABLE")
    print("=" * 100)

    print(
        f"{'Test Case':<27}"
        f"{'Greedy km':>12}"
        f"{'A* km':>10}"
        f"{'Greedy Explored':>17}"
        f"{'A* Explored':>13}"
        f"{'Winner':>12}"
    )

    print("-" * 100)

    for result in results:

        print(
            f"{result['test']:<27}"
            f"{result['greedy_distance']:>12}"
            f"{result['astar_distance']:>10}"
            f"{result['greedy_explored']:>17}"
            f"{result['astar_explored']:>13}"
            f"{result['distance_winner']:>12}"
        )

    # Final analysis
    print("\nSUMMARY")

    all_valid = all(
        r["greedy_valid"] and r["astar_valid"]
        for r in results
    )

    print("All paths are valid:", all_valid)

    greedy_wins = sum(
        r["distance_winner"] == "Greedy" for r in results
    )

    astar_wins = sum(
        r["distance_winner"] == "A*" for r in results
    )

    ties = sum(
        r["distance_winner"] == "Tie" for r in results
    )

    print("Greedy shorter routes:", greedy_wins)
    print("A* shorter routes:", astar_wins)
    print("Equal routes:", ties)

    print("\nFewer explored cities does not always mean a shorter route.")

    return results


# Main execution
if __name__ == "__main__":
    run_comparison()
