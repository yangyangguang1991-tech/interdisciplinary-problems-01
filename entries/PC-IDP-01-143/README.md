# Four heights at arity twenty-four

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-143 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Statement and scope

At arity 24 the parity obstruction applies only to six common labels with the prescribed displacements. The full classification remains unresolved here.

## Argument and limitations

The four projected levels must come from the same point set. Treating the two matchings independently enlarges the feasible set.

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

Yang-Guang Yang, *Four heights at arity twenty-four*, [PC-IDP-01-143](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-143), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The residual six-point problem requires simultaneous projection identities on one support.

Assign each point one position variable, use that variable in both colors of the matching graph, and sum the signed step equations along each alternating cycle. The sum must be zero. Conversely, choose one point per cycle and recover the other points by partial sums. This removes redundant position variables. A purported solution still has to meet distinctness and the remaining arithmetic constraints. Separate projections do not perform those tests.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## A parity exclusion for simultaneous matchings

An invariant set of six labels cannot carry both odd-step matchings in the indicated directions. Finding a common invariant set after the required translations is a separate problem.

[Derivation](Six-labels.md) · [Combined manuscript](article.tex)

## Companion argument

[From progression approximation to valuation factors](Transfer.md) · [PDF](Transfer.pdf) · [TeX](Transfer.tex)
