# The transition matrix when the double state can be lost

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-072](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-072)

Let $D$ be a nonempty subset of the digits in base $b\ge2$, put $P=\{|x-y|:x,y\in D\}$, $q=|(D-D)\bmod b|$ and $r=2|P|-1-q$. For a word of length $j$, record the set of feasible borrows after reading it from the least significant end. Write $s_j,d_j$ for the numbers of words leaving a singleton and a doubleton respectively. The number of readable words is $s_j+d_j$. Words reaching the empty state are excluded.

Put $A=\{0\le x<b:P\cap\{x,x+1\}\ne\varnothing\}$ and $A'=b-1-A$. From the doubleton, a digit $x$ permits borrow zero exactly on $A$, since the required signed difference is $x$ or $x+1$. Borrow one is possible on $A'$ by reflection. Thus

$$
\binom{s_{j+1}}{d_{j+1}}=
\begin{pmatrix}
q-r & |A\mathbin{\triangle} A'|\\
r & |A\cap A'|
\end{pmatrix}
\binom{s_j}{d_j},\qquad
\binom{s_0}{d_0}=\binom{1}{0}.
$$

Indeed each possible difference from a fixed incoming borrow determines its label modulo $b$, with at most two differences per label. Of the $q$ labels exactly $r$ admit both outgoing borrows. This count is the same for both singleton states.

The fraction $((q-r)/b)^j$ counts words that remain singletons at every step. It also equals $s_j/b^j$ when the doubleton is absorbing. Without that assumption a readable word can return to a singleton. For $q<b$ and $A$ proper, take $x\notin A$ and then any digit unreadable from singleton one. This pair forces extinction from every initial state. Consequently the number of readable words is at most $b^j(1-b^{-2})^{\lfloor j/2\rfloor}$.

[Local manuscript](proof.md)

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
