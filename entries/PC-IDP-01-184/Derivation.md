# Nine vertices defeat an auxiliary bound

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-184](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-184)

An auxiliary three-terminal coefficient is reported as $-2$ on a nine-vertex graph of cover size five while the actual Rayleigh coefficient is $2$.

## Terminal identities for unrooted forests

Take all acyclic edge sets of a finite undirected multigraph with mass $\prod_{e\in F}w_e$, $w_e\ge0$. Empty forests and isolated vertices count. For terminals numbered zero through three write $Z$ for total mass, $P,R$ for the respective masses of $0\sim1$ and $2\sim3$, and $J$ for their intersection mass. Let $Y$ be the combined mass of the two exact crossing partitions $\{02,13\}$ and $\{03,12\}$, where each pair denotes one block. Put $\Gamma=ZJ-PR$. Adding two marked edges of activities $s,t$ on the respective pairs gives

$$
Z' = Z+s(Z-P)+t(Z-R)+st(Z-P-R+J-Y).
$$

Indeed each pair must initially be disconnected and precisely the two crossing partitions would then close a cycle. Consequently the Rayleigh difference is $ZY-\Gamma$ and the inclusion covariance is $-st(ZY-\Gamma)/(Z')^2$. Negative correlation asks for $\Gamma\le ZY$. The lower bounds $\Gamma\ge PY,RY$ concern a different direction. Write $\succeq0$ for coefficientwise nonnegativity.

## A direct coefficient test

For a square-free monomial on edge set $S$ the coefficient of a product of two mass polynomials is the sum over $T\subseteq S$ of the first event indicator on $T$ times the second on $S\setminus T$, setting cyclic sets to zero. For a general monomial place doubled edges in both colors first. This proves the finite test by multiplication. The procedure enumerates all colorings, including mixed terms omitted by tests on one deterministic partition. No arbitrary-size conclusion follows without a structural reduction.

## Explicit signs on thirteen edges
Take the edge $34$ and the four stars at $5,6,7,8$ with respective neighborhoods $\{0,1,3\},\{0,2,3\},\{0,1,4\},\{0,2,4\}$. Use terminals $0,1,2$ and label the single-pair masses $X_1,X_2,X_3$ in order $01,02,12$. Let $D,C$ denote full separation and connection. In each of $8192$ masks merge the endpoints in the indicated color, rejecting a merger already within a block. On the surviving masks the counts for $DC,X_1X_2,X_1X_3,X_2X_3,DX_3,X_3^2$ are respectively $310,228,28,28,24,4$. Hence the defect $N=DC-\sum_{i<j}X_i X_j$ has coefficient $26$ on the product of all edges. For probes $01,02$ a direct expansion gives Rayleigh difference $DX_3+X_3^2-N$, with coefficient $24+4-26=2$. The auxiliary expression omits the square and has coefficient $24-26=-2$.

For completeness the two probe marginals before insertion are $P=X_1+C$, $R=X_2+C$ and their joint mass is $J=C$. The crossing term from the third single pair is $Y=X_3$. Thus
$$
 \Gamma=ZC-(X_1+C)(X_2+C)=DC+CX_3-X_1X_2,
$$
and $ZY-\Gamma=DX_3+X_3^2-N$. The following code computes ordered color assignments. Swapping the colors is not an identification in a product coefficient.

~~~python
from collections import Counter
edges = [(3,4)] + [(v,j) for v,A in enumerate(
    [(0,1,3),(0,2,3),(0,1,4),(0,2,4)],5) for j in A]
def state(bits):
    c=list(range(9))
    for j,(u,v) in enumerate(edges):
        if (bits >> j) & 1:
            a,b = c[u],c[v]
            if a==b:
                return None
            c=[a if x==b else x for x in c]
    a,b,d=c[:3]
    return 'C' if a==b==d else '1' if a==b else '2' if a==d else '3' if b==d else 'D'
full=(1<<len(edges))-1
freq=Counter((state(bits),state(bits^full)) for bits in range(full+1))
assert [freq[x,y] for x,y in ['DC','12','13','23','D3','33']] == [310,228,28,28,24,4]
~~~

[Source notes and prior work](references.md)
