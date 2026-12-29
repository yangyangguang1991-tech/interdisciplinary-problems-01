"""Reproduce the rational bounds and enumerate all violations up to n=8.
Run with Python 3. The enumeration counts strictly increasing positive integers.
"""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, prod

def atan_bounds(q, terms=16):
    s = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(terms))
    next_term = F((-1)**terms, (2*terms+1)*q**(2*terms+1))
    return min(s,s+next_term), max(s,s+next_term)

a, b = atan_bounds(5)
c, d = atan_bounds(239)
pi_lo, pi_hi = 16*a-4*d, 16*b-4*c

def cos_partial(x, terms):
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(terms))

def f(b):
    # For 0 <= b <= 1 the argument is between 0 and pi/3.
    xlo, xhi = pi_lo*(1-b)/3, pi_hi*(1-b)/3
    return 2*cos_partial(xhi,6), 2*cos_partial(xlo,7)

def ratio_greater(b, a, bound):
    assert f(b)[0] > bound * f(a)[1]

def certificate():
    lower = prod(f(F(1,2**j))[0] for j in range(1,11))
    assert lower > F(369,100)
    ratio_greater(F(3,4),F(1,4),F(1366,1000))
    assert F(369,100)*F(1366,1000)>F(504,100)
    ratio_greater(F(1,2),F(1,8),F(14,10))
    ratio_greater(F(3,8),F(1,8),F(11,10))
    ratio_greater(F(3,16),F(1,16),F(11,10))
    ratio_greater(F(1,8),F(1,32),F(11,10))
    assert f(F(1,8))[0]>F(11,10)
    assert f(F(1,2))[0]>F(14,10)
    assert F(7,1)/F(504,100)<F(14,10)
    assert F(7)**2 < 2*(F(369,100)*F(14,10))**2
    sqrt3_hi = F(1733,1000)
    assert sqrt3_hi**2>3
    assert 7*(7+sqrt3_hi)/2 < F(553,100)**2
    assert F(553,100)/F(504,100)<F(11,10)
    assert 2*F(369,100)>7
    assert 12<F(369,100)**2
    assert 3*(4+sqrt3_hi)<F(504,100)**2
    # Exact radical inequalities give 2 cos(5 pi/16) > 11/10.
    assert F(2)-F(79,100)**2 < F(14,10)
    assert F(14,10)**2 < 2
    assert F(11,10)**22 > 8
    delta = F(1,10**8)
    assert 4824*8192+3 < 40000000-1
    assert 14*43*10**86*F(1,10**100) < delta
    assert 7*(7+delta)/2 < (F(14,10)*F(369,100)-delta)**2
    assert (7+delta)/F(504,100) < F(14,10)
    assert 7*(7+sqrt3_hi+delta)/2 < (F(553,100)-delta)**2
    assert 2*F(369,100)-delta > 7
    assert 3*(4+delta) < (F(369,100)-delta)**2
    assert 3*(4+sqrt3_hi+delta) < (F(504,100)-delta)**2
    print("Rational Fourier bounds certified.", flush=True)

def violations(n,t,prune=True):
    N = 2**n+t
    ceiling = (N-1)//3
    mask = (1<<N)-1
    budget = (t**N).bit_length()-1
    count, first = 0, None
    chosen = []
    def visit(start, left, sums, deficit):
        nonlocal count, first
        if not left:
            count += 1
            if first is None:
                first = tuple(chosen)
            return
        # The largest left-1 available weights minimize remaining deficits.
        m = left-1
        best_tail = m*(N-3*ceiling)+3*m*(m-1)//2
        for x in range(max(start, (deficit+N+best_tail-budget+2)//3) if prune else start,
                       ceiling-left+2):
            shifted = ((sums<<x)&mask) | (sums>>(N-x))
            if sums & shifted:
                continue
            chosen.append(x)
            visit(x+1,left-1,sums|shifted,deficit+N-3*x)
            chosen.pop()
    visit(1,n,1,0)
    return count, first

def brute(n,t):
    N = 2**n+t
    total = 0
    for A in combinations(range(1,(N-1)//3+1),n):
        residues = [0]
        for x in A:
            residues += [(y+x)%N for y in residues]
        total += len(set(residues))==2**n
    return total

def eight_projections(n):
    N = 2**n+8
    M = N//8
    mask = (1<<N)-1
    all_sets = uncovered = nonzero = 0
    def visit(start, left, sums, chosen):
        nonlocal all_sets, uncovered, nonzero
        if left:
            for x in range(start,N//2-left+2):
                shifted = ((sums<<x)&mask) | (sums>>(N-x))
                if not sums & shifted:
                    visit(x+1,left-1,sums|shifted,chosen+(x,))
            return
        all_sets += 1
        holes = mask ^ sums
        parity = 0
        while holes:
            bit = holes & -holes
            parity ^= 1 << ((bit.bit_length()-1)%M)
            holes ^= bit
        zero = any(x%M==0 for x in chosen)
        assert (parity==0) == zero
        odd = sum(x%2 for x in chosen)
        if odd%2 or odd==2 or N//2 in chosen or sum(x%8==4 for x in chosen)>=2:
            return
        uncovered += 1
        nonzero += int(not zero)
    visit(1,n,1,())
    return all_sets, uncovered, nonzero

if __name__ == "__main__":
    certificate()
    for n in range(1,9):
        for t in (5,6,7,8):
            count, first = violations(n,t)
            if n<=5:
                assert count==brute(n,t)==violations(n,t,False)[0]
            print(n,t,count,first,flush=True)
    for n, expected in ((6,(4340,20,4)),(7,(61216,32,0))):
        result = eight_projections(n)
        assert result==expected
        print("eight projections", n, result, flush=True)
