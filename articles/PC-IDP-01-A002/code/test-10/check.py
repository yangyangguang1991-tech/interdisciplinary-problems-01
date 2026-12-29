"""Integer checks for the fixed-defect paper. Run with Python 3."""
from collections import Counter
from itertools import combinations
from math import gcd


def subset_counts(weights, modulus):
    counts = Counter([0])
    for weight in weights:
        shifted = {(x + weight) % modulus: count for x, count in counts.items()}
        counts.update(shifted)
    return counts


def character_check(weights, modulus, frequencies):
    counts = subset_counts(weights, modulus)
    total = sum(weights)
    defect = sum(abs(counts[x] - 1) for x in range(modulus))
    excess = 2**len(weights) - len(counts)
    assert defect == modulus - 2**len(weights) + 2*excess
    period = 6*modulus
    for r in frequencies:
        assert r % 6 == 1 and r % modulus
        # Exponents refer to a primitive (6N)-th root. This checks the
        # entire coefficient vector before evaluating that root.
        product = Counter([0])
        for a in weights:
            degree = r*(modulus - 3*a) - modulus
            next_product = Counter()
            for x, c in product.items():
                next_product[(x + degree) % period] += c
                next_product[(x - degree) % period] += c
            product = next_product
        direct = Counter()
        full = Counter()
        errors = Counter()
        for x in range(modulus):
            degree = 3*r*(2*x-total) % period
            direct[degree] += counts[x]
            full[degree] += 1
            errors[degree] += counts[x]-1
        assert +direct == product
        direct.subtract(full)
        assert direct == errors
        # The full character sum vanishes, also at nonprimitive r.
        assert period//gcd(6*r,period) == modulus//gcd(r,modulus) > 1
    return len(counts), defect


def check_examples():
    old = (77,117,137,148,154,157,159,160,161)
    eight = (3,6,11,12,13)
    assert character_check(old,616,(-11,-5,1,7,13,19)) == (512,104)
    assert 3*max(old)<616
    assert character_check(eight,40,(-5,1,7,13)) == (32,8)
    assert 3*max(eight)<40
    assert character_check((1,2,4,7),17,(-5,1,7,13)) == (15,3)
    assert character_check((1,2,4,8),16,(-5,1,7,13)) == (16,0)
    cases = 0
    for n in range(2,5):
        for t in (0,1,2,5):
            modulus = 2**n+t
            for weights in combinations(range(1,min(10,modulus)),n):
                rs = tuple(r for r in (-11,-5,1,7,13) if r % modulus)
                character_check(weights, modulus, rs)
                cases += 1
    print("Coefficient identities for sets:",cases)
    print("Published example:",len(old),616,512,104,max(old))


# Coefficients in Z[rho], with rho=exp(i*pi/3), rho^2=rho-1.
def mul(a,b):
    x,y = a
    u,v = b
    return x*u-y*v, x*v+y*u+y*v


def add_term(poly,key,val):
    x,y = poly.get(key,(0,0))
    poly[key] = x+val[0],y+val[1]


def multiply(p,q):
    result = {}
    for i,a in p.items():
        for j,b in q.items():
            add_term(result,i+j,mul(a,b))
    return {i:a for i,a in result.items() if a != (0,0)}


def signed_product_check(m):
    rho, inverse = (0,1),(1,-1)
    product = {0:(1,0)}
    for j in range(1,m+1):
        sign = (-1)**j
        degree = sign*2**(m-j)
        product = multiply(product,{degree:inverse,-degree:rho})
    # X=exp(i*x/2^m). Multiply by 2i sin(u_m) to clear the denominator.
    minus_rho = (0,-1)
    minus_inverse = (-1,1)
    left_factor = ({1:inverse,-1:minus_rho} if m%2==0
                   else {1:rho,-1:minus_inverse})
    right = {2**m:inverse,-2**m:minus_rho}
    if m%2:
        right = {i:(-a,-b) for i,(a,b) in right.items()}
    assert multiply(product,left_factor)==right


if __name__ == "__main__":
    check_examples()
    for length in range(1,13):
        signed_product_check(length)
    print("Alternating-sign Laurent identities: 1 through 12 factors.")
