"""Rational tests of the two branches in the size bound."""
from fractions import Fraction as F
from math import factorial

def main():
    lo=sum(F(1,factorial(i)) for i in range(6))
    hi=lo+F(7,6*factorial(6))
    assert 7<lo**2 and hi<F(68,25) and (2*hi-1)**2<20
    assert 156**2-4*35*364<0
    trials=[0,0]
    for d in range(1,202):
        assert 8*d<=(d+2)**2
        assert F(56,13)*d*d+40*d<=7*(d+2)**2
        for j in range(1,201):
            y=F(j,400)
            if d*y>=1:
                assert (1+d*y)**2<=y*(1-y)*(d+2)**2
                trials[0]+=1
            else:
                assert (F(28,13)*d*d*y+20*d*y)<=7*(d+2)**2*y*(1-y)
                trials[1]+=1
    print('Degrees 1 through 201 and attachment fractions j/400 for j=1,...,200.')
    print('Cases with d*y >= 1:',trials[0])
    print('Cases with d*y < 1:',trials[1])
    assert sum(trials)==40200
if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    main()
