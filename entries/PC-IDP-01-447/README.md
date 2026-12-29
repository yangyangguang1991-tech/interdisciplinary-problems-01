# A three-edge warning about inspection order

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-447 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Counterexample or obstruction |
| Status in this edition | Partially Resolved |
| Evidence | Counterexample proposed |

## Statement and scope

An unrestricted decision tree need not permit the comparison used for a distance exploration.

## Argument and limitations

Put an edge of probability $1/4$ in parallel with a series pair of probabilities $1/2,3/4$. Inspect the first series edge, the direct edge, then the last edge. For disconnection the running maximum of the better child probability is one except when the first two are open, when it is $3/4$. Its mean $31/32$ exceeds $\Pr(K<2)=29/32$.

The obstruction applies to the stated assertion. No broader disproof is inferred.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Exact tails on independent parallel routes 25
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A three-edge warning about inspection order*, [PC-IDP-01-447](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-447), v1.0.0. Associated study [ PC-IDP-01-A018 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

A shortest path and a packing of disjoint paths are distinct random variables. Check the terminal placement, the trial count, the direction of the tail and the hypotheses for each series or parallel operation.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.
