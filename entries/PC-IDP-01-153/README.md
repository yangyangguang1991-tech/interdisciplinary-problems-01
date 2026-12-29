# The high-rank case at arity 36

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-153 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Statement and scope

At arity 36 the rank-three argument excludes configurations satisfying the stated deletion, orientation and layer hypotheses. Some dependent triples remain outside this reduction.

## Argument and limitations

The dependent rank-three case has four active directions with masses $2,2,3,3$. A product argument requires proving equality in each layer count.

The stated special case leaves the wider question unsettled.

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

Yang-Guang Yang, *The high-rank case at arity 36*, [PC-IDP-01-153](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-153), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The dependent rank-three configuration needs compatible projected factors and multiplicities. A mass count alone cannot supply a direct decomposition.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## A rank-three exclusion for a deletion with all residue classes present

For four directions of rank three with every triple independent, a full deletion quotient or the stated two-coset projection hypotheses give a rectangular obstruction.

[Proof](Quotients.md) · [Combined manuscript](article.tex)

## A four-term relation in rank three

With every triple of directions independent, two binary matchings and two ternary line bounds force four translates of one rectangle. This removes the coset hypothesis in [the deletion test](Quotients.md) for this branch. The height test in the projected array gives necessary linear conditions only.

[Layer proof and height test](Layers.md) · [Combined manuscript](article.tex)

## Three dependent directions

The last sections of the main proof give a separation test on saturated cosets. For two equal remaining primes they recover the two projected sides up to interchange. At arity 36 this applies to the branch in which just three of the four directions occur in a minimal dependence. The separation and ordering conditions are essential to the deduction of a product here.

## Small mixed-prime masks and exchanges of projected sides

For four distinct directions of rank three with a dependent triple, the planar factor has mass twelve or eighteen. The mixed deletion theorem, the twelve-point classification and the eighteen-point matching reduction below narrow this branch. They do not settle every exchange or the general planar approximation question. The connected six-by-six branch admits an exact step criterion. The equal-valuation case reduces to eight maximal linear families. For rank three with no dependent triple any nontrivial decomposition gives the rectangular obstruction under the stated orientation hypotheses.

[Detailed proof](Mixed-masks.md) · [PDF](Mixed-masks.pdf) · [TeX](Mixed-masks.tex)
