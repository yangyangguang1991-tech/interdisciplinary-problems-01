"""Exact coefficients of the exceptional count. Keep flags.py beside this file."""
import flags
from collections import defaultdict
from fractions import Fraction

if not __debug__:
    raise SystemExit("Enable assertions.")


def audit(m, alpha):
    data, vertices, states = flags.contracted(2, 3, m, alpha)
    totals = defaultdict(lambda: [0, 0, 0])
    for (start, loops, lost), multiplicity in data.items():
        if not loops:
            continue
        assert 1 <= loops <= 3
        weights = {1: (2, 0, 0), 2: (2*(1-start), 2, 0),
                   3: ((1-start)*(2-start), 3-2*start, 1)}[loops]
        for j, value in enumerate(weights):
            totals[lost][j] += value*multiplicity
    print("m, alpha, vertices, states, paths", m, alpha, vertices, states, sum(data.values()))
    result = [0, 0]
    for lost, (a, b, c) in sorted(totals.items()):
        assert (c*lost+b)*lost+a == 0
        u, v = Fraction(b+lost*c, 2), Fraction(c, 2)
        print("loss", lost, "quotient", u, v)
        result[0] += u
        result[1] += v
    assert tuple(result) == flags.polynomial(2, 3, m, alpha)[0]
    assert result == [48 if alpha == 1 else 6, 2]
    print("sum", *result)


if __name__ == "__main__":
    for m in (13, 14):
        for alpha in (1, 3):
            audit(m, alpha)
    for s, p, target in [(1, 1, ()), (1, 3, (2,)), (1, 5, (12,)), (1, 7, (42,)),
                         (1, 9, (98, 2)), (2, 1, (2,)), (2, 3, (27, 2)),
                         (3, 1, (9,)), (3, 3, (382, 9))]:
        fixed, classes = flags.orbits(s, p)
        assert classes == target
        print(s, p, "fixed", *(str(a)+"="+flags.show(z) for a, z in fixed.items()),
              "orbits", flags.show(classes))
    assert flags.orbits(3, 1)[0] == {1: (28,), 3: (), 5: (4,), 7: (4,)}
