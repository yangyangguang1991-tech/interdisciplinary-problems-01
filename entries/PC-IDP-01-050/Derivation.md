# The quadratic criterion for odd shifts

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-050](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-050)

For fixed positive odd $p$, the count $C_p(k)$ is $O_p((2^k+p)^2)$ exactly when $p=1$ or $p$ is prime.

Write $L=2^k$, $M=L+p$, $p=ab$ with fixed odd $a,b>1$. This obstruction is due to [Jamar Johnson](https://zenodo.org/records/24753024). For each $1\le i<k/2$ take two strings of successive doubles, starting at $b,2^i$ and of lengths $i,k-i$ respectively. For a nonidentity $M$th root $z$, write $U_j(z)=1+\cdots+z^{j-1}$. Since $\gcd(b2^i,M)=1$, the geometric series give
$$
 U_{2^i}(z^b)U_{2^{k-i}}(z^{2^i})
 =\frac{(1-z^{b2^i})(1-z^{-p})}{(1-z^b)(1-z^{2^i})}
 =-z^{-p}U_b(z^{2^i})U_a(z^b).
$$
The negative sign means that adding the translated second box to the first makes every nontrivial Fourier coefficient vanish. Their total cardinality counted with multiplicity is $L+p=M$, so inversion gives one occurrence per residue. In particular the first box has distinct subset sums.

Fold signs via $[x]=\{x,-x\}$ and subtract the doubled multiplicity function from the original by subtracting one unit at $[2x]$ for each weight $[x]$. The two starts $[b],[2^i]$ remain positive and the two terminal doubles $[b2^i],[p]$ are negative. For fixed $a,b$ and large $k$ these are distinct as integers by parity and $a,b>1$, and below $M/2$. A common unit taking split $i$ to split $j$ preserves this difference. If it fixes $[b]$, it is $\pm1$ and $i=j$. Otherwise exchange requires $2^{i+j}\equiv\pm b^2\pmod M$. This is impossible eventually, since $i+j\le k-1$, $2^{i+j}+b^2<M$ and the parities differ. Thus the folded orbits are disjoint and each contains $\varphi(M)/2$ images. Negation of one weight translates all subset sums. No opposite pair or zero occurs, so every folded image supplies $L$ distinct sign choices.

Write $C_p(k)$ for ordinary sets of $k$ distinct residue weights with injective subset sums at modulus $M=2^k+p$. For $p=1$ the [Cambie, Gao, Kim and Liu](https://arxiv.org/abs/2308.03748) classification gives $C_1(k)=2^{k-1}\varphi(M)/k$. For prime $p$ use [Johnson's odd classification](https://zenodo.org/records/24755355), which gives finitely many templates depending on $p$ in sufficiently large dimension. Each template gives at most $2^k\varphi(M)$ signed dilates. Thus both cases are $O_p(M^2)$.

For composite $p$ the constructed count divided by $M^2$ is at least a positive fixed multiple of $k\varphi(M)/M$. If the distinct prime divisors of $M$ in increasing order are $q_1,\ldots,q_d$, then $q_j\ge2j+1$ and $d\le\log_3 M$. Hence
$$
 \log(M/\varphi(M))=\sum_j\log(1+1/(q_j-1))\le\tfrac12(1+\log d).
$$
Since $d=O_p(k)$, the ratio grows at least as fast as a positive multiple of $\sqrt k$. This proves both implications for odd shifts.

[Source notes and prior work](references.md)
