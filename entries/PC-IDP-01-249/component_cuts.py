"""Connected-cut checks for Components.md. Use Python 3.11 or later."""
from components import F, combinations, components, local_test, prod, subsets


def partitions(vertices):
    first, rest = vertices[0], vertices[1:]
    for mask in range((1 << len(rest))-1):
        u = (first,)+tuple(v for j,v in enumerate(rest) if mask >> j & 1)
        w = tuple(v for v in rest if v not in u)
        yield u,w


def inner(s, es):
    return tuple((u,v,z) for u,v,z in es if u in s and v in s)


def mass(s, es):
    return sum(prod(v for _,_,v in batch) for batch in subsets(inner(s,es))
               if len(components(s,batch)) == 1)


def main():
    assert __debug__, "Use Python with assertions enabled"
    exact = large = cycles = 0
    for n in range(2,11):
        verts = tuple(range(n))
        for missing in range(n//2+1):
            es = [(i,j) for i,j in combinations(verts,2)
                  if not (i % 2 == 0 and i < 2*missing and j == i+1)]
            if not es:
                continue
            for minimum in (1,3):
                for varied in (False,True):
                    edges = tuple((i,j,F(minimum)+(F((3*i+j)%4,2) if varied else 0))
                                  for i,j in es)
                    budget = F(1) if minimum == 1 else F(1,2)
                    bound = derivative = F(0)
                    for s,t in partitions(verts):
                        if len(components(s,inner(s,edges))) != 1:
                            continue
                        if len(components(t,inner(t,edges))) != 1:
                            continue
                        p = prod(1/(1+v) for i,j,v in edges if (i in s) != (j in s))
                        bound += p
                        if n <= 5:
                            derivative += mass(s,edges)*mass(t,edges)*(1-p)
                    if n <= 5:
                        cnt = local_test(verts, edges, F(2,5))[1]
                        assert derivative == cnt*mass(verts,edges)
                        assert cnt <= min(budget,bound)
                        exact += 1
                    else:
                        large += 1
                    if n != 4 or missing != 2 or minimum == 3:
                        assert bound <= budget
                    else:
                        cycles += 1
    print("Bridge means and cut identities", exact)
    print("Larger cut sums", large)
    print("Special treatment of the four-cycle", cycles)
    print("Exact finite checks only.")


if __name__ == "__main__":
    main()
