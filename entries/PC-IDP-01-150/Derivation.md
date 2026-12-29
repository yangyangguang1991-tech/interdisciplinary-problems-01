# A prime-power exponent tile and the remaining converse

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-150](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-150)

## Normalization

Fix nonzero integer coefficients $c=(c_i)_{i=1}^h$ with $h\ge2$. For $A\subset\mathbb Z$ of size $n$, let $S=\sum_i c_iA$, $k_v=\#\{i:c_i=v\}$, $C=\prod_v k_v!$ and $V=\prod_v\binom{n+k_v-1}{k_v}$. Permuting positions with identical signed coefficients gives $V$ input orbits and each orbit gives one output. Thus $V-|S|\ge0$. The approximation error for a union $U$ of at most $K$ finite progressions is $V-|S|+|S\triangle U|$. The budget $K$ stays fixed as $n\to\infty$. See [Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893) and [rectangle blocks](https://doi.org/10.5281/zenodo.25168371) for related formulations.

## Exact construction and its step size

Suppose $|c_i|=gB^{e_i}$ with $g>0$, $B\ge2$ integers and $E=\{e_i\}$ a set of $h$ distinct integers, $\min E=0$, $\max E=L$. Let $E\oplus T=\mathbb Z$ with unique representations. For $m\ge L$ choose $A$ with arbitrary base-$B$ digits only on $T_m=T\cap[0,m]$. Distinct pairs $(i,t)$ use distinct positions $e_i+t$, and every position in $[L,m]$ occurs since its required translating element belongs to $[0,m]$. Therefore $h|T_m|\ge m-L+1$, so $n=B^{|T_m|}$ grows. Replacing a digit $d$ by $B-1-d$ in a negative position contributes a translation independent of the input digits. The sums are all distinct, giving $|S|=V=n^h$. Outside the central range only $[0,L-1]$ and $[m+1,m+L]$ can occur. Fixing those digits leaves one progression of step $gB^L$ and length $B^{m-L+1}$. Thus $K=B^{2L}$ suffices with zero error. The progressions can have gaps even before the common factor $g$ is restored.

## A direct finite tile criterion

For $|E|=p^k$ a nonnegative integer exponent set, write $F(z)=\sum_{e\in E}z^e$. Then $E$ tiles $\mathbb Z$ exactly when $F$ has $k$ distinct prime-power cyclotomic divisors $\Phi_{p^j}$ with $j\ge1$. This is the prime-power case of the integer tiling criterion of Coven and Meyerowitz. Here is a direct argument.

A tiling with minimum exponent zero has periodic complement. The rule $\sum_{e\in E}1_T(x-e)=1$ determines the next bit from the preceding $L$ bits and, since $L\in E$, the earliest from the following $L$. There are finitely many states, so the entire two-sided sequence is periodic. In a period $N$, the complement mask $H$ has $H(1)=N/p^k$. At every nontrivial $N$th root the product $FH$ vanishes by unique covering modulo $N$. In particular each $\Phi_{p^j}$ through $v_p(N)$ divides one of the two masks. Their distinct products divide over the integers by monicity and coprimality over the rationals. Each takes value $p$ at one. Hence $H$ can supply at most $v_p(N)-k$ and $F$ must supply $k$, its maximum possible number.

Conversely let $J$ be the $k$ levels supplied by $F$ and $m=\max J$. Take $H=\prod_{1\le j\le m,\ j\notin J}\Phi_{p^j}$. This is the mask of the unrestricted base-$p$ digits at the missing levels because $\Phi_{p^j}=\sum_{a=0}^{p-1}z^{a p^{j-1}}$. Now $FH$ has total mass $p^m$ and vanishes at every nontrivial $p^m$th root, so Fourier inversion gives one representation per residue. Repeat the complement periodically. The criterion settles the tiling step once a common base and distinct exponents have been obtained. The implication from approximation to these hypotheses is a separate step. See [the transfer argument](Transfer.md) and [the prime-power factorization](Prime-power.md) for the deduction under the stated inputs.

[Sources and related work](references.md)
