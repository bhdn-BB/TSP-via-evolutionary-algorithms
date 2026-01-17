import random
from typing import List


def create_random_tour(num_cities: int) -> List[int]:
    return random.sample(range(num_cities), num_cities)
