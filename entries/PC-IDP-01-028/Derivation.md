# A lower bound from free lifts

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-028](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-028)

At fixed shift $2^sp$, $p$ odd, the lift family contributes at least $2^{\binom{s}{2}+(s+1)k}\varphi(2^k+p)/(2h)$ eventually, with $k=n-s$, $h=k$ for $p=1$ and $h=1$ otherwise.

Write $L=2^k$, $M=L+p$ with $p$ positive odd, and $F_j$ for the number of ordinary sets of $k+j$ nonzero residues with distinct subset sums modulo $2^j M$. A repeat, an opposite pair or zero would give a collision. In particular we count actual signs and ignore order.

At level $j\ge1$ put $H=2^{j-1}M$. If $H$ occurs, remove it and reduce modulo $H$. A collision downstairs would give two upstairs sums differing by zero or $H$, and in the second case one adds the removed weight to get equality. Conversely any lower set gives two choices of lift per remaining weight, independently, and the bit at $H$ separates the two sums above each lower sum. Thus this branch gives $2^{k+j-1}F_{j-1}$.

If just one weight is odd, its bit separates parities. Dividing the even weights by two gives precisely a lower set, and any of the $H$ odd residues works. This branch gives $HF_{j-1}$. For $j=1$ the overlap fixes the unique odd weight to be $M$ and costs $F_0$. For $j\ge2$ the overlap fixes a half-modulus weight in the divided set and costs $H2^{k+j-2}F_{j-2}$. For $L>p$ all-even sets are impossible by $2^{k+j}>H$. Call the remaining sets exceptional.

For $M=L+p$ the binary list $B=(1,2,\ldots,2^{k-1})$ (successive powers of two) has subset sums $0,\ldots,L-1$. Multiplication by a unit preserves injectivity and changing a sign translates the subset-sum multiset. Fold each weight by identifying $x$ with $-x$, denoting the resulting class by $[x]$. On this odd modulus each folded solution unfolds to exactly $L$ different sets. For $p=1$, $2^k\equiv-1$ and $2^i\not\equiv\pm1$ for $0<i<k$. Thus the folded binary orbit has size $k$, and a stabilizing unit must send $[1]$ to one of those $k$ positions. Every such unit works, giving stabilizer size $2k$. For fixed $p>1$ and $L>p$, $[2^k]=[p]$ lies outside the list since $1<p<L$ is odd and $2^i+p<M$ for $i<k$. Therefore $[1]$ is the unique position with predecessor absent under doubling. A stabilizer fixes that position, giving just $\pm1$.

Start at level zero with the binary orbit and all of its sign choices. There are $L\varphi(M)/(2h)$ such sets. Take the half-modulus branch alone at each successive level. Projection recovers the preceding set uniquely, so all factors multiply without overcounting. Their product is $2^{sk+s(s-1)/2}$, proving the claimed lower bound, including the empty product for $s=0$.

[Source notes and prior work](references.md)
