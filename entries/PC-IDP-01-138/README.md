# Small arities through twenty-three

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-138 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Statement and scope

For $2\le h\le23$ the proposed classification requires distinct powers of one base whose exponents tile the integers.

## Argument and limitations

Compression and the rectangle test, followed by the prime-power factorization, leave arities $12,18,20$ in this range under the cited inputs. The one-dimensional cases use Johnson's work.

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

Yang-Guang Yang, *Small arities through twenty-three*, [PC-IDP-01-138](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-138), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

One needs an exhaustive reduction of every allowed coefficient list, including repeated absolute values and distinct signed multiplicities, before using a finite mask classification.

In rank one, dividing a rational valuation direction by the gcd of its integer coordinates gives a primitive direction, and integral points on that line then have integral spacing in this coordinate. A direction representing powers of one integer must be nonnegative after orientation and subtraction of the common valuation vector. The rectangular obstruction excludes the Cartesian cases of higher rank. Other masks still require their own exclusions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Factorization of prime-power valuation masks

With the stated compression, rectangular obstruction and Johnson's lattice and rational-base results, the criterion holds at every prime power $p^k$. A pole count separates the scaled columns by valuation. Projection and reconstruction then split the mask by primitive directions even if the directions are linearly dependent. In the small-arity question this handles eight and sixteen. It does not classify arbitrary mixed-prime arities.

[Derivation](Prime-power.md) · [Combined manuscript](article.tex)

## Two different primes in a three-factor mask

The three-factor mask with two distinct primes splits under the stated divisibility and valuation conditions. A twelve-point example limits an inference from factor divisibility alone.

[Derivation](Mixed-primes.md) · [Combined manuscript](article.tex)

## Three dependent directions

The last sections of the main proof give a separation test on saturated cosets. For two equal remaining primes they recover the two projected sides up to interchange. At arity 36 this applies to the branch in which just three of the four directions occur in a minimal dependence. The separation and ordering conditions are essential to the deduction of a product here.

## Small mixed-prime masks and exchanges of projected sides

At mass twelve the finite three-direction problem reduces to products or two explicitly described exchanges. For both twelve and eighteen a saturated deletion with a binary and a ternary side admits a sharp exception. For eighteen points the connected case with six lines in each family and equal ternary valuations reduces to eight maximal linear families. The finite alternatives do not prove approximability. A prime-fiber argument proves indecomposability of every connected six-by-six realization.

[Detailed proof](Mixed-masks.md) · [PDF](Mixed-masks.pdf) · [TeX](Mixed-masks.tex)

## Companion argument

[From progression approximation to valuation factors](Transfer.md) · [PDF](Transfer.pdf) · [TeX](Transfer.tex)
