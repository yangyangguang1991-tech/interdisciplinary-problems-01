# High multiplicative rank at prime-power arity

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-146 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Statement and scope

The high-rank reduction groups points modulo a lattice and isolates the possible dependence of the active directions.

## Argument and limitations

A rank deficit of one gives one primitive rational relation up to sign. It does not by itself prescribe the coefficients of that relation.

The conclusion requires the indicated inputs. The calculation cannot certify its own premises.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Eight-point gaps and ninety cyclic complements
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *High multiplicative rank at prime-power arity*, [PC-IDP-01-146](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-146), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The classification needs the primitive relation to respect the required coefficient and support constraints.

For $k$ integer direction columns of rational rank $k-1$, row reduction gives a one-dimensional rational kernel. Clear denominators and divide by the gcd of the coordinates. Bezout's identity then implies that every integral kernel vector is an integral multiple of this primitive vector. Its coordinates, signs and possible zero entries still need separate restrictions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Factorization of prime-power valuation masks

With the stated compression, rectangular obstruction and Johnson's lattice and rational-base results, the criterion holds at every prime power $p^k$. A pole count separates the scaled columns by valuation. Projection and reconstruction then split the mask by primitive directions even if the directions are linearly dependent. In the small-arity question this handles eight and sixteen. It does not classify arbitrary mixed-prime arities.

[Derivation](Prime-power.md) · [Combined manuscript](article.tex)

## Companion argument

[From progression approximation to valuation factors](Transfer.md) · [PDF](Transfer.pdf) · [TeX](Transfer.tex)
