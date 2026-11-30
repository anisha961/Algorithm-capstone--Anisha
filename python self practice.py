# str="python dictionaries"
# print(str[0:6:1])
# print(str[7::])
# print(str[-5::])

#percentage of 5 subjects
# s1=int(input("enter marks of subject 1:"))
# s2=int(input("enter marks of subject 2:"))
# s3=int(input("enter marks of subject 3:"))
# s4=int(input("enter marks of subject 4:"))
# s5=int(input("enter marks of subject 5:"))
# p=((s1+s2+s3+s4+s5)/500)*100
# if p>40:
#    print("Student passed")
# else:    
#    print("Student failed")

#add two numbers
# a=int(input("Enter a number: "))
# b=int(input("Enter a number: "))
# print("a+b is :", a+b)

# #greater number
# a = int(input("enter a number 1:"))
# b = int(input("enter a number 2:"))
# print("a is greater than b is " , a>b )

#print("Remainder when a is divided by b:",a%b

#input(type(a))

# a = int(input("enter a number 1:"))
# print("The square of the no. is",  a**2)

#index slicing
 
# prin[::2])
# prin.endswith("utta"))

# Taking input from the user 
 
# # Print the input 
# print("Hello," {)

#adding values in tuple from user
# Marks=[]
# f1=input("Enter marks : ")
# Marks.append(f1)
# f2=input("Enter marks : ")
# Marks.append(f2)
# f3=input("Enter marks : ")
# Marks.append(f3)
# f4=input("Enter marks : ")
# Marks.append(f4)
# f5=input("Enter marks : ")
# Marks.append(f5)
# print(Marks)


#conditional statements
# a = int(input("enter age:"))
# if a>18:
#     print("Reached age of consent")
# elif a<0:
#     print("Not applicable")    
# else:
#     print("Below the age of consent")


#loops
# for i in range (1,6):
#     print(i)

# i=1
# while(i<4):
#     print(i)
#     i +=1

# l=["anisha", 56 ,False , True ,"trina"]
# i=0
# while(i<len(l)):
#     print(l[i])
#     i +=1

# table of 4 using for loop
# for i in range(0,44,4):
#     print(i)

# l=[1,34,56,7,84,86,87]
# for i in l:
#     print(i)
# else:
#     print("not available")


# t=[1,34,56,7,84,86,87]
# for i in t:
#     print(i)

# s="harry" 
# for i in s:
#     print(i)

# for i in range(100):
#     if(i==34):
#         break
#     print(i)


# for i in range(100):
#     if(i==34):
#         continue
#     print(i)

# n=int(input("Enter a number :"))
# for i in range(1,16):
#     print({n}x{i}={n*i})


# name = "Anisha"
# age = 25
# print(f"My name is {name} and I am {age} years old.")

# print name staring with s


# for i in range(1, 6):
#      print(i)


# def calc(a, b): 
#     return a+b, a-b 
# result = calc(10, 5) 
# print(result) 


# Step 1: Create a list of products 
# Each product is a tuple: (name, price) 
# products = [ 
#     ("Apple", 50), 
#     ("Banana", 20), 
#     ("Orange", 30), 
#     ("Mango", 60), 
#     ("Grapes", 40) 
# ] 
 
# # Step 2: Show available products to the user 
# print("Available Products:") 
# print(f"{'ID':<5} {'Name':<10} {'Price($)':<10}") 
# print("-"*25) 
# for index, product in enumerate(products, start=1): 
#     print(f"{index:<5} {product[0]:<10} {product[1]:<10}") 
 
# # Step 3: Let the user select products and quantity 
# cart = []  # list to store selected products and quantity 
# while True: 
#     choice = input("\nEnter product ID to buy (or type 'done' to finish): ") 
#     if choice.lower() == "done":  # stop input if user types done 
#         break 
 
#     # Check if input is valid 
#     if not choice.isdigit() or int(choice) < 1 or int(choice) > len(products): 
#         print("Invalid product ID. Please try again.")       
#         continue 
 
#     qty = int(input("Enter quantity: ")) 
#     cart.append((int(choice)-1, qty))  # store product index and quantity 
 
# # Step 4: Generate the bill 
# total = 0  # total cost before discount 
# print("\n--- Bill ---") 
# print(f"{'Product':<10} {'Qty':<5} {'Price($)':<10} {'Total($)':<10}") 
# print("-"*35) 
 
# for item in cart: 
#     idx, qty = item  # get product index and quantity 
#     name, price = products[idx]  # get product name and price 
#     subtotal = price * qty  # cost for this product 
#     total += subtotal  # add to total 
#     print(f"{name:<10} {qty:<5} {price:<10} {subtotal:<10}") 
 
# # Step 5: Apply discount based on total 
# discount = 0 
# if total > 200: 
#  discount = total * 0.1  # 10% discount if total > 200 
# elif total > 100: 
#  discount = total * 0.05  # 5% discount if total > 100 
# grand_total = total - discount  # total after discount 
# # Step 6: Show totals 
# print(f"\nSubtotal: ${total}") 
# print(f"Discount: ${discount}") 
# print(f"Grand Total: ${grand_total}")


# def greatest_number(a,b,c):
#     if(a>b):
#         return a
#     elif(b>c):
#         return b
#     elif(c>a):
#         return c
# a=2
# b=65
# c=32

# print(greatest_number(a,b,c))
    
# obj=open("example.txt" , "w")
# obj.write("Hello, world")
# obj.close()
# obj1=open("example.txt", "r" )
# print(obj1.read())
# obj=open("example.txt" , "w")
# data="hilllooo\n  hey\n boy\n girl"
# obj.write(data)
# obj.close()
# obj1=open("example.txt", "r" )
# # print(obj1.readline())
# # print(obj1.readline())
# # print(obj1.readline())
# # print(obj1.readline())
# with open("example.txt" ,"r") as f:
#     print(f.read())
# with open("example.txt", "w") as f:
#     f.write("new contact written using with\n"

# def greet(name):
#     return f"hello!, {name}"
# print(greet("cruella"))
# p=98
# def fnc():
#     k=90
#     print(k)
# fnc()    
# print(p)

# class car:
#     fuel="petrol" #class attribute
#     color="red"
#     brand="fiat"
# ferarri=car() #object
# ferarri.hike=5000 #object/instance attribute
# print(ferarri.fuel,ferarri.hike)


# class Animal:
#     def speak(self):
#         print("Animal make sounds.")

# class Dog(Animal):
#     def bark(self):
#         print("dog barks")
# d=Dog()
# d.speak()
# d.bark()


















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




































