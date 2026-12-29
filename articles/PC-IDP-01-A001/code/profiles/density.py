"""Directed interval calculations for the insertion branch in entry 023."""
from math import comb, factorial

D = 10**92
N = 405
M = 28


class I:
    def __init__(self, lo, hi=None):
        self.lo = lo
        self.hi = lo if hi is None else hi
        assert self.lo <= self.hi

    def __add__(self, other):
        v = interval(other)
        return I(self.lo+v.lo, self.hi+v.hi)
    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, v):
        return self + (-v)

    def __rsub__(self, v):
        return (-self) + v

    def __mul__(self, other):
        if isinstance(other, int):
            return I(min(self.lo*other,self.hi*other),max(self.lo*other,self.hi*other))
        v = interval(other)
        p = [x*y for x in (self.lo,self.hi) for y in (v.lo,v.hi)]
        return I(min(p)//D, -(-max(p)//D))
    __rmul__ = __mul__

    def __truediv__(self, other):
        v = interval(other)
        assert v.lo > 0
        if self.lo >= 0:
            return I(self.lo*D//v.hi, -(-self.hi*D//v.lo))
        return self * I(D**2//v.hi, -(-D**2//v.lo))

    def __rtruediv__(self, other):
        return interval(other)/self


def interval(v):
    if isinstance(v,I):
        return v
    assert isinstance(v,int)
    return I(v*D)


def logratio(b):
    t = sum(interval(2)/((2*k+1)*b**(2*k+1)) for k in range(105))
    return t + I(0,(interval(3)/b**211).hi)


def expt(t):
    assert 0 <= t.lo and t.hi <= D
    v = interval(1)
    for j in range(96,0,-1):
        v = 1+v*t/j
    return v+I(0,(interval(3)/factorial(97)).hi)


log2, log32 = logratio(3),logratio(5)


def integrals(s, moments=False):
    c = interval(1)/(2*expt(s*log2))
    x = interval(1)/expt(s*log32)
    term, coefficient, small = interval(1), interval(1), interval(0)
    for i in range(N):
        small += coefficient/((i+1)*2**i)
        term = -term*(s+i)/(i+1)
        coefficient += term
    small = (c/2)*(small + I(0,(interval(2)/2**N).hi))
    power, high, logtail = x, interval(0), interval(0)
    for j in range(N):
        add = power/(s+j)
        high += add
        if moments:
            logtail += add/(s+j)
        power = (power*2)/3
    high = c*(high + I(0,(3*power/(s+N)).hi))
    if not moments:
        return small+high
    logtail = c*(logtail + I(0,(3*power/(s+N)/(s+N)).hi))
    low, upper = [small], [high]
    mu = log2+high*log32+logtail
    power=x
    for j in range(M):
        low.append((low[-1]+c*(1-power)/(s+j))/2)
        upper.append(upper[-1]-c*power/(s+j))
        power = 2*power/3
        n=j+1
        mu += sum((-1)**k*comb(n,k)*low[k] for k in range(n+1))/n
    mu += I(0,(interval(3)/(2*(M+1)*3**(M+1))).hi)
    t=[low[k]+upper[k] for k in range(M+1)]
    assert t[0].lo <= D <= t[0].hi
    t[0]=interval(1)
    b=[interval(1)]
    rate,term,coef=interval(0),interval(1),interval(1)
    for n in range(1,M+1):
        v=sum((-1)**k * comb(n,k) * t[k]*b[k] for k in range(n))
        b.append(v/(2-(1+(-1)**n)*t[n]))
        assert 0 <= b[-1].lo <= b[-1].hi <= D
        rate += coef*(2-t[n])*b[n]/(n*2**(n-1))
        term = -term*(s+n-1)/n
        coef += term
    rate = c/2*(rate + I(0,(interval(2)/((M+1)*2**M)).hi))
    return mu,rate,rate/mu


def check(name,v,low,high,den):
    assert low*D < den*v.lo <= den*v.hi < high*D, (name,v.lo,v.hi)
    print(name,low,high,'denominator',den)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    l=512*D//1000
    h=513*D//1000
    assert integrals(I(l)).lo>D and integrals(I(h)).hi<D
    for _ in range(190):
        mid=(l+h)//2
        val=integrals(I(mid))
        if val.lo>D:
            l=mid
        elif val.hi<D:
            h=mid
        else:
            raise ArithmeticError('Increase precision')
    gamma=I(l,h)
    mu,f,rho=integrals(gamma,True)
    check('gamma',gamma,51223059202,51223059203,10**11)
    check('mu',mu,226203750,226203751,10**8)
    check('failure probability',f,16638465,16638467,10**8)
    check('density',rho,73555217,73555219,10**9)
    assert 12**513*4**1000 < 15**1000
    assert 2**1026* (46*1026)**1000 < 100000**1000
    assert 2**513*16**1000 < 25**1000
    assert (log2+logratio(9)).lo*10 > 9*D
    assert 12*46*4*10*16000 > 100**3*13*23
    print('Strict gain exceeds 1/16000.')
