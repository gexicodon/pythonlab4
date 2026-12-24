from algorithms.generate_data import (
    generate_almost_sorted,
    generate_random,
    generate_reversed_sorted,
    generate_sorted,
    generate_with_duplicates,
)


def test_generate_seed():
    types_of_gen = {"random": generate_random, "duplicates": generate_with_duplicates, "almost_sorted": generate_almost_sorted, "reversed": generate_reversed_sorted, "sorted": generate_sorted}
    for generator in types_of_gen.values():
        data1 = generator(100, seed=768768687)
        data2 = generator(100, seed=768768687)
        data3 = generator(100, seed=768768688997)
        assert data1 == data2
        assert data1 != data3


def test_generate_sorted():
    data = generate_sorted(100, seed=42)
    assert data == sorted(data)


def test_generate_reversed_sorted():
    data = generate_reversed_sorted(100, seed=42)
    assert data == sorted(data, reverse=True)


def test_generate_with_duplicates():
    data = generate_with_duplicates(100, seed=42)
    assert len(set(data)) < len(data)


def test_generate_size():
    generators = [
        generate_random,
        generate_sorted,
        generate_reversed_sorted,
        generate_almost_sorted,
        generate_with_duplicates
    ]

    for generator in generators:
        assert len(generator(100, seed=42)) == 100