"""Certify the decimal inequalities in the two-point optimum using fractions."""
from fractions import Fraction as F


def log_bounds(x):
    # For x>=1, log x=2 atanh((x-1)/(x+1)).
    assert x >= 1
    r = (x - 1) / (x + 1)
    s = sum(2*r**k / k for k in range(1, 281, 2))
    return s, s + 2*r**281 / (281*(1-r*r))


def main():
    f = F
    lo, hi = f('0.6579'), f('0.6580')
    assert (1+1/lo)**3 > 16 > (1+1/hi)**3
    l, u = log_bounds(f(2))
    ml = l + 3*log_bounds(2/(1+hi))[0]
    mu = u + 3*log_bounds(2/(1+lo))[1]
    assert f('1.12')**2 < ml < mu and mu+u < 2
    assert f('0.83')**2 < l < u < f('0.84')**2
    z, Z = f('0.675'), f('0.70')
    s, S = 2*z/(1+z), 2*Z/(1+Z)
    assert f('0.805') < s <= S < f('0.824')
    assert 0 < 2*(1-hi)-S*S <= 2*(1-lo)-s*s < f('0.191')**2 < s*s
    assert 0 < f(1,2)-Z*Z <= f(1,2)-z*z < f('0.211')**2 < (1-Z)**2
    assert s*z >= f('0.54') and S*Z+f('0.191')*f('0.211') < f('0.63')
    # Z(w) decreases to w=2/3. Bound the two powers at w=.54 separately.
    assert f('0.27')**3 < f('0.141')**2
    assert f('0.46')**3 < f('0.313')**2
    assert 2*f('0.141')+f('0.313') < f('0.60')
    assert 2*log_bounds(f(5,3))[0] > 1
    print("All interval and mixed-pair bounds hold.")
    for m, z, branch in [(f('0.5988888'), f('0.68792'), 1), (f(1,10), f(7,10), 2)]:
        p = m/z
        a, c = p*p*(1-z*z), (1-p)**2
        if branch == 1:
            assert a > f('0.39') and c < f('0.017')
            assert a*a*ml > (a+c)**2*u
        else:
            assert a*a*mu < (a+c)**2*l
        print("m =",m,"z =",z,"branch",branch)



def check_obstruction():
    # Rational enclosure by bisection, retaining the error of every logarithm.
    def log_of(x):
        if x >= 1:
            return log_bounds(x)
        a,b=log_bounds(1/x)
        return -b,-a

    def weighted(*pairs):
        lo=hi=0
        for w,(l,h) in pairs:
            lo+=min(w*l,w*h)
            hi+=max(w*l,w*h)
        return lo,hi

    def entropy(x):
        return weighted((-x,log_of(x)),(x-1,log_of(1-x)))

    lo,hi=F('0.6579'),F('0.6580')
    s,S=F('0.805'),F('0.824')
    assert 2*(1-lo)<s*s+(1-s)**2
    assert 0<2*(1-hi)-S*S<=2*(1-lo)-s*s<s*s
    for _ in range(48):
        mid=(lo+hi)/2
        if (1+1/mid)**3>16:
            lo=mid
        else:
            hi=mid
    L=log_of(F(2))
    M=weighted((1,L),(-3,(log_of((1+lo)/2)[0],log_of((1+hi)/2)[1])))
    m,z=F('0.5988888'),F('0.68792')
    p=m/z
    a,b,c,s=p*p*(1-z*z),2*p*(1-p),(1-p)**2,2*z/(1+z)
    assert a*a*M[0]>(a+c)**2*L[1]
    gap=weighted((5*p-6*b,entropy(z)),(-6*a,entropy(s)),(b-6*a*s,L),(a*a/(a+c),M))
    assert F(-109,10**9)<gap[0]<=gap[1]<F(-108,10**9)
    print("Both aligned A rows are probability laws throughout the interval.")
    print("The obstruction is strictly between -109 and -108 in units of 1e-9.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use assertions.")
    main()
    check_obstruction()
