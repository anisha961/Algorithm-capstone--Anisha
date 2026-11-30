import time
import random
import heapq

# ==========================================
# PHASE 1: DATA STRUCTURES & SAMPLE DATASET
# ==========================================

# Parcel format: (parcel_id, destination, weight_kg, priority_value, deadline_hrs)
sample_parcels = [
    ("P101", "Sector_14", 4, 50, 2),
    ("P102", "Cyber_Hub", 3, 40, 1),
    ("P103", "Sohna_Road", 6, 70, 4),
    ("P104", "MG_Road", 2, 30, 1),
    ("P105", "Golf_Course", 5, 65, 3),
    ("P106", "Cyber_Hub", 4, 45, 2),
]

# Weighted undirected graph representing city delivery points (distances in km)
city_graph = {
    "Hub": {"Sector_14": 4, "MG_Road": 6},
    "Sector_14": {"Hub": 4, "MG_Road": 3, "Cyber_Hub": 5},
    "MG_Road": {"Hub": 6, "Sector_14": 3, "Cyber_Hub": 2, "Sohna_Road": 7},
    "Cyber_Hub": {"Sector_14": 5, "MG_Road": 2, "Golf_Course": 4},
    "Golf_Course": {"Cyber_Hub": 4, "Sohna_Road": 3},
    "Sohna_Road": {"MG_Road": 7, "Golf_Course": 3},
}


# ==========================================
# PHASE 2: SORTING & 0/1 KNAPSACK (DP)
# ==========================================


def merge_sort_parcels(parcels):
    """Sorts parcels by earliest deadline first, then highest priority value."""
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])

    return merge(left, right)


def merge(left, right):
    sorted_list = []
    i = j = 0

    while i < len(left) and j < len(right):
        # Compare deadline (index 4) first; if tied, pick higher value (index 3)
        if (left[i][4] < right[j][4]) or (
            left[i][4] == right[j][4] and left[i][3] >= right[j][3]
        ):
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list


def knapsack_packing(parcels, max_capacity, print_table=False):
    """Uses Dynamic Programming (0/1 Knapsack) to select optimal parcels

    within the vehicle's weight limit.
    """
    n = len(parcels)
    # dp[i][w] stores max priority value using first i parcels with capacity w
    dp = [[0 for _ in range(max_capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        p_id, dest, weight, value, deadline = parcels[i - 1]
        for w in range(max_capacity + 1):
            if weight <= w:
                dp[i][w] = max(dp[i - 1][w], value + dp[i - 1][w - weight])
            else:
                dp[i][w] = dp[i - 1][w]

    # Print DP table for small datasets as evidence
    if print_table:
        print("\n--- Dynamic Programming (Knapsack) Table ---")
        for row in dp:
            print(row)

    # Backtrack to find which parcels were actually selected
    selected_parcels = []
    w = max_capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_parcels.append(parcels[i - 1])
            w -= parcels[i - 1][2]

    selected_parcels.reverse()
    return selected_parcels, dp[n][max_capacity]


# ==========================================
# PHASE 3: DIJKSTRA & NEAREST-NEIGHBOR TSP
# ==========================================


def dijkstra(graph, start_node):
    """Finds shortest distance from start_node to all other nodes in the graph."""
    distances = {node: float("inf") for node in graph}
    distances[start_node] = 0
    priority_queue = [(0, start_node)]

    while priority_queue:
        current_dist, current_node = heapq.heappop(priority_queue)

        if current_dist > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances


def plan_delivery_route(graph, start_hub, stops):
    """Uses Dijkstra's shortest paths and Nearest-Neighbor approximation

    to build an efficient TSP delivery route.
    """
    # Get unique stops excluding the starting hub
    unvisited = list(set(stops) - {start_hub})
    current_location = start_hub
    route = [start_hub]
    total_distance = 0

    while unvisited:
        # Compute shortest paths from current location
        shortest_paths = dijkstra(graph, current_location)

        # Find the nearest unvisited delivery stop
        nearest_stop = min(unvisited, key=lambda stop: shortest_paths[stop])
        total_distance += shortest_paths[nearest_stop]

        route.append(nearest_stop)
        current_location = nearest_stop
        unvisited.remove(nearest_stop)

    # Return back to the Hub to complete the trip
    return_paths = dijkstra(graph, current_location)
    total_distance += return_paths[start_hub]
    route.append(start_hub)

    return route, total_distance


# ==========================================
# PHASE 4: EXECUTION & PERFORMANCE TESTING
# ==========================================


def run_courier_system(parcels, graph, capacity, show_details=True):
    # Step 1: Sort Parcels
    t0 = time.perf_counter()
    sorted_parcels = merge_sort_parcels(parcels)
    t1 = time.perf_counter()

    # Step 2: Knapsack Optimization
    selected, max_val = knapsack_packing(
        sorted_parcels, capacity, print_table=show_details
    )
    t2 = time.perf_counter()

    # Step 3: Route Planning
    destinations = [p[1] for p in selected]
    route, total_km = plan_delivery_route(graph, "Hub", destinations)
    t3 = time.perf_counter()

    if show_details:
        print("\n1. Sorted Parcels (by Deadline & Priority):")
        for p in sorted_parcels:
            print(
                f"   ID: {p[0]} | Dest: {p[1]} | Weight: {p[2]}kg | Value: {p[3]} | Deadline: {p[4]}h"
            )

        print(f"\n2. Selected Parcels for Van (Capacity: {capacity}kg):")
        total_w = sum(p[2] for p in selected)
        for p in selected:
            print(f"   {p[0]} -> {p[1]} ({p[2]}kg, Value: {p[3]})")
        print(f"   Total Weight Loaded: {total_w}/{capacity}kg | Total Priority Value: {max_val}")

        print("\n3. Shortest Paths from Hub (Dijkstra Output):")
        print("  ", dijkstra(graph, "Hub"))

        print("\n4. Final Optimized Delivery Route (Nearest-Neighbor TSP):")
        print("   Route:", " -> ".join(route))
        print(f"   Total Route Length: {total_km} km")

    return (t1 - t0) * 1000, (t2 - t1) * 1000, (t3 - t2) * 1000


def benchmark_datasets():
    """Tests the algorithms across small, medium, and large input sizes."""
    print("\n==========================================")
    print("PHASE 4: PERFORMANCE BENCHMARK (MS)")
    print("==========================================")
    nodes = list(city_graph.keys())
    sizes = [10, 100, 500, 1000]

    print(
        f"{'Parcels (N)':<12} | {'Sort (ms)':<12} | {'Knapsack (ms)':<15} | {'Routing (ms)':<12}"
    )
    print("-" * 60)

    for n in sizes:
        test_parcels = [
            (
                f"P{i}",
                random.choice(nodes[1:]),
                random.randint(1, 10),
                random.randint(10, 100),
                random.randint(1, 8),
            )
            for i in range(n)
        ]
        # Scale capacity proportionally so DP table grows with input
        t_sort, t_dp, t_route = run_courier_system(
            test_parcels, city_graph, capacity=50, show_details=False
        )
        print(f"{n:<12} | {t_sort:<12.4f} | {t_dp:<15.4f} | {t_route:<12.4f}")


if __name__ == "__main__":
    print("=== INTELLIGENT COURIER PLANNING SYSTEM ===")
    run_courier_system(sample_parcels, city_graph, capacity=12, show_details=True)
    benchmark_datasets()




































