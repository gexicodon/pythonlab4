def gcd_recursive(a: int, b: int) -> int:
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Only int arguments allowed in GCD")
    return gcd_recursive(b, a % b) if b != 0 else abs(a)


def gcd_iterative(a: int, b: int) -> int:
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Only int arguments allowed in GCD")

    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b

    return a


