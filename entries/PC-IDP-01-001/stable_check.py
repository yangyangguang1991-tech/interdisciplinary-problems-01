"""Stable templates checked in two coordinates. Python 3.11 or newer."""
from functools import lru_cache

def words(h,j=0):
    if (2<<j)>h:
        yield ()
        return
    for a in range((h>>(j+1))+1):
        for tail in words(h-(a<<(j+1)),j+1):
            yield (a,)+tail

def stable(h):
    m=4+(max(1,h)-1).bit_length()
    total=0
    for w in words(h):
        block=[(1+2*a)<<j for j,a in enumerate(w+(0,)*(m-len(w)))]
        c=sum(block)+1-(1<<m)
        # Double sumset as a bitset. The two shifts use the previous state.
        D=1
        for a in block:
            D=D|(D<<a)|(D<<(2*a))
        def allowed(x):
            return x<0 or not ((D>>x)&1)
        @lru_cache(None)
        def parts(z):
            if z==h:
                return 1
            return sum(parts(z+d) for d in range(1,h-z+1) if allowed(z-1-d))
        # Direct multiplication by successive dilates of the translation series.
        m0=h-c
        a=[1]+[0]*m0
        power=1
        while power<=m0:
            b=[0]*(m0+1)
            for s in range(1+m0//power):
                if allowed(c-1-s):
                    for i in range(m0-power*s+1):
                        b[i+power*s]+=a[i]
            power*=2
            a=b
        assert a[m0]==parts(c)
        total+=a[m0]
    return total

def direct(n,h):
    def extend(left,lower,rem,S):
        if not left:
            return int(rem==0)
        if rem+S.bit_length()<(1<<n):
            return 0
        count=0
        upper=(rem-left*(left-1)//2)//left
        for x in ([rem] if left==1 else range(lower,upper+1)):
            if x>=lower and not (S&(S<<x)):
                count+=extend(left-1,x+1,rem-x,S|(S<<x))
        return count
    return extend(n,1,2**n-1+h,1)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    v=[stable(h) for h in range(33)]
    assert v[:9]==[1,1,3,2,7,5,11,7,21],v[:9]
    print("Stable counts, excess 0 through 32")
    print(*v)
    for n in range(1,6):
        print("Direct enumeration at length",n,*[direct(n,h) for h in range(9)])
