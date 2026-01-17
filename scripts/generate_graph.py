import os
import random
import numpy as np
from config import CITY_COUNT, DISTANCE_RANGE, ROOT_DIR

def generate_complete_graph(num_cities: int = CITY_COUNT,
                            distance_range: tuple[int, int] = DISTANCE_RANGE,
                            seed: int | None = 42) -> np.ndarray:
    """
    Generate a symmetric complete distance matrix.
    """
    if seed is not None:
        random.seed(seed)
        np.random.seed(seed)

    matrix = np.zeros((num_cities, num_cities), dtype=int)
    for i in range(num_cities):
        for j in range(i + 1, num_cities):
            dist = random.randint(*distance_range)
            matrix[i, j] = dist
            matrix[j, i] = dist
    return matrix

def save_distance_matrix(matrix: np.ndarray, filename: str) -> str:
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    np.savetxt(filename, matrix, delimiter=",", fmt="%d")
    return filename

def main():
    output_file = os.path.join(ROOT_DIR, "distance_matrix.csv")
    if os.path.exists(output_file):
        matrix = np.loadtxt(output_file, delimiter=",", dtype=int)
        print(f"Loaded distance matrix from {output_file}")
    else:
        matrix = generate_complete_graph()
        save_distance_matrix(matrix, output_file)
        print(f"Generated and saved distance matrix to {output_file}")

    # Optional: print first 5 rows
    for row in matrix[:5]:
        print(row)

if __name__ == "__main__":
    main()
