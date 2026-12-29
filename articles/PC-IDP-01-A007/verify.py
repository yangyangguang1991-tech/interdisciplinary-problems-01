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
    # Two spins at zero field with E(XY)=g.
    for i in range(11):
        g=Q(i,10)
        law=[(x,y,(1+x*y*g)/4) for x,y in product((-1,1),repeat=2)]
        assert sum(p for x,y,p in law)==1
        e=sum(x*y*p for x,y,p in law)
        u4=sum(x*x*y*y*p for x,y,p in law)-1-2*e*e
        assert -u4/2==g*g
    print("Eleven exact repeated-site cumulant identities")

if __name__=="__main__":
    digest()
    test()
