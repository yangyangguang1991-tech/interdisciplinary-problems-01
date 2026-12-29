# Compressing the step sizes and passing to a limit

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-140](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-140)

## Normalization

Fix nonzero integer coefficients $c=(c_i)_{i=1}^h$ with $h\ge2$. For $A\subset\mathbb Z$ of size $n$, let $S=\sum_i c_iA$, $k_v=\#\{i:c_i=v\}$, $C=\prod_v k_v!$ and $V=\prod_v\binom{n+k_v-1}{k_v}$. Permuting positions with identical signed coefficients gives $V$ input orbits and each orbit gives one output. Thus $V-|S|\ge0$. The approximation error for a union $U$ of at most $K$ finite progressions is $V-|S|+|S\triangle U|$. The budget $K$ stays fixed as $n\to\infty$. See [Johnson, weighted blocks](https://doi.org/10.5281/zenodo.25138893) and [rectangle blocks](https://doi.org/10.5281/zenodo.25168371) for related formulations.

## Preimages and common step

Suppose the error is $o(N)$ with $N=n^h$, and write $\Delta=V-|S|$. Any $m$-term progression containing $a$ input elements yields at least $a^h/C$ orbits on those inputs and at most $1+(m-1)\sum_i|c_i|$ outputs. Hence
$$
 a^h\le C(1+(m-1)\sum_i|c_i|+\Delta).
$$
After taking subsequences retain progressions of length comparable to $N$ and discard those of length $o(N)$. Each retained progression receives a positive fraction of tuples. Fix all but coordinate one to obtain a positive fraction of first inputs mapping into a chosen progression $P$, and independently do this for coordinate two and another progression $Q$. Their product with unrestricted other coordinates has positive density. All but $o(N)$ tuples land in the retained union since any output set $W$ receives at most $C(|W|+\Delta)$ tuples. Some retained $T$ thus receives a positive fraction of this product.

Freeze all coordinates except the first again. A positive fraction of inputs now map into the intersection of $P$ and a translate of $T$. Its preimage under the nonzero first multiplier and a translation is a progression of no greater length. The displayed inequality requires length $\gtrsim N$, while the intersection length is at most $1+O(N\gcd(d_P,d_T)/\max(d_P,d_T))$ by the least common multiple of the steps. Repeat for $Q,T$. Thus ratios of any two retained steps have bounded reduced numerator and denominator. Their least common multiple $d$ has bounded ratio to each step because there are at most $K$ of them. Splitting and merging by residues gives disjoint progressions of step $d$.

## Tightness and density

For uniform independent inputs the output measure differs in total variation by $o(1)$ from mass $C/N$ at each progression point. Filling each orbit to size $C$ costs $(CV-N)/N=O(1/n)$, deleting excess orbits costs $C\Delta/N$, and editing the union costs $C|S\triangle U|/N$. Scale by $1/(dN)$. By freezing all but one coordinate, all but $o(n)$ input elements are covered by boundedly many intervals of bounded lengths. Assign each covered element to one interval and retain its offset from the left endpoint. For any two covered tuples mapping into the same progression require preservation of the output difference when replacing interval endpoints. This gives a consistent linear system with a bounded number of columns, bounded integral entries and bounded right sides. Solve on a maximal nonsingular minor with remaining variables zero. The determinant has magnitude at least one, so the solutions stay bounded.

Each used progression now translates as a unit, keeping its identity even when two translates overlap. A previously unused progression has mass $o(1)$ in total, since tuples with uncovered inputs have probability $o(1)$. Assign uncovered inputs zero. On taking a subsequence of the compactly supported input laws and the translated endpoints, products of the input laws converge weakly. Mesh $1/N$ and mass $C/N$ yield density $C$ per limiting interval by Riemann summation, with heights added on overlaps. This construction preserves the linear form in the independent limit.

[Sources and related work](references.md)
