# Primitive dependence and the lattice used for grouping

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-146](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-146)

## Relation and support

Take $r+1$ integer direction columns of rank $r$ and select $r$ independent rows to form $A$. For the $j$th coordinate take $c_j=(-1)^j\det A_{\widehat j}$. Laplace expansion after adjoining a repeated row gives $Ac=0$, and at least one entry is nonzero by rank. The discarded rows lie in the same span. Divide by the gcd of the nonzero entries to obtain a primitive vector $c'$. The rational kernel has dimension one, and any rational multiple of $c'$ with integral coordinates has integral multiplier by Bezout's identity. Thus the full integral kernel is $\mathbb Z c'$. Full support is equivalent to every deletion retaining rank $r$.

## Grouping a finite support

Let $D$ be the full direction matrix and $L=D\mathbb Z^{r+1}$. For a Smith decomposition $UDV=\operatorname{diag}(d_1,\ldots,d_r,0,\ldots)$ with unimodular changes, two positions $x,y$ lie in the same coset of $L$ exactly when $U(x-y)$ is divisible coordinatewise by $d_i$ in the first $r$ coordinates and zero in the rest. This follows by solving for $V^{-1}$ times the integer coefficient vector. In a fixed coset choose one representative and lift its differences using these equations. All lifts differ by multiples of $c'$, so any identity on the original positions must be checked modulo this relation. Testing membership in the rational span alone would merge distinct cosets, already for the one-dimensional sublattice $2\mathbb Z$. This calculation isolates one dependence. It does not exclude every high-rank configuration.

[Sources and related work](references.md)
