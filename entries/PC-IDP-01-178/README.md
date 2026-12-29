# No universal four-terminal stability map

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-178 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probabilistic combinatorics |
| Record | Counterexample or obstruction |
| Status in this edition | Partially Resolved |
| Evidence | Counterexample proposed |

## Statement and scope

Nine terminal partitions in the proposed obstruction force a common parameter to be at least one and at most $-1/3$ in the framework of Purbhoo's first version.

## Argument and limitations

The incompatible inequalities rule out that particular sufficient condition once derived. The underlying edge conjecture survives.

The obstruction applies to the stated assertion. No broader disproof is inferred.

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

Yang-Guang Yang, *No universal four-terminal stability map*, [PC-IDP-01-178](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-178), v1.0.0. Associated study [ PC-IDP-01-A011 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A011).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Separate unrooted forests from rooted or directed laws. A proposed numerical factor requires the stated covering argument, including all admissible terminal partitions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
