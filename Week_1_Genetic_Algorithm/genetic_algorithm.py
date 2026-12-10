import math
import random
L1 = 5.0
L2 = 4.0
TARGET = (6.0, 2.0)
def fitness(chromosome):
    theta1, theta2 = chromosome
    x = L1 * math.cos(theta1) + L2 * math.cos(theta1 + theta2)
    y = L1 * math.sin(theta1) + L2 * math.sin(theta1 + theta2)
    return math.hypot(x - TARGET[0], y - TARGET[1])
def genetic_algorithm(population_size=60, generations=120, seed=7):
    random.seed(seed)
    population = [
        (random.uniform(-math.pi, math.pi),
         random.uniform(-math.pi, math.pi))
        for _ in range(population_size)
    ]
    best = min(population, key=fitness)
    for _ in range(generations):
        population.sort(key=fitness)
        next_population = population[:4]
        while len(next_population) < population_size:
            parent1, parent2 = random.sample(
                population[:population_size // 2], 2
            )
            child = [
                (parent1[d] + parent2[d]) / 2
                for d in range(2)
            ]
            if random.random() < 0.8:
                index = random.randrange(2)
                child[index] += random.gauss(0, 0.15)
            child = [
                max(-math.pi, min(math.pi, angle))
                for angle in child
            ]
            next_population.append(tuple(child))
        population = next_population
        candidate = min(population, key=fitness)
        if fitness(candidate) < fitness(best):
            best = candidate
    theta1, theta2 = best
    end_x = L1 * math.cos(theta1) + L2 * math.cos(theta1 + theta2)
    end_y = L1 * math.sin(theta1) + L2 * math.sin(theta1 + theta2)
    return best, (end_x, end_y), fitness(best)
if __name__ == "__main__":
    angles, position, error = genetic_algorithm()
    print("Best joint angles (radians):", [round(a, 4) for a in angles])
    print("End-effector position:", tuple(round(v, 4) for v in position))
    print("Target position:", TARGET)
    print("Minimum position error:", round(error, 6))
