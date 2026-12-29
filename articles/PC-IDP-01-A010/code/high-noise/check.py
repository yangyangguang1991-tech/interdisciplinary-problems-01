"""Integer checks for the two high-noise comparisons."""
from fractions import Fraction as F
from itertools import product

def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    assert F(5,2)**3>15
    assert 10**47*3**300>4**300
    assert 9**100*3**50*10 < 16**100
    assert F(5,2)**51 < F(17,10)**100
    assert F(2,5)**100 < F(1,4)**100*F(8,5)**151
    assert F(3,2)**27>F(391,100)**8 and F(1,2)**27>F(9,100)**8
    assert 2**27<11**8
    print("Moment comparisons and exponent brackets verified")
    for n in (2,3):
        N=2**n
        xx=list(product((-1,1),repeat=n))
        weight=[[101**(n-(i^j).bit_count())*99**((i^j).bit_count()) for i in range(N)]for j in range(N)]
        den=200**n
        candidates=set()
        for i in range(n):
            for j in range(i):
                for a,b,c in product((-1,1),repeat=3):
                    candidates.add(tuple(c*(1+a*x[i]+b*x[j]-a*b*x[i]*x[j])//2 for x in xx))
        dictators={tuple(t*x[i] for x in xx) for i in range(n) for t in (-1,1)}
        for q in [5,6]:
            def K(s):
                return (den+s)**q+(den-s)**q
            def score(f):
                mu=sum(f)*den//N
                return sum(K(sum(a*b for a,b in zip(row,f))) for row in weight)-N*K(mu)
            results={f:score(f) for f in product((-1,1),repeat=N)}
            win=max(results.values())
            top={f for f,t in results.items() if t==win}
            assert top==(dictators if q==5 else candidates)
            print(n,q,len(results),len(top))
    print("PASS rho=1/100, unrestricted means")
if __name__=="__main__":main()
