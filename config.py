import os

ROOT_DIR = os.path.dirname(__file__)

CITY_COUNT = 300
DISTANCE_RANGE = (5, 150)

DEFAULT_POP_SIZE = 30
DEFAULT_NUM_GENERATIONS = 100
DEFAULT_MUTATION_RATE = 0.3


N_JOBS = -1                 # -1 = use all CPU cores, 1 = no parallelism
ENABLE_PARALLEL = True
USE_CONCURRENT = True

PLOT_CONVERGENCE = True
SAVE_PLOTS = True