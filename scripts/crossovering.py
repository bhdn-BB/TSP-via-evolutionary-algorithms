import random
from typing import List


def ordered_crossover(
    parent_a: List[int],
    parent_b: List[int]
) -> List[int]:

    n = len(parent_a)
    start, end = sorted(random.sample(range(n), 2))

    offspring = [-1] * n
    used = [False] * n

    for i in range(start, end):
        gene = parent_a[i]
        offspring[i] = gene
        used[gene] = True

    b_idx = 0
    for i in range(n):
        if offspring[i] == -1:
            while used[parent_b[b_idx]]:
                b_idx += 1
            gene = parent_b[b_idx]
            offspring[i] = gene
            used[gene] = True
    return offspring

def single_point_crossover(
    parent_a: List[int],
    parent_b: List[int]
) -> List[int]:

    n = len(parent_a)
    split = random.randint(1, n - 1)

    offspring = [-1] * n
    used = [False] * n

    for i in range(split):
        gene = parent_a[i]
        offspring[i] = gene
        used[gene] = True

    idx = split
    for gene in parent_b:
        if not used[gene]:
            offspring[idx] = gene
            idx += 1
            used[gene] = True
    return offspring

def uniform_crossover(
    parent_a: List[int],
    parent_b: List[int],
    p: float = 0.5
) -> List[int]:

    n = len(parent_a)
    offspring = [-1] * n
    used = [False] * n

    for i in range(n):
        if random.random() < p:
            gene = parent_a[i]
        else:
            gene = parent_b[i]

        if not used[gene]:
            offspring[i] = gene
            used[gene] = True

    a_idx = 0
    for i in range(n):
        if offspring[i] == -1:
            while used[parent_a[a_idx]]:
                a_idx += 1
            gene = parent_a[a_idx]
            offspring[i] = gene
            used[gene] = True
    return offspring
