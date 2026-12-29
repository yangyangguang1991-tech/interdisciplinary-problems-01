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
    trials=0
    for edge in combinations(combinations(range(5),2),5):
        score=0
        def mass(mask):
            block=components(5,[e for j,e in enumerate(edge)if mask>>j&1])
            if len(set(block))+mask.bit_count()!=5:
                return (0,)*6
            a,b,c,d=block[:4]
            x=a==b
            u=c==d
            y=int(a==c and b==d and a!=b)
            z=int(a==d and b==c and a!=b)
            return 1,x,u,x*u,y+z,y-z
        for mask in range(32):
            Z,P,R,J,Y,V=mass(mask)
            z,p,r,j,y,v=mass(31-mask)
            score+=Z*y-Z*j+P*r-V*v
        trials+=1
        if score==-2:
            print("Five-edge coefficient -2",edge)
            return
    raise ArithmeticError("Missing five-edge witness")

if __name__=="__main__":
    digest()
    test()
