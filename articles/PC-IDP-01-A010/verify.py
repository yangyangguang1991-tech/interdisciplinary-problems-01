"""Finite local checks. Run with Python 3.11 or newer, without -O."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, gcd, sqrt
from pathlib import Path
import sys, hashlib
if not __debug__:
    raise SystemExit("Assertions must be enabled.")
HERE=Path(__file__).resolve().parent
def digest():
    f=HERE/'SHA256SUMS'
    if not f.is_file():
        raise FileNotFoundError(f)
    n=0
    for line in f.read_text('ascii').splitlines():
        key,name=line.split('  ',1)
        path=(HERE/name).resolve()
        assert path.is_relative_to(HERE)
        assert hashlib.sha256(path.read_bytes()).hexdigest()==key,name
        n+=1
    print("Verified files",n)

def components(n,edges):
    block=list(range(n))
    for u,v in edges:
        x,y=block[u],block[v]
        block=[x if i==y else i for i in block]
    return block

def sums(row):
    a=[0]
    for v in row:
        a += [u+v for u in a]
    return a

def indicators(row):
    return [x for x in product((0,1),repeat=len(row))]
def test():
    # Direct root equation at integer exponents 3 and 4.
    assert (Q(3,2)**3+Q(1,2)**3)<4<(Q(3,2)**4+Q(1,2)**4)
    a,b=3.,4.
    for _ in range(50):
        m=(a+b)/2
        if 1.5**m+0.5**m>4:
            b=m
        else:
            a=m
    assert 5.35814<a+2<5.35816
    print("Floating approximation to the limiting order",round(a+2,8))

if __name__=="__main__":
    digest()
    test()
