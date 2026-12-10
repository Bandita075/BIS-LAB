import random
random.seed(42)
# Optimization function
def fitness(x):
    return x ** 2
# Parameters
num_cells = 10
iterations = 50
grid_size = num_cells
# Initialize cells randomly between -10 and 10
cells = [random.uniform(-10, 10) for _ in range(num_cells)]
# Track the best solution
best_solution = min(cells, key=fitness)
print("Initial Population:")
for i, cell in enumerate(cells):
    print(f"Cell {i}: {cell:.4f}, Fitness: {fitness(cell):.4f}")
# Run Parallel Cellular Algorithm
for iteration in range(iterations):
    new_cells = cells.copy()
    for i in range(num_cells):
        # Define neighboring cells (circular grid)
        left = cells[(i - 1) % num_cells]
        right = cells[(i + 1) % num_cells]
        # Select the best neighbor
        neighbors = [left, right, cells[i]]
        best_neighbor = min(neighbors, key=fitness)
        # Update cell towards the best neighbor
        new_cells[i] = cells[i] + random.uniform(0, 1) * (
            best_neighbor - cells[i]
        )
        # Random mutation
        new_cells[i] += random.uniform(-0.5, 0.5)
    cells = new_cells
    # Update global best solution
    current_best = min(cells, key=fitness)
    if fitness(current_best) < fitness(best_solution):
        best_solution = current_best
# Final Output
print("\nFinal Population:")
for i, cell in enumerate(cells):
    print(f"Cell {i}: {cell:.4f}, Fitness: {fitness(cell):.4f}")
print("\nBest Solution Found:")
print(f"x = {best_solution:.6f}")
