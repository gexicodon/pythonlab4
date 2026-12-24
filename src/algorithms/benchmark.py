import csv
import random
import time
from functools import wraps
from pathlib import Path

from src.algorithms.generate_data import (
    generate_almost_sorted,
    generate_random,
    generate_reversed_sorted,
    generate_sorted,
    generate_with_duplicates,
)
from src.algorithms.sorts import heapsort, selection_sort


def timing(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        return result, end - start
    return wrapper


@timing
def benchmark_selection_sort(data):
    return selection_sort(data)

@timing
def benchmark_heapsort(data):
    return heapsort(data)

def benchmark():
    PROJECT_ROOT = Path(__file__).resolve().parents[2]

    filename_input = input("Enter the filename (or press Enter to skip): ")
    seed_input = input("Enter the custom seed (or press Enter to skip): ")
    custom_seed = int(seed_input) if seed_input else random.randrange(2**32)
    name_of_file = filename_input if filename_input else str(custom_seed)


    path_of_file = PROJECT_ROOT / f"benchmark_results/{name_of_file}.csv"

    algorithms = {"selection": benchmark_selection_sort, "heap": benchmark_heapsort}
    sizes = [100, 1000, 10_000]
    types_of_gen = {"random": generate_random, "duplicates": generate_with_duplicates, "almost_sorted": generate_almost_sorted, "reversed": generate_reversed_sorted, "sorted": generate_sorted}

    with open(path_of_file, "w", encoding='utf-8', newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["algorithm", "generator", "size", "seed", "time"])
        for size in sizes:
            for algorithm_name, algorithm in algorithms.items():
                for gen_name, generator in types_of_gen.items():
                    data = generator(size, seed=custom_seed)
                    times = []
                    for _ in range(100):
                        result = algorithm(data.copy())
                        times.append(result[1])

                    writer.writerow([algorithm_name, gen_name, size, custom_seed, sum(times)/len(times)])


benchmark()
