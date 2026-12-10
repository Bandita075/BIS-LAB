import math
import random
import numpy as np
FEATURES = [
    "age", "income", "credit_score", "payment_history",
    "region", "account_age", "device_type",
    "transaction_frequency", "employment", "purchase_category"
]
RELEVANCE = np.array(
    [0.92, 0.84, 0.79, 0.95, 0.62,
     0.88, 0.55, 0.91, 0.73, 0.66]
)
def decode(position):
    return (position >= 0).astype(int)
def fitness(position):
    selected = decode(position)
    indices = np.where(selected == 1)[0]
    if len(indices) == 0:
        return -1.0
    relevance = float(np.mean(RELEVANCE[indices]))
    size_penalty = 0.015 * len(indices)
    return relevance - size_penalty
def levy_flight(beta=1.5):
    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
        / (
            math.gamma((1 + beta) / 2)
            * beta * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)
    u = np.random.normal(0, sigma)
    v = np.random.normal(0, 1)
    return u / (abs(v) ** (1 / beta) + 1e-9)
def cuckoo_feature_selection(n_nests=20, iterations=80,
                             pa=0.25, alpha=0.1, seed=21):
    random.seed(seed)
    np.random.seed(seed)
    n_features = len(FEATURES)
    nests = np.random.uniform(-1, 1, (n_nests, n_features))
    best_index = max(range(n_nests), key=lambda i: fitness(nests[i]))
    best_nest = nests[best_index].copy()
    for _ in range(iterations):
        for i in range(n_nests):
            step = levy_flight()
            candidate = nests[i] + alpha * step * (
                nests[i] - best_nest
            )
            candidate = np.clip(candidate, -4, 4)
            j = random.randrange(n_nests)
            if fitness(candidate) > fitness(nests[j]):
                nests[j] = candidate
        abandon_count = max(1, int(pa * n_nests))
        worst = sorted(
            range(n_nests), key=lambda i: fitness(nests[i])
        )[:abandon_count]
        for i in worst:
            nests[i] = np.random.uniform(-1, 1, n_features)
        current_index = max(
            range(n_nests), key=lambda i: fitness(nests[i])
        )
        if fitness(nests[current_index]) > fitness(best_nest):
            best_nest = nests[current_index].copy()
    selected = [
        FEATURES[i] for i, bit in enumerate(decode(best_nest))
        if bit == 1
    ]
    return selected, fitness(best_nest)
if __name__ == "__main__":
    selected_features, best_score = cuckoo_feature_selection()
    print("Selected features:", selected_features)
    print("Number of selected features:", len(selected_features))
    print("Best fitness:", round(best_score, 4))
