import numpy as np
from numba import njit


@njit(cache=True, fastmath=True, parallel=True)
def tour_length(
    route: np.ndarray,
    dist: np.ndarray
) -> float:
    total_length = 0.0
    n = route.shape[0]
    prev_city = route[n - 1]
    for i in range(n):
        curr_city = route[i]
        total_length += dist[prev_city, curr_city]
        prev_city = curr_city
    return total_length

@njit(cache=True, fastmath=True, parallel=True)
def batch_tour_lengths(
    routes: np.ndarray,
    dist: np.ndarray
) -> np.ndarray:
    population_size = routes.shape[0]
    lengths = np.empty(population_size, dtype=np.float64)
    for i in range(population_size):
        lengths[i] = tour_length(routes[i], dist)
    return lengths