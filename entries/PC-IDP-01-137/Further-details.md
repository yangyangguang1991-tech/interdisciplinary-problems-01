# Four powers with arbitrary positive exponents

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-137](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-137)

## Normalization

Fix nonzero integer coefficients $c=(c_i)_{i=1}^h$ with $h\ge2$. For $A\subset\mathbb Z$ of size $n$, let $S=\sum_i c_iA$, $k_v=\#\{i:c_i=v\}$, $C=\prod_v k_v!$ and $V=\prod_v\binom{n+k_v-1}{k_v}$. Permuting positions with identical signed coefficients gives $V$ input orbits and each orbit gives one output. Thus $V-|S|\ge0$. The approximation error for a union $U$ of at most $K$ finite progressions is $V-|S|+|S\triangle U|$. The budget $K$ stays fixed as $n\to\infty$. See [Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893) and [rectangle blocks](https://doi.org/10.5281/zenodo.25168371) for related formulations.

## Exact construction and its step size

Suppose $|c_i|=gB^{e_i}$ with $g>0$, $B\ge2$ integers and $E=\{e_i\}$ a set of $h$ distinct integers, $\min E=0$, $\max E=L$. Let $E\oplus T=\mathbb Z$ with unique representations. For $m\ge L$ choose $A$ with arbitrary base-$B$ digits only on $T_m=T\cap[0,m]$. Distinct pairs $(i,t)$ use distinct positions $e_i+t$, and every position in $[L,m]$ occurs since its required translating element belongs to $[0,m]$. Therefore $h|T_m|\ge m-L+1$, so $n=B^{|T_m|}$ grows. Replacing a digit $d$ by $B-1-d$ in a negative position contributes a translation independent of the input digits. The sums are all distinct, giving $|S|=V=n^h$. Outside the central range only $[0,L-1]$ and $[m+1,m+L]$ can occur. Fixing those digits leaves one progression of step $gB^L$ and length $B^{m-L+1}$. Thus $K=B^{2L}$ suffices with zero error. The progressions can have gaps even before the common factor $g$ is restored.

## A tiling extension without coprimality

For distinct positive $a,b$, the exponent set $E=\{0,a,b,a+b\}$ tiles the integers precisely when $v_2(a)\ne v_2(b)$. For unequal valuations write $r=v_2(a)<s=v_2(b)$ after swapping. In modulus $2^{s+1}$ choose arbitrary bits at every index other than $r,s$ and use $a,b$ as the two remaining binary choices. Any two distinct selections differ by a sum of signed terms of distinct valuations. The least valuation term cannot cancel modulo $2^{s+1}$. All $2^{s+1}$ residues therefore occur once. Repeat the complement periodically to tile $\mathbb Z$.

Conversely any tiling complement is periodic. Its indicator satisfies the relation that the indicators at $x,x-a,x-b,x-a-b$ sum to one, so the state of the last $a+b$ bits determines both its successor and predecessor. Finiteness gives a period $N$. The complement mask on one period has mass $N/4$ and its product with $(1+z^a)(1+z^b)$ vanishes at every nontrivial $N$th root. For a primitive $2^j$th root a factor $1+z^a$ vanishes exactly when $j=v_2(a)+1$. Equal valuations thus supply at most one of the $v_2(N)$ binary orders. The complement must supply at least $v_2(N)-1$ distinct binary cyclotomic factors, each monic with value two at one. Their product divides over the integers, impossible since $v_2(N/4)=v_2(N)-2$. This proves the tiling claim. When the exponents are coprime the criterion means exactly opposite parity. Necessity for progression approximation additionally uses the rational-base theorem of [Johnson](https://doi.org/10.5281/zenodo.25138893) under its hypotheses.

[Sources and related work](references.md)
