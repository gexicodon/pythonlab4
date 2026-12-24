import pytest

from algorithms.sorts import heapsort, selection_sort


def test_selection_sort_invalid_arg():
    with pytest.raises(TypeError):
        selection_sort(True)
        selection_sort(5)
        selection_sort('fgchfhf')

def test_heapsort_invalid_arg():
    with pytest.raises(TypeError):
        heapsort(True)
        heapsort(5)
        heapsort('fgchfhf')

def test_heapsort_valid_arg():
    assert heapsort([5, 9, 0, 1, 8, -32, -67, -100]) == [-100, -67, -32, 0, 1, 5, 8, 9]


def test_heapsort_sorted():
    assert heapsort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

def test_heap_sort_one():
    assert heapsort([1]) == [1]

def test_heapsort_reversed():
    assert heapsort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_heapsort_duplicates():
    assert heapsort([3, 1, 3, 2, 1]) == [1, 1, 2, 3, 3]


def test_heapsort_single_element():
    assert heapsort([42]) == [42]


def test_heapsort_empty():
    assert heapsort([]) == []


def test_heapsort_zeros_and_negatives():
    assert heapsort([0, -1, 1, 0, -1]) == [-1, -1, 0, 0, 1]

def test_selection_sort_valid_arg():
    assert selection_sort([5, 9, 0, 1, 8, -32, -67, -100]) == [-100, -67, -32, 0, 1, 5, 8, 9]


def test_selection_sort_sorted():
    assert selection_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_selection_sort_reversed():
    assert selection_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_selection_sort_duplicates():
    assert selection_sort([3, 1, 3, 2, 1]) == [1, 1, 2, 3, 3]


def test_selection_sort_single_element():
    assert selection_sort([42]) == [42]


def test_selection_sort_empty():
    assert selection_sort([]) == []

def test_selection_sort_one():
    assert selection_sort([1]) == [1]

def test_selection_sort_zeros_and_negatives():
    assert selection_sort([0, -1, 1, 0, -1]) == [-1, -1, 0, 0, 1]


