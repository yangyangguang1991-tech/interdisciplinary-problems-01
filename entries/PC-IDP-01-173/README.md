# A spanning-tree bound for terminal connection

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-173 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probabilistic combinatorics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

Write $D$ for total weight separating all $m$ terminals, $W_{ij}$ for only the pair $ij$ joined and $C$ for all joined. The proposed bound is $CD^{m-2}\ge\sum_\tau\prod_{ij\in\tau}W_{ij}$ over terminal trees.

## Argument and limitations

Divide weights by $D$ and apply the matrix-tree formula to the top reduced minor under the response comparison. The empty forest ensures $D>0$.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Five-edge coefficient -2 ((0, 2), (0, 3), (1, 4), (2, 4), (3, 4))
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A011/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A spanning-tree bound for terminal connection*, [PC-IDP-01-173](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-173), v1.0.0. Associated study [ PC-IDP-01-A011 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A011).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Separate unrooted forests from rooted or directed laws. A proposed numerical factor requires the stated covering argument, including all admissible terminal partitions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
