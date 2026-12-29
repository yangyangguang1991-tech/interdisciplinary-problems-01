# Sources and related work

1. [Wootters and Fields](https://doi.org/10.1016/0003-4916%2889%2990322-9)
2. [Amburg, Sharma, Sussman and Wootters](https://arxiv.org/abs/1407.4074)
3. [Howard](https://arxiv.org/pdf/1501.05319#page=2)
4. [Fiorentino and Weigert](https://arxiv.org/pdf/2209.09817#page=2)
5. [Katz, Theorem 8.1, proof by Evans](https://web.math.princeton.edu/~nmk/wootters58.pdf#page=25)
6. [Katz, Theorem 10.2](https://web.math.princeton.edu/~nmk/wootters58.pdf#page=36)
7. [Wu, Yu and Molmer](https://arxiv.org/abs/0811.2298)
8. [Dongwei Li on prime dimensions](https://arxiv.org/abs/2609.16030)
9. [Dias da Silva and Hamidoune, restricted sums](https://doi.org/10.1112/blms/26.2.140)
10. [Open Quantum Problems, dimension-five comparison](https://github.com/jpbruneton/open_quantum_problems/blob/main/docs/reviews/2026-12-07-literature-update.md)
11. [Average coherence for random pure states](https://arxiv.org/pdf/1509.08939#page=3)

## Related study

Yang-Guang Yang, [Entropy and support in finite-field measurements](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004), PC-IDP-01-A004, v1.0.0. Source and priority comparisons concern the identified versions.

## Results from the cited sources

- **Wootters and Fields**. The authors, article title and DOI agree with the publisher record. The publisher abstract was inspected. No page-by-page comparison with the full article was possible. [Source](https://api.crossref.org/works/10.1016/0003-4916%2889%2990322-9)

## Quadratic bases and the collision sum

The original reference is W. K. Wootters and B. D. Fields, [Optimal state-determination by mutually unbiased measurements](https://doi.org/10.1016/0003-4916%2889%2990322-9). The odd-characteristic formula appears in [A. Klappenecker and M. Roetteler, Constructions of Mutually Unbiased Bases, Theorem 2](https://arxiv.org/pdf/quant-ph/0309120#page=3). Their text explicitly credits the construction to Wootters and Fields. The calculation below proves the formula needed here.

Let $q$ be an odd prime power, let $\chi$ be a nontrivial additive character of $\mathbb F_q$, and use vectors $v_{a,b}(x)=q^{-1/2}\chi(ax^2+bx)$. A nonconstant linear character sums to zero because translation by a suitable field element multiplies its sum by a scalar other than one. The inner products for fixed $a$ are therefore the Kronecker deltas in $b$. Every coordinate has squared modulus $1/q$. For $c\ne0$ write $S=\sum_x\chi(cx^2+dx)$. Setting $x=y+t$ in its squared modulus gives

$$
|S|^2=\sum_t \chi(ct^2+dt)\sum_y\chi(2cty)=q.
$$

Only $t=0$ survives because two is invertible. Dividing by $q^2$ gives the required squared overlap between distinct bases. Thus the $q$ quadratic bases and the coordinate basis are mutually unbiased. For the collision sum, the traceless diagonal matrices in these bases are pairwise orthogonal for the trace inner product. Their dimensions add to $(q+1)(q-1)=q^2-1$. Projecting a pure state minus $I/q$ onto this orthogonal decomposition gives $\sum_{j,i}(p_{ji}-1/q)^2=1-1/q$, hence $\sum_{j,i}p_{ji}^2=2$. For a general density matrix the same projection gives $\sum_{j,i}p_{ji}^2=1+\operatorname{tr}(\rho^2)$. This is the normalization used in the entropy and support bounds. It makes no claim that the later equality-state classifications follow from the original paper.

## The basis formula

[Klappenecker and Roetteler, Theorem 2](https://arxiv.org/pdf/quant-ph/0309120#page=3) states the trace formula for odd prime powers and describes the earlier prime-dimensional construction of Ivanovic. This is the normalization used in the [direct derivation](Derivation.md).

## Statements in the cited versions

- **Introduction and the construction preceding Section III**. States that "look the same" with respect to every basis in a mutually unbiased set. PDF [p. 1](https://arxiv.org/pdf/1407.4074v3#page=1), [p. 6](https://arxiv.org/pdf/1407.4074v3#page=6), [p. 10](https://arxiv.org/pdf/1407.4074v3#page=10). Amburg, Sharma, Sussman and Wootters present a Wigner-function construction in prime-power dimensions congruent to three modulo four. Their introduction credits Appleby's earlier unpublished construction. This does not classify all equality rays.

- **Discussion of balanced states and collision entropy**. Maximum nonlocality and minimum uncertainty using magic states. PDF [p. 2](https://arxiv.org/pdf/1501.05319v1#page=2). Howard distinguishes coincidence of basis distributions up to permutation from a scalar minimum-uncertainty condition. The former implies the latter. No converse is assumed here.

- **Theorems 3 and 4**. Uncertainty relations for the support of quantum states. PDF [p. 6](https://arxiv.org/pdf/2209.09817v2#page=6), [p. 8](https://arxiv.org/pdf/2209.09817v2#page=8). Fiorentino and Weigert prove pairwise and summed support bounds in the standard prime-dimensional bases. Their summed lower bound is the square of (dimension + 1) divided by two.

- **Theorems 1 and 2**. Entropic uncertainty relation for mutually unbiased bases. PDF [p. 2](https://arxiv.org/pdf/0811.2298v2#page=2), [p. 3](https://arxiv.org/pdf/0811.2298v2#page=3). Wu, Yu and Molmer bound the sum of squared probabilities by purity plus the number of additional bases divided by dimension. Their entropy estimate uses this index of coincidence.

- **Theorems 1.1 and 1.2**. Sharp Total-Support Uncertainty for the Standard Complete Set of Mutually Unbiased Bases. PDF [p. 2](https://arxiv.org/pdf/2609.16030v2#page=2), [p. 3](https://arxiv.org/pdf/2609.16030v2#page=3). Dongwei Li gives the exact total support p squared minus p plus two for standard bases at primes p at least five. The stated prime hypothesis excludes the extension fields used in the separate enumerations.

- **Section III**. Average coherence and its typicality for random pure states. PDF [p. 3](https://arxiv.org/pdf/1509.08939v2#page=3). Singh, Zhang and Pati compute mean relative entropy of coherence for a Haar random pure state as the harmonic sum through the dimension minus one, in natural units. A change of logarithm base rescales the value.

[Wu, Yu and Molmer, page 2](https://arxiv.org/pdf/0811.2298#page=2) credit Larsen and Ivanovic for the collision identity and Ivanovic and Sanchez-Ruiz for the corresponding complete-family entropy bound. The sharp [total-support result of Li](https://arxiv.org/pdf/2609.16030#page=2) is a theorem for prime dimensions.

The attribution to Wootters and Fields uses the published abstract and later accounts. The original paper was not compared in full.
