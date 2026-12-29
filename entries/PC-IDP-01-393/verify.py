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
    edges=[(0,4),(0,2),(5,6),(4,6),(3,6),(1,4),(2,6),(1,6)]
    e,f,i=(0,5),(1,3),(3,4)
    def cross(a,b,c):
        u={c[x]for x in a}
        return len(u)==2 and u=={c[x]for x in b}
    left=right=0
    for mask in range(256):
        a=[edge for j,edge in enumerate(edges)if mask>>j&1]
        d=[edge for j,edge in enumerate(edges)if not mask>>j&1]
        c=components(7,a)
        left+=cross(e,i,c)*cross(f,i,components(7,d))
        right+=cross(e,f,c)+cross(e,f,components(7,a+[i]))
    assert (left,right)==(9,6)
    cols=[1,2,4,8,3,5,9,14]
    groups=[Counter()for i in range(4)]
    for mask in range(256):
        span={0}
        for j,v in enumerate(cols):
            if mask>>j&1:
                span|={x^v for x in span}
        r=len(span).bit_length()-1
        groups[(mask&1)+2*(mask>>7)][mask.bit_count()-2*r]+=1
    def mul(a,b):
        c=Counter()
        for i,x in a.items():
            for j,y in b.items():
                c[i+j]+=x*y
        return c
    a,b,c,d=groups
    det=mul(a,d)
    det.subtract(mul(b,c))
    def trim(f):
        k=min(i for i,v in f.items()if v)
        return {i-k:v for i,v in f.items()if v}
    p=[16,-16,-68,-48,-11,-1]
    poly=mul(mul({0:1,1:-1},{0:1,1:2,2:1}),dict(enumerate(p)))
    assert trim(det)==trim(poly),(trim(det),trim(poly))
    F=lambda t:sum(a*t**i for i,a in enumerate(p))
    assert F(Q(34809158,10**8))>0>F(Q(34809159,10**8))
    print("Response counts",left,right,"and binary determinant",trim(det))


def record():
    """Check the identity, scope, source records and local mathematical text."""
    import json
    def content(name):
        return (HERE/name).read_text(encoding="utf-8")
    row = json.loads(content("ENTRY.json"))
    key = row["id"]
    readme = content("README.md")
    proof = content("proof.md")
    tex = content("article.tex")
    if not key.startswith("PC-IDP-01-") or key not in readme or key not in tex:
        raise ValueError("Inconsistent entry identifiers")
    if proof.splitlines()[0] != "# " + row["title"] or readme.splitlines()[0] != proof.splitlines()[0]:
        raise ValueError("Title mismatch for " + key)
    if row["type"] not in readme or row["status"] not in readme:
        raise ValueError("Claim type or status is missing for " + key)
    if not all(flag in readme for flag in row["verification"]):
        raise ValueError("Evidence description is missing for " + key)
    if not row["sources"] or not content("references.md").strip():
        raise ValueError("Missing attribution in " + key)
    if len(proof.splitlines()) < 4 or not proof.splitlines()[2].strip():
        raise ValueError("Missing entry statement in " + key)
    if proof.splitlines()[2].strip() not in readme:
        raise ValueError("The statement differs between the argument and guide in " + key)
    for source in row["sources"]:
        if not (source.get("name") and source.get("url")):
            raise ValueError("Incomplete source description in " + key)
    return key, row["type"], row["status"]

if __name__=="__main__":
    digest()
    key, kind, status = record()
    print(key, kind, status, sep=" / ")
    print("Study example follows. Its scope is limited to the stated calculation.")
    test()
