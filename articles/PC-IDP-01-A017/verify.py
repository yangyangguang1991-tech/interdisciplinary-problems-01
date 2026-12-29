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
    # Three distinct Bernoulli lengths in series.
    for weights in product(range(1,6),repeat=3):
        h=[0]*4
        for seq in product((0,1),repeat=3):
            mass=1
            for i,t in enumerate(seq):
                mass*=weights[i]if t else 6-weights[i]
            h[sum(seq)]+=mass
        tails=[sum(h[j:])for j in range(5)]
        assert all(tails[j]**2>=tails[j-1]*tails[j+1]for j in range(1,4))
    print("Integer tail comparisons on 125 paths")

if __name__=="__main__":
    digest()
    test()
