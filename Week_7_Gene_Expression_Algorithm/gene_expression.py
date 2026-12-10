import random
random.seed(42)
# Optimization function
def fitness(x):
    return x ** 2
# Parameters
population_size = 10
generations = 50
mutation_rate = 0.1
# Gene Expression: Convert gene into a numerical solution
def gene_expression(gene):
    return gene
# Initialize population
population = [random.uniform(-10, 10) for _ in range(population_size)]
# Track best solution
best_solution = min(population, key=fitness)
print("Initial Population:")
for i, gene in enumerate(population):
    expressed_value = gene_expression(gene)
    print(f"Gene {i}: {gene:.4f}, Fitness: {fitness(expressed_value):.4f}")
# Run Gene Expression Algorithm
for generation in range(generations):
    # Selection: Select the best half of the population
    population.sort(key=fitness)
    selected = population[:population_size // 2]
    offspring = []
    # Crossover
    while len(offspring) < population_size:
        parent1 = random.choice(selected)
        parent2 = random.choice(selected)
        child = (parent1 + parent2) / 2
        # Mutation
        if random.random() < mutation_rate:
            child += random.uniform(-1, 1)
        offspring.append(child)
    population = offspring
    # Gene expression
    expressed_population = [gene_expression(gene) for gene in population]
    # Update best solution
    current_best = min(expressed_population, key=fitness)
    if fitness(current_best) < fitness(best_solution):
        best_solution = current_best
# Final Output
print("\nFinal Population:")
for i, gene in enumerate(population):
    expressed_value = gene_expression(gene)
    print(f"Gene: {gene:.4f}, Fitness: {fitness(expressed_value):.4f}")
print("\nBest Solution Found:")
print(f"x =", round(best_solution, 6))
