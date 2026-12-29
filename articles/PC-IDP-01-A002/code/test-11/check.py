"""Exact integer checks for  paper. Standard Python 3.10+."""
from itertools import combinations, product
from math import gcd, prod


def rotate(bits, offset, modulus):
    offset %= modulus
    mask = (1 << modulus) - 1
    return ((bits << offset) & mask) | (bits >> (modulus - offset))


def box_bits(widths, steps, modulus, *, injective):
    bits = 1
    for width, step in zip(widths, steps):
        shifted = bits
        merged = 0
        for digit in range(width):
            if injective:
                assert merged & shifted == 0
            merged |= shifted
            if digit + 1 < width:
                shifted = rotate(shifted, step, modulus)
        bits = merged
    return bits


def subset_bits(weights, modulus, *, injective=False):
    return box_bits([2] * len(weights), weights, modulus, injective=injective)


def partition(lengths, small):
    widths = [1 << k for k in lengths]
    steps = [prod(widths[:j]) * prod(small[j+1:]) for j in range(len(widths))]
    modulus = prod(widths) + prod(small)
    covered = box_bits(widths, steps, modulus, injective=True)
    leftover = box_bits(small, steps, modulus, injective=True)
    leftover = rotate(leftover, -small[0]*steps[0], modulus)
    assert covered & leftover == 0 and covered | leftover == (1 << modulus) - 1
    weights = [step << i for step, k in zip(steps, lengths) for i in range(k)]
    assert subset_bits(weights, modulus, injective=True) == covered
    return modulus, steps, weights


def unsigned(x, modulus):
    return min(x % modulus, (-x) % modulus)


def unit_orbit(weights, modulus):
    return {tuple(sorted(unsigned(u*a, modulus) for a in weights))
            for u in range(1, modulus) if gcd(u, modulus) == 1}


def path_lengths(weights, modulus):
    vertices = {unsigned(a,modulus) for a in weights}
    inv_two = pow(2,-1,modulus)
    starts = [a for a in vertices if unsigned(inv_two*a,modulus) not in vertices]
    lengths = []
    for a in starts:
        length = 0
        while a in vertices:
            length += 1
            assert length <= len(vertices)
            a = unsigned(2*a,modulus)
        lengths.append(length)
    assert sum(lengths) == len(vertices)
    return sorted(lengths)


def count_examples():
    for n in range(5,13):
        modulus = (1 << n) + 9
        seen = set()
        for k in range(1,n):
            _,_,weights = partition([k,n-k],[3,3])
            if 2*k < n:
                assert path_lengths(weights,modulus) == [k,n-k]
                if n <= 9:
                    orbit = unit_orbit(weights,modulus)
                    phi = sum(gcd(j,modulus)==1 for j in range(modulus))
                    assert len(orbit) == phi//2 and seen.isdisjoint(orbit)
                    seen.update(orbit)
    for small in ((3,3,3),(3,5,3),(3,5,7)):
        for lengths in product(range(1,4),repeat=3):
            partition(lengths,small)
    _,_,weights = partition([2,3],[3,3])
    modulus = 41
    children = set()
    for signs in product((0,1),repeat=len(weights)):
        child = tuple(sorted([modulus]+[a+b*modulus for a,b in zip(weights,signs)]))
        assert subset_bits(child,2*modulus,injective=True).bit_count()==64
        children.add(child)
    assert len(children)==32
    print("Two- and three-block partitions, unit orbits and even lifts passed.")


def rounding_checks():
    for r,k in ((2,7),(4,8),(6,5)):
        B,q,p = 8,7,15
        m = 3*r
        modulus,_,raw = partition([3]*r,[q]*r)
        s = pow(pow(q,r-1,p),-1,p)
        lam, remainder = divmod(s*modulus+1,p)
        assert remainder==0 and gcd(lam,modulus)==1
        base = [unsigned(lam*a,modulus) for a in raw]
        assert max(base)*2*p <= (B+1)*modulus
        assert subset_bits(base,modulus,injective=True).bit_count()==1<<m
        h = 1<<k
        for t in (0,1,5):
            target = (1<<(m+k))+t
            # Round target*a/modulus to a nearest integer, with exact integers.
            high = [(2*target*a+modulus)//(2*modulus) for a in base]
            weights = [1<<j for j in range(k)]+high
            assert len(set(weights))==m+k and min(high)>h//2
            size = subset_bits(weights,target).bit_count()
            lower = (1<<m)*min(h,target//modulus-m)
            assert 0 < lower <= size <= 1<<(m+k)
            print("padding",m,k,t,modulus,max(base),size,lower)


def exact_determinant(matrix):
    a = [row[:] for row in matrix]
    previous = 1
    sign = 1
    for k in range(len(a)-1):
        if a[k][k] == 0:
            i = next((i for i in range(k+1,len(a)) if a[i][k]),None)
            if i is None:
                return 0
            a[k],a[i] = a[i],a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                num = pivot*a[i][j]-a[i][k]*a[k][j]
                a[i][j],rem = divmod(num,previous)
                assert rem==0
        previous = pivot
    return sign*a[-1][-1]


def five_holes(n):
    modulus = (1<<n)+5
    reduced = 0
    classes = set()
    detected_shapes = set()

    def visit(start,chosen,bits):
        nonlocal reduced
        if len(chosen)==n:
            reduced += 1
            orbit_id = min(unit_orbit(chosen,modulus))
            center = sum(chosen)*pow(2,-1,modulus)%modulus
            holes = {(x-center)%modulus for x in range(modulus) if not bits>>x&1}
            offsets = sorted({unsigned(x,modulus) for x in holes if x})
            assert len(holes)==5 and 0 in holes and len(offsets)==2
            assert gcd(*offsets,modulus)==1
            assert all(gcd(a,modulus)<=5 for a in chosen)
            shape = min(unit_orbit(offsets,modulus))
            if orbit_id not in classes and n<=5:
                matrix = [[int((i-j)%modulus in holes) for j in range(modulus)]
                          for i in range(modulus)]
                predicted = 5 << sum(gcd(a,modulus)-1 for a in chosen)
                assert abs(exact_determinant(matrix))==predicted
            classes.add(orbit_id)
            detected_shapes.add(shape)
            return
        max_first = modulus//2-(n-len(chosen)-1)
        for a in range(start,max_first+1):
            shifted = rotate(bits,a,modulus)
            if not shifted & bits:
                visit(a+1,chosen+(a,),bits|shifted)

    visit(1,(),1)
    if n>=6:
        assert len(classes)==len(detected_shapes)
    print("five holes",n,modulus,reduced,len(classes),reduced*(1<<n))
    return reduced,len(classes)


if __name__=="__main__":
    count_examples()
    rounding_checks()
    expected = [(3,1),(6,2),(12,2),(18,3),(54,3),(66,3)]
    assert [five_holes(n) for n in range(1,7)]==expected
    for n in range(4,12):
        modulus=1<<n
        weights=[1<<j for j in range(1,n)]+[6]
        assert subset_bits(weights,modulus).bit_count()==modulus//2
    print("All integer checks passed.")
