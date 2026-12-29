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
    pairs=[(i,j,26 if i!=2 else 10)for i in (0,1,2)for j in (3,4,5)]
    pairs+=[(6,i,909 if i!=2 else 39)for i in (0,1,2)]+[(7,i,265)for i in (3,4,5)]
    totals=[0]*4
    assert sum(l for _,_,l in pairs)==2838
    for mask in range(1<<15):
        a=[]
        w=1
        for i,(x,y,l) in enumerate(pairs):
            if mask>>i&1:
                a.append((x,y))
            else:
                w*=l
        for s in range(4):
            extra=([(0,1)] if s&1 else [])+([(6,7)] if s&2 else [])
            if len(set(components(8,a+extra)))==1:
                totals[s]+=w
    assert totals[0]*totals[3]-totals[1]*totals[2]==13251640757344108385839389535680
    print("Connected spanning counts",totals)

if __name__=="__main__":
    digest()
    test()
