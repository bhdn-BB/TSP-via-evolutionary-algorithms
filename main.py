import os
import numpy as np
from config import N_JOBS, ROOT_DIR
from scripts.generate_graph import generate_complete_graph, save_distance_matrix
from tsp_solver import grid_search_parallel


def main():
    DIST_MATRIX_FILE = os.path.join(ROOT_DIR, "distance_matrix.csv")

    if os.path.exists(DIST_MATRIX_FILE):
        distance_matrix = np.loadtxt(DIST_MATRIX_FILE, delimiter=",", dtype=int)
        print(f"Loaded distance matrix from {DIST_MATRIX_FILE}")
    else:
        distance_matrix = generate_complete_graph()
        save_distance_matrix(distance_matrix, DIST_MATRIX_FILE)
        print(f"Generated and saved distance matrix to {DIST_MATRIX_FILE}")


    population_sizes = [30, 50]
    generations_list = [100, 200]
    mutation_rates = [0.1, 0.3]


    df = grid_search_parallel(
        distance_matrix=distance_matrix,
        population_sizes=population_sizes,
        generations_list=generations_list,
        mutation_rates=mutation_rates,
        n_jobs=N_JOBS
    )

    results_dir = os.path.join(ROOT_DIR, "results")
    os.makedirs(results_dir, exist_ok=True)
    output_csv = os.path.join(results_dir, "grid_search_results.csv")

    df.to_csv(output_csv, index=False)
    print(f"Grid search results saved to: {output_csv}")

if __name__ == "__main__":
    main()