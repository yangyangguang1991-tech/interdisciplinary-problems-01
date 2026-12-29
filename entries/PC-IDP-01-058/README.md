# From odd counts to a leading coefficient

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-058 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive number theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Proofs and computations for this entry

The following papers give the direct argument. Other approaches in the entry use the hypotheses stated with them.

[Distinct modular subset sums for growing even shifts](Uniform.md) · [PDF](Uniform.pdf) · [TeX](Uniform.tex)

[uniform_odd.py](uniform_odd.py) · [Output](uniform_odd.txt)

## Local derivation

[Entry-specific derivation](Derivation.md)

## Statement and scope

For odd $p\ge1$, $M=2^k+p$ and $(2^sp)^{12}(\log_2 k)^{16}\le k$, the count after $s\ge1$ lifts is asymptotic to $(s+1)2^{\binom{s}{2}}M^s C_p(k)$.

## Argument and limitations

The relative error is $2^{-k+O(p\log k)}$ uniformly as $k$ grows. Interpolation forces a run with zero binary labels. A subgroup count controls the residuals in the exact recurrence. No unrestricted growth in the shift is asserted.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Orbits modulo 39 8
Prime templates 3 1
Prime templates 5 3
Prime templates 7 7
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *From odd counts to a leading coefficient*, [PC-IDP-01-058](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-058), v1.0.0. Associated study [ PC-IDP-01-A002 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The exceptional counts must be negligible simultaneously for the fixed indices from one through the target shift.

Write $D_j=F_j/(2^{\binom j2}M^jF_0)$. Then $D_j-D_{j-1}=(2^k/M)(D_{j-1}-D_{j-2})+o(1)$ for $j\ge2$. The first difference tends to one. A finite sum of the successive differences gives the leading factor. A bound only for the last residual leaves earlier errors in this sum.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope and reproducibility

Run `python -B standard.py` with Python 3.12 and assertions enabled. The [program](standard.py) counts terminal levels by signed and folded enumeration and tests the composite construction. Compare [the exact counts](standard.txt). These finite instances do not certify the limiting argument.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## A variable number of levels

The [weighted error test](Derivation.md) gives absolute constants for all numbers of levels. It identifies the changes in the standard contribution at the scale of the odd modulus. The test requires an estimate on the actual exceptional counts before it can imply an asymptotic for the full count.

## Ordered blocks and the number of prime factors

For fixed odd $p$, write $w=\Omega(p)$ with multiplicities. The directional factorization bounds the odd count by a constant times $2^k\varphi(2^k+p)k^{w-1}$. Ordered blocks attain the same order. The uniform estimate on a growing range of levels is existential and supplies no prescribed growth rate. The upper bound uses the extraction argument and its stated inputs.

[Derivation](Growth.md) · [Combined manuscript](article.tex)

## Companion argument

[Two reduction depths for distinct subset sums](Depths.md) · [PDF](Depths.pdf) · [TeX](Depths.tex) · [Program](depths.py) · [Output](depths.txt)
