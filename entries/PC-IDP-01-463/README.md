# A Poisson comparison without log-concave tails

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-463 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Counterexample or obstruction |
| Status in this edition | Partially Resolved |
| Evidence | Counterexample proposed |

## Statement and scope

The survival sequence $1,0.9,0.1,0.014,0$ has nonincreasing inferred Poisson parameters but is not log-concave.

## Argument and limitations

The first parameter is $\log 10>2$, the second lies strictly between $1/2$ and $2$, and the third is below $1/2$. Substitute $1.6487<e^{1/2}<1.6488$ in the tails. Yet $0.1^2<0.9\cdot0.014$. No realization as a percolation count is claimed.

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

Yang-Guang Yang, *A Poisson comparison without log-concave tails*, [PC-IDP-01-463](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-463), v1.0.0. Associated study [ PC-IDP-01-A018 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

A shortest path and a packing of disjoint paths are distinct random variables. Check the terminal placement, the trial count, the direction of the tail and the hypotheses for each series or parallel operation.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.
