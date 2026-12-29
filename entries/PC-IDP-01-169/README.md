# Boundary tests for the high-noise claim

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-169 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Analysis of Boolean functions |
| Record | Counterexample or obstruction |
| Status in this edition | Partially Resolved |
| Evidence | Counterexample proposed |

## Local derivation

[Entry-specific derivation](Derivation.md)

## Statement and scope

At zero correlation every function gives zero information. At absolute correlation one, the functional equals $2^{q-1}/q$ times the binary Tsallis entropy of the output, with the Shannon limit in nats at $q=1$.

## Argument and limitations

Every balanced function then ties the dictator. These two endpoints must be excluded from a uniqueness assertion. Compare the separate all-noise claims of Le. The small-noise-parameter theorem below requires strictly positive absolute correlation.

The obstruction applies to the stated assertion. No broader disproof is inferred.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Floating approximation to the limiting order 5.3581486
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A010/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Boundary tests for the high-noise claim*, [PC-IDP-01-169](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-169), v1.0.0. Associated study [ PC-IDP-01-A010 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A010).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Check the normalization of the entropy difference, the allowed means and the dimension. The threshold theorem requires small nonzero absolute correlation. Endpoints have extra ties.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.
