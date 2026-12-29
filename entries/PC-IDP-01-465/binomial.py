"""Finite exact checks for adjacent binomial left tails, with no external files."""

from fractions import Fraction as Q
from math import comb


def tail(n, k, p):
    """Probability of fewer than k successes."""
    a, b = p.numerator, p.denominator
    return Q(sum(comb(n, j) * a**j * (b-a)**(n-j)
                 for j in range(min(k, n+1))), b**n)


def bracket(n, k, x):
    """Enclose p satisfying tail(n,k,p) = x. The tail decreases."""
    lo, hi = Q(0), Q(1)
    for _ in range(56):
        mid = (lo + hi) / 2
        if tail(n, k, mid) >= x:
            lo = mid
        else:
            hi = mid
    assert tail(n, k, lo) >= x >= tail(n, k, hi)
    return lo, hi


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    tangent = nested = diagonal = trial = 0
    for n in range(2, 11):
        for k in range(1, n+1):
            for j in range(1, 8):
                s = Q(j, 8)
                x = tail(n, k, s)
                a = tail(n, k-1, s)
                y = tail(n, k+1, s)
                slope = Q(n-k+1, k) * s / (1-s)
                assert x + slope * (x-a) == y
                z = tail(n+1, k, s)
                assert z == s*a + (1-s)*x
                assert x + slope * (z-a) == tail(n+1, k+1, s)
                tangent += 1
                lo, _ = bracket(n+1, k, x)
                assert y > tail(n+1, k+1, lo)
                trial += 1
                if k < n:
                    lo, _ = bracket(n-1, k, x)
                    assert tail(n-1, k-1, lo) <= a
                    nested += 1
                if k >= 2:
                    _, hi = bracket(n-1, k-1, x)
                    assert tail(n-1, k, hi) >= y
                    diagonal += 1
    print("Tangent checks:", tangent)
    print("Strict adjacent trial comparisons:", trial)
    print("Nested endpoint comparisons:", nested)
    print("Diagonal comparisons:", diagonal)
    # Negative control. Inspect the series edge, direct edge, second series edge.
    p, q, r = Q(1, 2), Q(1, 4), Q(3, 4)
    initial = max(1-q, (1-q)*(1-r))
    record = (1-p) + p*(1-q) + p*q*max(initial, 1-r)
    two_path_bound = 1-p*q*r
    assert record > two_path_bound
    print("Three-edge counterexample:", record, ">", two_path_bound)


if __name__ == "__main__":
    main()

