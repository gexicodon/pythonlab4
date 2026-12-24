import pytest

from algorithms.adt import PriorityQueue
from algorithms.errors import EmptyPriorityQueueError


def test_pq_push():
    pq = PriorityQueue()
    pq.push(("prikol", 1))
    pq.push(("neprikol", 2))

    assert len(pq) == 2
    assert pq.peek() == ("prikol", 1)

def test_pq_pop():
    pq = PriorityQueue()
    pq.push(("prikol", 1))
    pq.push(("neprikol", 3))
    pq.push(("a", 3))
    pq.push(("zabka", 5))
    pq.push(("ishak", 4))

    assert pq.pop() == ("prikol", 1)
    assert pq.pop() == ("neprikol", 3)
    assert pq.pop() == ("a", 3)
    assert pq.pop() == ("ishak", 4)
    assert pq.pop() == ("zabka", 5)


def test_pq_pop_empty():
    pq = PriorityQueue()
    with pytest.raises(EmptyPriorityQueueError):
        pq.pop()

def test_pq_peek():
    pq = PriorityQueue()
    pq.push(("prikol", 1))
    pq.push(("neprikol", 3))
    pq.push(("a", 3))
    pq.push(("zabka", 5))
    pq.push(("ishak", 4))

    assert pq.peek() == ("prikol", 1)
    assert len(pq) == 5

def test_pq_peek_empty():
    pq = PriorityQueue()
    with pytest.raises(EmptyPriorityQueueError):
        pq.peek()

def test_pq_len():
    pq = PriorityQueue()
    pq.push(("prikol", 1))
    pq.push(("neprikol", 3))
    pq.push(("a", 3))
    pq.push(("zabka", 5))
    pq.push(("ishak", 4))

    assert len(pq) == 5
    pq.pop()
    assert len(pq) == 4
    pq.pop()
    pq.pop()
    assert len(pq) == 2

def test_pq_bool():
    pq = PriorityQueue()
    assert bool(pq) == False
    pq.push(("prikol", 1))
    assert bool(pq) == True






