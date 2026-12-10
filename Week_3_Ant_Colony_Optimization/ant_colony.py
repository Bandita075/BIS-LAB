import random
def ant_colony_routing(graph, source, destination, ants=40,
                       iterations=200, alpha=1.0, beta=1.0,
                       evaporation=0.4, q=100, seed=11):
    random.seed(seed)
    pheromone = {
        u: {v: 0.1 for v in graph[u]}
        for u in graph
    }
    best_route = None
    best_cost = float("inf")
    for _ in range(iterations):
        successful_routes = []
        for _ant in range(ants):
            route = [source]
            visited = {source}
            current = source
            while current != destination and len(route) <= len(graph):
                candidates = [
                    node for node in graph[current]
                    if node not in visited
                ]
                if not candidates:
                    break
                weights = [
                    (pheromone[current][node] ** alpha)
                    * (1 / graph[current][node]) ** beta
                    for node in candidates
                ]
                next_node = random.choices(
                    candidates, weights=weights, k=1
                )[0]
                route.append(next_node)
                visited.add(next_node)
                current = next_node
            if current == destination:
                cost = sum(
                    graph[route[i]][route[i + 1]]
                    for i in range(len(route) - 1)
                )
                successful_routes.append((route, cost))
                if cost < best_cost:
                    best_route = route[:]
                    best_cost = cost
        for node in pheromone:
            for neighbour in pheromone[node]:
                pheromone[node][neighbour] *= (1 - evaporation)
        for route, cost in successful_routes:
            deposit = q / cost
            for i in range(len(route) - 1):
                u, v = route[i], route[i + 1]
                pheromone[u][v] += deposit
                pheromone[v][u] += deposit
    return best_route, best_cost
if __name__ == "__main__":
    network = {
        0: {1: 2, 2: 4},
        1: {0: 2, 2: 1, 3: 7, 4: 3},
        2: {0: 4, 1: 1, 3: 2, 4: 5},
        3: {1: 7, 2: 2, 4: 2, 5: 3},
        4: {1: 3, 2: 5, 3: 2, 5: 2},
        5: {3: 3, 4: 2}
    }
    route, cost = ant_colony_routing(network, 0, 5)
    print("Best route:", route)
    print("Total route cost:", cost)
