import random
def objective(position):
    return sum(value ** 2 for value in position)
def particle_swarm(n_particles=30, dimensions=2,
                   iterations=100, seed=10):
    random.seed(seed)
    lower, upper = -10.0, 10.0
    positions = [
        [random.uniform(lower, upper) for _ in range(dimensions)]
        for _ in range(n_particles)
    ]
    velocities = [
        [random.uniform(-1, 1) for _ in range(dimensions)]
        for _ in range(n_particles)
    ]
    personal_best = [position[:] for position in positions]
    personal_score = [objective(position) for position in positions]
    best_index = min(
        range(n_particles), key=lambda i: personal_score[i]
    )
    global_best = personal_best[best_index][:]
    w, c1, c2 = 0.7, 1.5, 1.5
    for _ in range(iterations):
        for i in range(n_particles):
            for dim in range(dimensions):
                r1 = random.random()
                r2 = random.random()
                velocities[i][dim] = (
                    w * velocities[i][dim]
                    + c1 * r1 * (personal_best[i][dim] - positions[i][dim])
                    + c2 * r2 * (global_best[dim] - positions[i][dim])
                )
                positions[i][dim] += velocities[i][dim]
                positions[i][dim] = max(
                    lower, min(upper, positions[i][dim])
                )
            score = objective(positions[i])
            if score < personal_score[i]:
                personal_best[i] = positions[i][:]
                personal_score[i] = score
                if score < objective(global_best):
                    global_best = positions[i][:]
    return global_best, objective(global_best)
if __name__ == "__main__":
    best_position, best_value = particle_swarm()
    print("Best position:", [round(v, 8) for v in best_position])
    print("Minimum function value:", "{:.12e}".format(best_value))
    print("Expected global minimum: 0 at (0, 0)")
