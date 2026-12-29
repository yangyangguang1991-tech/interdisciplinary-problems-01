# A lower bound at shift twelve

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-068](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-068)

The orbit count gives a pointwise contribution for every admissible parameter.

## Persistent exceptional orbits at shifts eight and twelve

Here exceptional means neither a half-modulus nor exactly one odd weight. Write $L=2^k$. We count actual labelled sets, forgetting their internal order. After folding signs any set in these families has $2^n$ distinct sign choices, since its elements are nonzero, pairwise distinct up to sign and never the half-modulus. The group of units modulo simultaneous negation has size $\varphi(N)/2$.

### Shift twelve.

For $N=4L+12$, $k\ge4$, use the powers of two from one through $L/2$ and adjoin $L+a,2L+b$, where $0\le a\le b\le5$ and at least one is odd. Again strict dominance, total less than $N$, parity and the upper cutoff give exceptional injective lists. There are fifteen pairs since $21-6=15$.

An oriented unit carrying one folded list to another again belongs to the target. If it equals $L+a$ with odd $a$, the value $a=3$ is impossible by a common factor with $N$. For $a=1,5$ its quadruple folds to eight. Repeated doubling gives $L$ as the folded image of $L/2$, absent because the target has odd $a$. If it equals $2L+b$ with odd $b$, its double folds to $12-2b$. Neither ten nor six occurs. Thus $b=5$ and the only nonidentity possibility is $N/2-1$. This swaps one and $2L+5$. It preserves $L+a$ up to sign for even $a$, and replaces odd $a$ by $6-a$. The pairs $(1,5)$ and $(5,5)$ coincide in the quotient. Four of the remaining lists have stabilizer two, namely $b=5$ with $a=0,2,3,4$. All other stabilizers are trivial. There are therefore fourteen orbits and their signed contribution is

$$
             2^{k+2}\varphi(L+3)(10+4/2)=48L\varphi(L+3).
$$

This is a constant contribution in the normalization by $L\varphi(L+3)$. Adding a putative linear family requires proving disjointness from these orbits. No intercept for an unknown polynomial is inferred from a pointwise bound alone.

## Counting a disjoint subfamily

For a direct check, the total of the $k+2$ weights is $4L-1+a+b\le4L+9<N$. The two increments beyond the sums of all predecessors are $1+a$ and $1+b-a$. Both are positive. The even-even pairs excluded by parity are the six unordered pairs with repetition from $\{0,2,4\}$. For odd $a=1,5$ one has $4(L+a)\equiv\pm8$ and multiplying by $L/8$ gives $(L/2)(L+a)\equiv\pm L$, justifying the exclusion by the missing image. Under $N/2-1$ all even residues are fixed after folding, while an odd folded $x$ goes to $N/2-x$. This verifies the transposition and all four fixed cases.

For every $k\ge4$ the constructed sum $48L\varphi(L+3)$ is therefore a separate nonnegative summand of the exceptional count. This proves a lower bound on the count from explicit constant families. It would be invalid to infer that a polynomial taking values at least 48 has constant coefficient at least 48, since $k-1$ gives a counterexample for $k\ge49$.

[Source notes and prior work](references.md)
