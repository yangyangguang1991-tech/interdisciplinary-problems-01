# One arbitrary side in each module

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-218 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Proofs and computations for this entry

Theorem 1 of the partial 2-tree argument supplies the seven signs on any restricted side of treewidth at most two. The opposite side in the numerical comparison can still have arbitrary treewidth.

[Three-terminal inequalities and two connectivity tests on partial 2-trees](Width-two.md) · [PDF](Width-two.pdf) · [TeX](Width-two.tex)

[width_two.py](width_two.py) · [Output](width_two.txt)<br>
[unpacked.py](unpacked.py) · [Output](unpacked.txt)

The primary verification uses the Python standard library. The second implementation uses NumPy for explicit integer coefficient arrays.

## Statement and scope

For numerical nonnegative activities one side of each block may be arbitrary if the other passes the stronger three-terminal tests.

## Argument and limitations

The numerical proof uses the hitting and incident inequalities. Their permuted forms also give all four coefficient inequalities in the variables of the restricted sides under the conditions of the entry supplement.

The conclusion requires the indicated inputs. The calculation cannot certify its own premises.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Sharp path examples 216
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *One arbitrary side in each module*, [PC-IDP-01-218](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-218), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Use the numerical hitting and incident-edge comparisons and the stated stronger test on one side of each two-root module.

For the mixed quadratic slack, write the first triple as $(g,k,z)$ and the other as $(G,K,Z)$. The terms $2(gK+kG)+h(G+K)z$ are nonnegative, and the remaining term $h(g+k-qz)Z$ is nonnegative by the stronger test. This verifies the compensation for that comparison. Coefficientwise positivity would impose additional conditions on the polynomial expansion.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Additional exact checks

Run `python -B capacity_check.py` with Python 3.10 or later and compare the [expected output](capacity_check.txt). Rational elimination, the 943 capacity pairs and the 64 complementary star colorings. Add `--witnesses` to print the doubled integer coordinates of all witnesses. This checks the allocation stage independently of the larger host enumeration.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[Companion calculations](Additional-results.md)

The [supporting proofs](support/proof.md), [three-cover calculation](support/Cover.md), [marked transfer](support/Marked.md) and [sources](support/references.md) are included here. These materials are reproduced from [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-261/proof.md).

## Four coefficient bounds with one arbitrary network

With arbitrary nonnegative activities on the second network all four comparisons hold coefficientwise on the first network under the stated three-terminal signs. Permuting the incident inequality on the second side proves the upper mark comparison. The same argument gives sufficient joint coefficient tests and a composition rule for chains.

[Exact interpolation](marginal_check.py) · [Output](marginal_check.txt)

[Derivation](Marginal.md) · [Combined manuscript](article.tex)
