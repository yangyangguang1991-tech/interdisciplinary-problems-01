# A composite odd factor defeats a counting bound

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-039](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-039)

At shift nine one obtains at least $\lfloor(n-1)/2\rfloor 2^{n-1}\varphi(2^n+9)$ solutions in the block construction. Johnson has prior work on the composite obstruction.

Write $L=2^k$, $M=L+p$, $p=ab$ with fixed odd $a,b>1$. This obstruction is due to [Jamar Johnson](https://zenodo.org/records/24753024). For each $1\le i<k/2$ take two strings of successive doubles, starting at $b,2^i$ and of lengths $i,k-i$ respectively. For a nonidentity $M$th root $z$, write $U_j(z)=1+\cdots+z^{j-1}$. Since $\gcd(b2^i,M)=1$, the geometric series give
$$
 U_{2^i}(z^b)U_{2^{k-i}}(z^{2^i})
 =\frac{(1-z^{b2^i})(1-z^{-p})}{(1-z^b)(1-z^{2^i})}
 =-z^{-p}U_b(z^{2^i})U_a(z^b).
$$
The negative sign means that adding the translated second box to the first makes every nontrivial Fourier coefficient vanish. Their total cardinality counted with multiplicity is $L+p=M$, so inversion gives one occurrence per residue. In particular the first box has distinct subset sums.

Fold signs via $[x]=\{x,-x\}$ and subtract the doubled multiplicity function from the original by subtracting one unit at $[2x]$ for each weight $[x]$. The two starts $[b],[2^i]$ remain positive and the two terminal doubles $[b2^i],[p]$ are negative. For fixed $a,b$ and large $k$ these are distinct as integers by parity and $a,b>1$, and below $M/2$. A common unit taking split $i$ to split $j$ preserves this difference. If it fixes $[b]$, it is $\pm1$ and $i=j$. Otherwise exchange requires $2^{i+j}\equiv\pm b^2\pmod M$. This is impossible eventually, since $i+j\le k-1$, $2^{i+j}+b^2<M$ and the parities differ. Thus the folded orbits are disjoint and each contains $\varphi(M)/2$ images. Negation of one weight translates all subset sums. No opposite pair or zero occurs, so every folded image supplies $L$ distinct sign choices.

Now $k=n$, $a=b=3$. For $n\le2$ the bound is zero. For $n\ge3$ the four atoms remain distinct up to sign even at small dimensions. The numbers $3,2^i,3\cdot 2^i,9$ are distinct, positive and below $M$. A complementary pair requires an odd sum. The only sums to test pair an even value with $3$ or $9$, and even the largest satisfies $3\cdot2^i+9<M$ because $2^{n-i}\ge4$. Also $2^{i+j}+9<M$. Thus every one of the $\lfloor(n-1)/2\rfloor$ splits contributes $2^{n-1}\varphi(M)$ actual residue sets.

[Source notes and prior work](references.md)
