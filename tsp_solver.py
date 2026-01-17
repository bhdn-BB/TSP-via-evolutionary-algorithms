import itertools
import random
from typing import Callable, Optional
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np
import pandas as pd
from tqdm import tqdm

from scripts.tour_generator import create_random_tour
from scripts.local_search import ruin_and_recreate
from scripts.cost_function import batch_tour_lengths
from scripts.crossovering import uniform_crossover
from scripts.mutations import inversion_mutation


class GeneticAlgorithmTSP:

    def __init__(self, distance_matrix: np.ndarray) -> None:

        self.distance_matrix = distance_matrix
        self.num_cities = distance_matrix.shape[0]

        self.history_generations = []
        self.history_best_distances = []

    def _evaluate_fitness(self, population: list[list[int]]) -> list[float]:
        routes = np.asarray(population, dtype=np.int32)
        distances = batch_tour_lengths(routes, self.distance_matrix)
        return distances.tolist()

    def solve(
        self,
        population_size: int,
        num_generations: int,
        crossover_op: Callable,
        mutation_op: Callable,
        local_search_op: Optional[Callable],
        mutation_rate: float,
        verbose: bool = True
    ) -> tuple[list[int], float]:

        population = [
            create_random_tour(self.num_cities)
            for _ in range(population_size)
        ]

        best_tour = None
        best_distance = float("inf")

        iterator = tqdm(range(num_generations), disable=not verbose)

        for generation in iterator:
            fitness = self._evaluate_fitness(population)

            order = np.argsort(fitness)
            population = [population[i] for i in order]
            fitness = [fitness[i] for i in order]

            if fitness[0] < best_distance:
                best_distance = fitness[0]
                best_tour = population[0][:]

            parent_a, parent_b = random.sample(
                population[: population_size // 2], 2
            )

            child = crossover_op(parent_a, parent_b)

            if random.random() < mutation_rate:
                child = mutation_op(child)

            if local_search_op:
                child = local_search_op(child, self.distance_matrix)

            population[-1] = child

            self.history_generations.append(generation)
            self.history_best_distances.append(best_distance)

            if verbose and generation % 50 == 0:
                iterator.set_postfix(best=best_distance)

        return best_tour, best_distance



def run_single_ga(
    distance_matrix: np.ndarray,
    population_size: int,
    generations: int,
    mutation_rate: float
) -> dict:

    ga = GeneticAlgorithmTSP(distance_matrix)

    _, best_distance = ga.solve(
        population_size=population_size,
        num_generations=generations,
        crossover_op=uniform_crossover,
        mutation_op=inversion_mutation,
        local_search_op=ruin_and_recreate,
        mutation_rate=mutation_rate,
        verbose=False
    )

    return {
        "population_size": population_size,
        "generations": generations,
        "mutation_rate": mutation_rate,
        "best_distance": best_distance
    }


def grid_search_parallel(
    distance_matrix: np.ndarray,
    population_sizes: list[int],
    generations_list: list[int],
    mutation_rates: list[float],
    n_jobs: int
) -> pd.DataFrame:

    combinations = list(itertools.product(
        population_sizes,
        generations_list,
        mutation_rates
    ))

    results = []

    with ProcessPoolExecutor(max_workers=n_jobs) as executor:
        futures = [
            executor.submit(
                run_single_ga,
                distance_matrix,
                pop,
                gen,
                mut
            )
            for pop, gen, mut in combinations
        ]

        for future in tqdm(
            as_completed(futures),
            total=len(futures),
            desc="Grid search"
        ):
            results.append(future.result())

    return pd.DataFrame(results)
