# Effectivity of the prime threshold

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-053](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-053)

A computable bound for the next independent relation gives a terminating rank search. The prime-shift cutoff uses the effective prescribed-run theorem of Johnson instead.

**Conditional algorithm.** Let $d$ characters be specified, with an exact membership test for their integer relation lattice $\Lambda\subseteq\mathbb Z^d$. For example, for exponents $a_i$ modulo $M$, test $M\mid\sum_i v_i a_i$. Let $V$ be the rational span of relations already found. Suppose a computable bound $B(V)$ guarantees that whenever $\Lambda\setminus V$ is nonempty it contains a vector of maximum norm at most $B(V)$.

Enumerate the $(2\lfloor B(V)\rfloor+1)^d$ candidates in that box. Test the relation and compare the ranks of a rational basis for $V$ with and without the candidate by elimination. A positive search enlarges $V$ by one dimension. A negative search proves containment in $V$ by the assumed bound. Thus at most $d$ enlargements and one terminal search suffice.

For a given finite modulus $M$, a bound $M$ works because $M$ times every coordinate vector is a relation. This observation gives no uniform bound as the modulus grows. Even in one dimension the primitive character has relation lattice $M\mathbb Z$, always of rank one and minimum nonzero length $M$. Hence the rank argument alone cannot produce a dimension threshold independent of $M$. In applying [Johnson's effective run bounds](https://zenodo.org/records/24757927) the existence and length of the required run must be checked separately.

[Source notes and prior work](references.md)
