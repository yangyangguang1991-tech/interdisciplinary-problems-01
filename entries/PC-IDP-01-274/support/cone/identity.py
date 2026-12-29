"""Coefficient identities for gluing two labeled three-terminal laws."""
from itertools import combinations_with_replacement
from fractions import Fraction as F


def local(values, q):
    n, a, b, c, d = values
    h = 1 - q
    u, s, l = a + b, n + a + b, c + d
    t = s + q * l
    p1, p2, r = a * t, b * t, n * d - c * u
    parent = dict(n=n, a=a, b=b, c=c, d=d, u=u, s=s, l=l, t=t,
                  p=p1, w=p2, r=r, g=p1-h*r, k=p2-h*r,
                  rho=n*d, x=a*c, y=b*c, v=a*b)
    return parent


def oriented(z, m, a, b, q):
    h = 1-q
    x = (a["a"]+a["d"])*b["s"] + (a["u"]+q*a["d"])*b["l"]
    y = (b["b"]+b["d"])*a["s"] + (b["u"]+q*b["d"])*a["l"]
    i = a["b"]*b["a"]
    cov = z*(m+a["a"]*b["b"])-x*y
    assert z*i-h*cov == a["k"]*b["g"]
    assert cov-x*i == (b["a"]*b["s"]*(a["rho"]-a["x"]-a["v"])
                        + b["a"]*b["l"]*(a["b"]*a["n"]+q*a["y"]+q*a["r"])
                        + a["k"]*b["r"])


def half(a, b, q):
    n, x, y, d = a["n"], a["a"], a["b"], a["d"]
    t, g, k = b["rho"], b["x"], b["y"]
    return (a["v"]*(2*t-g-k)
            + (n+q*d)*(x*(t-g)+y*(t-k))
            + n*b["d"]*(x*b["b"]+y*b["a"])
            + x*x*(t-g-b["v"])+y*y*(t-k-b["v"]))


def verify(u, v, q):
    a, b = local(u, q), local(v, q)
    h = 1-q
    f = a["l"]*b["s"]+b["l"]*a["s"]+q*a["l"]*b["l"]
    z = a["s"]*b["s"]+f
    j = a["d"]*b["u"]+a["u"]*b["d"]+q*a["d"]*b["d"]
    k = a["a"]*b["a"]+a["b"]*b["b"]
    i = a["a"]*b["b"]+a["b"]*b["a"]
    cov = j*z-f*(k+j)
    assert cov-f*i == a["r"]*(b["p"]+b["w"])+b["r"]*(a["p"]+a["w"])+q*a["r"]*b["r"]
    assert 2*z*i-h*(cov+f*i) == ((a["p"]+a["w"]-h*a["r"])*(b["p"]+b["w"]-h*b["r"])
                                  - (a["p"]-a["w"])*(b["p"]-b["w"])-h*a["r"]*b["r"])
    assert cov-(k+j)*i == (q*(a["rho"]*b["rho"]-a["x"]*b["x"]-a["y"]*b["y"])
                           + half(a, b, q)+half(b, a, q))
    oriented(z, j, a, b, q)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    inputs = [tuple(int(i == k)+int(j == k) for k in range(5))
              for i, j in combinations_with_replacement(range(5), 2)]
    count = 0
    for a in inputs:
        for b in inputs:
            for k in range(1, 5):
                verify(a, b, F(k, 5))
                count += 1
    print(count, "rational evaluations of five identities passed.")
