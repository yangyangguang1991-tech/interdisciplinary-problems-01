# Four signed powers

Yang-Guang Yang / [ORCID](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-137](README.md) / [Main argument](proof.md) / [Sources](references.md)

## Four signed powers

Fix integers $B\ge2$, $g\ge1$ and distinct positive integers $a,b$. The four coefficient magnitudes are $g,gB^a,gB^b,gB^{a+b}$, with independent choices of signs. For $|A|=n$ write $S=\sum_i c_i A$. There is a sequence $n\to\infty$ and a union $U$ of boundedly many finite progressions with $n^4-|S|+|S\triangle U|=o(n^4)$ precisely when $v_2(a)\ne v_2(b)$. For coprime $a,b$ this means opposite parity.

Indeed the compression proof in the accompanying argument first makes the steps common with a bounded increase in the number of progressions and a negligible loss along a subsequence. Distinct coefficient magnitudes make the input orbit bound $n^4$. Apply Jamar Johnson's [rational-base theorem, version 2](https://doi.org/10.5281/zenodo.25138893) with prefactor $g$, rational base $B$ and exponent set $\{0,a,b,a+b\}$. The criterion is exactly tiling by this set. The binary tiling proof and the explicit digit construction therefore establish both implications. The budget is allowed to depend on the fixed coefficients. No assertion for a prescribed smaller budget follows.
