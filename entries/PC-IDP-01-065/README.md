# Small dimensions at shift eight

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-065 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive number theory |
| Record | Counterexample or obstruction |
| Status in this edition | Partially Resolved |
| Evidence | Counterexample proposed |

## Statement and scope

Two additional small-dimensional orbits are reported outside the stable list.

## Argument and limitations

To certify a new orbit minimize over the full unit group after folding signs. Comparison with a single chosen representative is insufficient.

The obstruction applies to the stated assertion. No broader disproof is inferred.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Orbits modulo 39 8
Prime templates 3 1
Prime templates 5 3
Prime templates 7 7
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Small dimensions at shift eight*, [PC-IDP-01-065](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-065), v1.0.0. Associated study [ PC-IDP-01-A002 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep the modulus, the shift and the equivalence on lifts fixed. An identity for an odd projection can discard binary labels. Finite residue searches certify only the displayed dimensions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Additional calculation

Run `python -B normal_forms.py` with Python 3.10 or later for modular subset sums, sign orbits and finite prefix tests. Compare the output with [normal_forms.txt](normal_forms.txt). The program uses only the standard library. Its finite tests do not assert an unbounded classification.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[All exceptional six-element sets modulo 72](Additional-results.md)
