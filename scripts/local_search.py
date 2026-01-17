import random
import numpy as np
from typing import List

from scripts.cost_function import tour_length

def double_bridge_move(
    tour: List[int],
    distance_matrix: np.ndarray,
    attempts: int = 1000
) -> List[int]:

    best_tour = tour[:]
    best_distance = tour_length(np.array(best_tour), distance_matrix)

    n = len(tour)

    for _ in range(attempts):
        i, j, k = sorted(random.sample(range(1, n), 3))

        A = tour[:i]
        B = tour[i:j]
        C = tour[j:k]
        D = tour[k:]

        candidate = A + C + B + D
        candidate_distance = tour_length(np.array(candidate), distance_matrix)

        if candidate_distance < best_distance:
            best_distance = candidate_distance
            best_tour = candidate
    return best_tour

def ruin_and_recreate(
    tour: List[int],
    distance_matrix: np.ndarray,
    ruin_fraction: float = 0.1
) -> List[int]:

    n = len(tour)
    num_removed = max(1, int(n * ruin_fraction))

    remove_positions = sorted(
        random.sample(range(n), num_removed),
        reverse=True
    )

    remaining = tour[:]
    removed_cities = []

    for pos in remove_positions:
        removed_cities.append(remaining.pop(pos))

    for city in removed_cities:
        best_pos = 0
        best_distance = float("inf")

        for pos in range(len(remaining) + 1):
            candidate = remaining[:pos] + [city] + remaining[pos:]
            dist = tour_length(np.array(candidate), distance_matrix)

            if dist < best_distance:
                best_distance = dist
                best_pos = pos

        remaining.insert(best_pos, city)
    return remaining
