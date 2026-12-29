# A common mean excludes two closed matching groups

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-161 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Statement and scope

For an odd prime $p$, take four positions per cell and coordinate means depending only on row and column respectively. Suppose each jointly closed group has the same four levels in each cell or has two full levels $A,B$ and double levels $C_i$ with $2\sum_i C_i=p(A+B)$. At most one group is jointly closed, and at least $p-1$ edges cross between groups.

## Argument and limitations

The two-polygon equation gives the common mean $(A+B)/2$. With four polygons it is the average of the four levels. In either case its residue identifies the group. This rules out simultaneous preservation. With one color internal and the additional hypotheses in the crossing count, a closed group forces at least $p(p-1)$ crossings. At three the two slopes congruent to two give a six-crossing bound for nonparallel directions even without a closed group.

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

Yang-Guang Yang, *A common mean excludes two closed matching groups*, [PC-IDP-01-161](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-161), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The common mean now excludes two jointly closed groups under the explicit residual hypotheses. The stronger crossing count needs the stated nonzero projections, integral slopes and a closed group.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Parallel steps in the nine-cell model

Under the stated integral array hypotheses, two parallel matchings at distinct binary levels cannot both preserve rows, columns or groups. Only the diagonal residue direction with both coordinates equal and nonzero modulo three remains possible for parallel steps. The proof includes a construction showing why equal levels require different hypotheses.

[Proof](Parallel.md) · [PDF](Parallel.pdf) · [TeX](Parallel.tex)
