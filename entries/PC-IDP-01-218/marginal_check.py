"""Four marginal comparisons by exact terminal sums and interpolation."""
from fractions import Fraction as R
from itertools import product


def local(tab, b):
    A, x, y, z, c = tab
    s = x+y
    u = A+b*s
    v = u+z+b*c
    g = A*c-z*s
    d = g-x*y
    ell, k = x*v-(b-1)*g, y*v-(b-1)*g
    Q = x*x+y*y
    return s,u,v,g,d,ell,k,Q,ell+k-b*Q


def check(one, two, b):
    t = b-1
    A,X,Y,Z,C = one
    a,x,y,z,c = two
    S,U,V,G,D,L,K,Q,F = local(one,b)
    s,u,v,g,d,l,k,r,f = local(two,b)
    T = X*y+Y*x
    mass = b*V*v-t*U*u
    root = mass-U*u
    joint = b**3*(S*c+s*C+C*c)
    mark = joint+b*b*(X*x+Y*y)
    cross = b*b*T
    values = []
    for test in (root,mark):
        lower = joint*mass-root*mark-cross*test
        upper = 2*cross*mass-(t/b)*(joint*mass-root*mark+cross*test)
        values.extend((lower/b**3,upper/b**2))
    e = b*(Q*g+r*G)
    m = b*(Q*d+r*D)+T*(root-joint)/b
    for i,h in enumerate((e,m)):
        assert values[2*i] == (1+4*t)*G*g+F*g+f*G+h
        assert values[2*i+1] == 2*(L*k+K*l)+t*((F-G)*g+f*G+h)
    rem = Z*(a+b*c)+z*(A+b*C)+Z*z+b*(C*a+c*A)
    assert (F-G)*g+f*G+m == ((F-G)*g+b*Q*d+T*rem+(l+k)*D+b*T*Z*s
                              +(f+b*z*s)*X*Y+b*z*(y*X*X+x*Y*Y))
    return values


def triangle(x,y,z):
    return 1,x,y,z,x*y+x*z+y*z+x*y*z


def coefficients(two,b):
    # In each first-side activity the degree is at most two.
    grid = list(product(range(3), repeat=3))
    vals = {pt:check(triangle(*pt),two,b) for pt in grid}
    for axis in range(3):
        for pt in grid:
            if pt[axis]:
                continue
            i,j,k = [pt[:axis]+(v,)+pt[axis+1:] for v in range(3)]
            row = list(zip(vals[i],vals[j],vals[k]))
            vals[j] = [(4*y-3*x-z)/R(2) for x,y,z in row]
            vals[k] = [(x+z-2*y)/R(2) for x,y,z in row]
    return vals


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    count = 0
    for b in (R(5,4),R(2),R(4),R(10)):
        for pt in product((0,R(1,4),1,3), repeat=3):
            table = coefficients(triangle(*pt),b)
            assert all(min(row)>=0 for row in table.values())
            count += 4*len(table)
    print("Triangle coefficient comparisons",count)
    # Formal symmetric table, all three incident differences zero.
    a = R(1,4)
    table = 1,a,a,a,R(19,32)
    s,u,v,g,d,l,k,r,f = local(table,R(4))
    assert l == k == 0 and f == -4*a*s < 0
    assert all(min(row)>=0 for row in coefficients(table,R(4)).values())
    bad = 1,a,a,0,R(3,8)
    bracket = coefficients(bad,R(4))[1,1,0][3]/3
    assert bracket == -R(1,8)
    print("Formal obstruction, mixed coefficient of the bracket",bracket)
