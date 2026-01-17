import random
from typing import List


def swap_mutation(tour: List[int]) -> List[int]:
    n = len(tour)
    i, j = random.sample(range(n), 2)
    mutated = tour[:]     # copy
    mutated[i], mutated[j] = mutated[j], mutated[i]
    return mutated

def inversion_mutation(tour: List[int]) -> List[int]:
    n = len(tour)
    start, end = sorted(random.sample(range(n), 2))
    mutated = tour[:]
    mutated[start:end] = reversed(mutated[start:end])
    return mutated