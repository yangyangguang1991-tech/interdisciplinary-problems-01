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
    # Two disjoint equal length routes. Exact rational distribution of the minimum.
    trials=0
    for a,b in product(range(1,6),repeat=2):
        t=[sum(comb(3,j)*a**j*(6-a)**(3-j) for j in range(i,4)) for i in range(5)]
        u=[sum(comb(3,j)*b**j*(6-b)**(3-j) for j in range(i,4)) for i in range(5)]
        v=[x*y for x,y in zip(t,u)]
        assert all(v[i]**2>=v[i-1]*v[i+1]for i in (1,2,3))
        trials+=1
    print("Exact tails on independent parallel routes",trials)

if __name__=="__main__":
    digest()
    test()
