"""Count every excess up to 32, including all pre-stabilization dimensions."""
from math import gcd


def table():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    rows = [[0]*33 for _ in range(11)]

    def extend(n, last, total, bits):
        excess = total + 1 - (1 << n)
        if n and excess <= 32:
            rows[n][excess] += 1
        if n == 10:
            return
        if n >= 7:
            # The coordinate bound at n+1>=8 forces nonnegative displacement.
            if excess > 32:
                return
            lo = max(last + 1, 1 << n)
            hi = (1 << n) + 32 - excess
        else:
            # Any prefix of a relevant tuple of length at most seven
            # must still allow room for strictly increasing later weights.
            lo = last + 1
            hi = max(((1 << j) - 1 + 32 - total - (j-n)*(j-n-1)//2)//(j-n)
                     for j in range(n+1,8))
        for x in range(lo,hi+1):
            shifted = bits << x
            if not (bits & shifted):
                extend(n+1,x,total+x,bits | shifted)

    extend(0,0,0,1)
    for n in range(1,11):
        print("Dimension",n,*rows[n])
    last = [1+max([0]+[n for n in range(1,10) if rows[n][h]!=rows[10][h]])
            for h in range(33)]
    print("Indices",*last)
    expected = [1,1,3,2,4,3,5,6,6,7,6,7,7,8,7,8,8,
                8,8,8,8,9,8,9,9,9,9,9,9,9,9,9,10]
    assert last == expected
    seen=set()
    for seed in range(1,33):
        if gcd(seed,33) != 1:
            continue
        orb = tuple(sorted(min((seed<<k)%33,(-seed<<k)%33) for k in range(5)))
        seen.add(orb)
    print("Orbits at 33",sorted(seen))
    assert sorted(sum(o) for o in seen)==[31,49]

def extra():
    # Use only bit masks in this test. Test all the new witnesses in
    # the first two full dyadic blocks, including the isolated values.
    count=0
    for r in (6,7):
        hmax=1<<r
        for n,hs in [(2*r-2, [3*hmax//4-3]+list(range(3*hmax//4,hmax+1))),
                     (2*r-3, list(range(hmax//2+1,3*hmax//4)))]:
            for h in hs:
                if h == 3*hmax//4-3 and n==2*r-2:
                    m=r-r%2
                    t=1<<m
                    low=sorted([3<<i for i in range(m-2)]+[t//4+1,t//2-1])
                    ds=[1]*(n-m)
                else:
                    m=n-r+2
                    t=1<<m
                    diff=h-t//2-(1<<(n-m))
                    bit=int(diff>0)
                    low=[1<<i for i in range(m-2)]+[t//2+bit,3*t//4+1]
                    ds=[1+(((diff-bit)>>(n-m-1-i))&1)for i in range(n-m)]
                e=0
                vals=low[:]
                for i,s in enumerate(ds):
                    vals.append((t<<i)+e+s)
                    e=2*e+s
                assert len(vals)==n and all(x<y for x,y in zip(vals,vals[1:]))
                assert sum(vals)==(1<<n)-1+h,(r,n,h,vals)
                b=1
                for a in vals:
                    y=b<<a
                    assert not (b&y),(r,n,h,vals)
                    b |= y
                for cut in range(n+1):
                    if {x&-x for x in vals[:cut]} != {1<<i for i in range(cut)}:
                        continue
                    d=0
                    for i in range(cut,n):
                        step=vals[i]-(1<<i)
                        if step<=0 or step<d:
                            break
                        d+=step
                    else:
                        raise AssertionError((h,cut,vals))
                count+=1
    print("Additional witnesses",count)

if __name__ == "__main__":
    extra()
    table()
