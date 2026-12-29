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
    counts=[]
    for n in range(1,6):
        total=2**n-1
        def gen(rem,d,start=1):
            if d==0:
                if rem==0:
                    yield ()
                return
            for i in range(start,(rem-d*(d-1)//2)//d+1):
                for tail in gen(rem-i,d-1,i+1):
                    yield (i,)+tail
        ok=[v for v in gen(total,n) if len(set(sums(v)))==2**n]
        assert ok==[tuple(2**i for i in range(n))]
        counts.append(len(ok))
    print("Zero-excess counts, dimensions 1 to 5",counts)

if __name__=="__main__":
    digest()
    test()
