import random


def generate_random(size:int, seed: int) -> list[int]:
    gen = random.Random(seed)
    return [gen.randint(-10_000, 10_001) for _ in range(size)]

def generate_sorted(size: int, seed: int) -> list[int]:
    gen = random.Random(seed)
    return sorted([gen.randint(-10_000, 10_001) for _ in range(size)])

def generate_reversed_sorted(size: int, seed: int) -> list[int]:
    gen = random.Random(seed)
    return sorted([gen.randint(-10_000, 10_001) for _ in range(size)])[::-1]

def generate_almost_sorted(size: int, seed: int) -> list[int]:
    gen = random.Random(seed)
    result = sorted(gen.randint(-10_000, 10_001) for _ in range(size))

    if size < 2:
        return result

    swaps = max(1, size // 20)

    for _ in range(swaps):
        i = gen.randrange(size)
        j = gen.randrange(size)
        result[i], result[j] = result[j], result[i]

    return result

def generate_with_duplicates(size: int, seed: int) -> list[int]:
    if size == 0:
        return []

    gen = random.Random(seed)

    unique_count = gen.randint(1, size)
    result = [gen.randint(-10_000, 10_001) for _ in range(unique_count)]
    result.extend(gen.choices(result, k=size - unique_count))
    gen.shuffle(result)

    return result





