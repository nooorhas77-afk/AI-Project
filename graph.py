import math

# Saudi cities and approximate road distances (km)

graph = {
    "Riyadh": {
        "Dammam": 410,
        "Buraidah": 350,
        "Taif": 780,
        "Abha": 950
    },
    "Jeddah": {
        "Makkah": 85,
        "Madinah": 420
    },
    "Makkah": {
        "Jeddah": 85,
        "Taif": 90
    },
    "Madinah": {
        "Jeddah": 420,
        "Buraidah": 520,
        "Taif": 450
    },
    "Taif": {
        "Makkah": 90,
        "Madinah": 450,
        "Riyadh": 780,
        "Al Baha": 220
    },
    "Al Baha": {
        "Taif": 220,
        "Abha": 330
    },
    "Abha": {
        "Al Baha": 330,
        "Riyadh": 950,
        "Jazan": 200
    },
    "Jazan": {
        "Abha": 200
    },
    "Dammam": {
        "Riyadh": 410
    },
    "Buraidah": {
        "Riyadh": 350,
        "Madinah": 520
    }
}

# Geographic coordinates (latitude, longitude)
coordinates = {
    "Riyadh": (24.7136, 46.6753),
    "Jeddah": (21.4858, 39.1925),
    "Makkah": (21.3891, 39.8579),
    "Madinah": (24.5247, 39.5692),
    "Taif": (21.2703, 40.4158),
    "Al Baha": (20.0129, 41.4677),
    "Abha": (18.2164, 42.5053),
    "Jazan": (16.8892, 42.5511),
    "Dammam": (26.4207, 50.0888),
    "Buraidah": (26.3592, 43.9818)
}


# Calculate straight-line distance between two cities
def heuristic(city, goal):
    lat1, lon1 = coordinates[city]
    lat2, lon2 = coordinates[goal]

    lat1, lon1 = math.radians(lat1), math.radians(lon1)
    lat2, lon2 = math.radians(lat2), math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2)**2 + \
        math.cos(lat1) * math.cos(lat2) * \
        math.sin(dlon / 2)**2

    c = 2 * math.asin(math.sqrt(a))

    return 6371 * c


# Get neighboring cities
def get_neighbors(city):
    return list(graph[city].keys())


# Get road distance between two connected cities
def get_distance(city1, city2):
    return graph[city1][city2]


# Generate heuristic table for the selected goal
def get_heuristic_table(goal):
    return {
        city: heuristic(city, goal)
        for city in graph
    }

# Test the graph
if __name__ == "__main__":
    print("Number of cities:", len(graph))
    print("Riyadh neighbors:", graph["Riyadh"])
    print("Riyadh to Dammam:", graph["Riyadh"]["Dammam"])
    print("Heuristic Jeddah to Riyadh:",
          round(heuristic("Jeddah", "Riyadh"), 2))

    print("Heuristic Riyadh to Riyadh:",
          heuristic("Riyadh", "Riyadh"))

    print("\nNeighbors of Makkah:")
    print(get_neighbors("Makkah"))

    print("\nDistance from Makkah to Taif:")
    print(get_distance("Makkah", "Taif"))

    print("\nHeuristic Table (Goal: Riyadh)")
    for city, distance in get_heuristic_table("Riyadh").items():
        print(city, ":", round(distance, 2), "km")

    print("\nChecking road distances:")
    for city in graph:
        for neighbor, distance in graph[city].items():
            if distance < heuristic(city, neighbor):
                print("Invalid distance:", city, neighbor)

    print("Check completed.")
    for city in graph:
        for neighbor, distance in graph[city].items():
            assert graph[neighbor].get(city) == distance

    print("All road connections are valid.")