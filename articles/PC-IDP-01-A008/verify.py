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
    points={(0,0),(0,2),(6,6),(6,8),(1,0),(1,6),(3,2),(3,8)}
    assert [max(x for x,v in points if v==y)-min(x for x,v in points if v==y) for y in (0,2,6,8)]==[1,3,5,3]
    for a in range(1,20,2):
        for b in range(2,20,2):
            t=b&-b
            assert len({(e+j)% (2*t) for e in (0,a,b,a+b)for j in range(0,t,2)})==2*t
    print("Eight-point gaps and ninety cyclic complements")

if __name__=="__main__":
    digest()
    test()
