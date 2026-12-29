# A five-vertex obstruction to a squared correction

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-188](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-188)

Subtracting the square of the difference of the two crossing weights from the forest Rayleigh difference can give coefficient $-2$ on a five-edge monomial.

## Terminal identities for unrooted forests

Take all acyclic edge sets of a finite undirected multigraph with mass $\prod_{e\in F}w_e$, $w_e\ge0$. Empty forests and isolated vertices count. For terminals numbered zero through three write $Z$ for total mass, $P,R$ for the respective masses of $0\sim1$ and $2\sim3$, and $J$ for their intersection mass. Let $Y$ be the combined mass of the two exact crossing partitions $\{02,13\}$ and $\{03,12\}$, where each pair denotes one block. Put $\Gamma=ZJ-PR$. Adding two marked edges of activities $s,t$ on the respective pairs gives

$$
Z' = Z+s(Z-P)+t(Z-R)+st(Z-P-R+J-Y).
$$

Indeed each pair must initially be disconnected and precisely the two crossing partitions would then close a cycle. Consequently the Rayleigh difference is $ZY-\Gamma$ and the inclusion covariance is $-st(ZY-\Gamma)/(Z')^2$. Negative correlation asks for $\Gamma\le ZY$. The lower bounds $\Gamma\ge PY,RY$ concern a different direction. Write $\succeq0$ for coefficientwise nonnegativity.

## A direct coefficient test

For a square-free monomial on edge set $S$ the coefficient of a product of two mass polynomials is the sum over $T\subseteq S$ of the first event indicator on $T$ times the second on $S\setminus T$, setting cyclic sets to zero. For a general monomial place doubled edges in both colors first. This proves the finite test by multiplication. The procedure enumerates all colorings, including mixed terms omitted by tests on one deterministic partition. No arbitrary-size conclusion follows without a structural reduction.

## A square-free obstruction already present before subtraction
Use terminals $0,1,2,3$ and one more vertex $4$, with edges $03,04,13,14,24$. Let $M$ be their product. In the coefficient of $ZJ$ the joint color must connect all terminals, since disjoint $01,23$ paths do not exist. It must use $24$ and any three of the four edges of the cycle $0,3,1,4,0$. This yields four choices. Every path joining $2$ to $3$ uses $24$ and passes through $0$ or $1$, using one edge from each possible simple $01$ path. Consequently $[M]PR=0$. The exact crossing configurations are $\{04,24,13\}$ and $\{03,14,24\}$, each with an acyclic complement. Both require $24$, so every product of two crossing masses has zero coefficient at $M$. Thus $[M]\,(ZY-\Gamma)=2-4=-2$ and the squared correction leaves this value unchanged. This example also rules out coefficientwise nonnegativity of the bare difference. A negative coefficient alone gives no sign conclusion at positive activities.

For this support the simple $01$ paths are $0,3,1$ and $0,4,1$. A $23$ path is either $2,4,0,3$ or $2,4,1,3$, and each meets both $01$ paths in an edge. This rules out the complementary color assignment in $PR$. Each exact crossing needs edge $24$ and one endpoint of the four-cycle adjacent to each of $3,4$. The square-free coefficient in the square correction therefore vanishes because $24$ would have to occur twice. The obstruction concerns coefficientwise positivity only.

## Exact arithmetic

Run the following block with Python 3.11 or later and assertions enabled. It uses only the standard library.

~~~python
"""Check the full square-free coefficient for the five-edge forest example."""
from itertools import combinations
edges=[(0,3),(0,4),(1,3),(1,4),(2,4)]
def parts(mask):
    comp=list(range(5))
    for i,(s,t) in enumerate(edges):
        if mask>>i & 1:
            a,b=comp[s],comp[t]
            if a==b:
                return None
            comp=[a if j==b else j for j in comp]
    a,b,c,d=comp[:4]
    return [1,int(a==b),int(c==d),int(a==b and c==d),
            int(a==c and b==d and a!=b),int(a==d and b==c and a!=b)]
tables=[parts(m) or [0]*6 for m in range(32)]
def coeff(i,j):
    return sum(tables[m][i]*tables[31-m][j] for m in range(32))
zy=coeff(0,4)+coeff(0,5)
zj=coeff(0,3)
pr=coeff(1,2)
square=coeff(4,4)+coeff(5,5)-2*coeff(4,5)
assert (zy,zj,pr,square)==(2,4,0,0)
print("ZY ZJ PR square residual",zy,zj,pr,square,zy-zj+pr-square)
~~~

[Source notes and prior work](references.md)
