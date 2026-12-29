"""Check the necessary congruences modulo nine for the three-fiber case.

Python 3.11 or later, standard library only. No input files.
An index r in a permutation refers to the second coordinate in the cell.
The image l is the position supplying the first coordinate.
"""
from itertools import product, permutations

four = range(4)
# Interchange the names of the two majority values to remove complements.
bits = [(u, d) for u in product(range(2), repeat=4) if sum(u) in (1, 2)
        and (sum(u) != 2 or u[0] == 0) for d in (-1, 1)]
orders = [v for v in permutations(four) if v[0]//2 != v[1]//2]
N = 9


def admissible(L, last, y, choices, require_pair):
    B = [0, 1, last]
    U = (1-L) * pow(2, -1, N) % N   # eta
    V = 1-U
    W, A, counts = [], [], []
    for i, (u, order) in enumerate(choices):
        j, k = (i+1) % 3, (i+2) % 3
        n = sum(u)
        diff = order*n
        step = 4*L*(B[j]-B[k])*pow(diff, -1, N) % N
        a = (B[i]-step*n*pow(4, -1, N)) % N
        W.append([a, (a+step) % N, (sum(B)-2*a-step) % N])
        A.append([W[i][v] for v in u])
        counts.append((4-n+diff)//2)

    for i, (u, _) in enumerate(choices):
        j, k = (i+1) % 3, (i+2) % 3
        target = counts[i]

        def masks(row, col, need):
            result = set()
            for perm in orders:
                mask, count = 0, 0
                for r, l in enumerate(perm):
                    w = (V*A[row][l] + U*A[col][r] + y[l] - y[r]) % N
                    if r//2 != l//2:
                        if w != W[i][2]:
                            break
                        mask |= 1 << r
                    else:
                        if w != W[i][1-u[r]]:
                            break
                        count += 1-u[r]
                else:
                    if count != need:
                        continue
                    if require_pair:
                        # Multiply x by eta*(1-eta), then discard a common shift.
                        x = [(U*y[l] + V*y[r] + U*V*(A[row][l]-A[col][r])) % N
                             for r, l in enumerate(perm)]
                        if x[0] != x[1] and x[2] != x[3]:
                            continue
                    result.add(mask)
            return result

        flags = masks(j, k, target)
        if not flags or not any((m ^ 15) in flags for m in masks(k, j, 4-sum(u)-target)):
            return False
    return True


def main():
    print("Local choices", len(bits), "permutations", len(orders))
    trials = coarse = final = 0
    for choices in product(bits, repeat=3):
        for a, b, c, d, e in product(range(3), repeat=5):
            trials += 1
            args = (3*a, 2+3*b, [0, 3*c, 3*d, 3*e], choices)
            if admissible(*args, False):
                coarse += 1
                if admissible(*args, True):
                    final += 1
    print("Tuples", trials)
    print("Before requiring an equal-sum pair", coarse)
    print("After requiring an equal-sum pair in every off-diagonal cell", final)
    if (trials, coarse, final) != (14**3 * 3**5, 24, 0):
        raise ArithmeticError("Unexpected count")


if __name__ == "__main__":
    main()
