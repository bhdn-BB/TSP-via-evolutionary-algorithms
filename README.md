# Traveling Salesman Problem Solver using Genetic Algorithm

## Overview

This project implements a **Genetic Algorithm (GA)** for solving the **Traveling Salesman Problem (TSP)**.  
The TSP is a classical optimization problem: given a set of cities and distances between them, find the **shortest possible tour** that visits each city exactly once and returns to the starting point.

Key features of this implementation:

- Random generation of complete TSP graphs (distance matrices)
- Various GA operators:
  - **Crossover:** ordered, uniform, single-point
  - **Mutation:** swap, inversion
  - **Local search:** ruin & recreate, double-bridge moves
- Parallel processing for faster evaluation of large populations
- Visualization of GA convergence and grid search results
- Configurable parameters via `config.py`

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/bhdn-BB/TSP-via-evolutionary-algorithms.git
cd TSP-via-evolutionary-algorithms
```

### 2. Create a Python virtual environment (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Install requirements
```angular2html
pip install -r requirements.txt
```
### Usage
 Generate a distance matrix (graph)
```angular2html
python scripts/graph_generator.py
```

This will create a symmetric distance matrix CSV in data/distance_matrix.csv.

Run Genetic Algorithm with grid search

```angular2html
python main.py
```
