# An arithmetic reduction through arity twenty-three

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-138](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-138)

## Normalization

Fix nonzero integer coefficients $c=(c_i)_{i=1}^h$ with $h\ge2$. For $A\subset\mathbb Z$ of size $n$, let $S=\sum_i c_iA$, $k_v=\#\{i:c_i=v\}$, $C=\prod_v k_v!$ and $V=\prod_v\binom{n+k_v-1}{k_v}$. Permuting positions with identical signed coefficients gives $V$ input orbits and each orbit gives one output. Thus $V-|S|\ge0$. The approximation error for a union $U$ of at most $K$ finite progressions is $V-|S|+|S\triangle U|$. The budget $K$ stays fixed as $n\to\infty$. See [Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893) and [rectangle blocks](https://doi.org/10.5281/zenodo.25168371) for related formulations.

## Exact construction and its step size

Suppose $|c_i|=gB^{e_i}$ with $g>0$, $B\ge2$ integers and $E=\{e_i\}$ a set of $h$ distinct integers, $\min E=0$, $\max E=L$. Let $E\oplus T=\mathbb Z$ with unique representations. For $m\ge L$ choose $A$ with arbitrary base-$B$ digits only on $T_m=T\cap[0,m]$. Distinct pairs $(i,t)$ use distinct positions $e_i+t$, and every position in $[L,m]$ occurs since its required translating element belongs to $[0,m]$. Therefore $h|T_m|\ge m-L+1$, so $n=B^{|T_m|}$ grows. Replacing a digit $d$ by $B-1-d$ in a negative position contributes a translation independent of the input digits. The sums are all distinct, giving $|S|=V=n^h$. Outside the central range only $[0,L-1]$ and $[m+1,m+L]$ can occur. Fixing those digits leaves one progression of step $gB^L$ and length $B^{m-L+1}$. Thus $K=B^{2L}$ suffices with zero error. The progressions can have gaps even before the common factor $g$ is restored.

## Scope of the reverse implication

Let $r$ be the affine rank of the prime valuation vectors of the magnitudes, $d$ the number of distinct active directions. Assume the analytic mask reduction rules out repetitions and gives $r+1\le d\le\Omega(h)$ for $r\ge2$, where $\Omega$ counts prime factors with multiplicity. The lower bound uses exclusion of a product with two independent one-dimensional classes. The upper bound needs every counted direction to consume at least one prime factor of the mass. Then $h$ needs at least three prime factors. For $h\le23$, a smallest prime of at least three gives $h\ge27$. Removing a two leaves at most eleven, whose composite possibilities are $4,6,8,9,10$. This gives exactly $8,12,16,18,20$. Only sixteen has four prime factors, so the other four require $r=2,d=3$. Sixteen allows $(r,d)=(2,3),(2,4),(3,4)$.

Rank zero is excluded by distinctness. In rank one divide an integral direction by the gcd of its coordinates. Every integral difference on that line is an integer multiple by Bezout's identity. Orient the direction so its prime product $R$ is greater than one. Subtracting the smallest scalar parameter expresses the magnitudes as $gR^e$ for $R$ rational. Integrality of $R$ and tiling of the exponents require the rational-base implication in [Johnson](https://doi.org/10.5281/zenodo.25138893) with its applicable progression hypotheses. This leaves the five higher-rank exclusions as separate mathematical requirements. The arithmetic count alone does not establish the full classification.

[Sources and related work](references.md)
