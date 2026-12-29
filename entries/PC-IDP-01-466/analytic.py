"""Check the two univariate expansions in the analytic four-arc proof."""

from math import comb


def evaluate(coefficients, z):
    return sum(c * z**k for k, c in enumerate(coefficients))


def check():
    first = [220, 352, 2079, 6072, 10230, 11220, 8371, 4252, 1416, 280, 25]
    second = [
        21725, 64625, 102135, 358875, 1576509,
        4487241, 8593134, 11928046, 12630159, 10570539,
        7174141, 4015209, 1865116, 715484, 223146,
        55154, 10396, 1404, 121, 5,
    ]
    if min(first + second) <= 0:
        raise ValueError("A coefficient is nonpositive.")
    # The two differences have degree at most 25.
    # Checking 26 distinct integers therefore proves both identities.
    for z in range(1, 27):
        d = (1 + z) ** 12
        a = sum(comb(12, k) * z**k for k in range(2, 13))
        b = a - 66 * z**2
        h = 5 * a - b // z
        left = 6 * b - (20 * z - 25 * z**2) * a
        right = (25 * (1 + 5 * z) * b * d - 10 * h * b
                 + (1 + 5 * z) * h**2 - 50 * z * h * d)
        if left != z**4 * evaluate(first, z) or right != z**4 * evaluate(second, z):
            raise ValueError(f"Mismatch at z = {z}")
    print("Both polynomial identities hold. All listed coefficients are positive.")


if __name__ == "__main__":
    check()
