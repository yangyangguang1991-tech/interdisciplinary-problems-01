# Nine exceptional orbits at shift eight

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-064 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive number theory |
| Record | Computational study |
| Status in this edition | Partially Resolved |
| Evidence | Finite check reproduced |

## Statement and scope

The proposed stable classification has nine exceptional orbits and signed contribution $112\cdot2^k\varphi(M)$ for $M=2^k+1$.

## Argument and limitations

Orbit sizes depend on stabilizers. The normalized count of labeled objects is not simply the number of orbits.

The stated totals are tied to the specified finite search. The local example checks only the quantities listed below.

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

Yang-Guang Yang, *Nine exceptional orbits at shift eight*, [PC-IDP-01-064](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-064), v1.0.0. Associated study [ PC-IDP-01-A002 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep the modulus, the shift and the equivalence on lifts fixed. An identity for an odd projection can discard binary labels. Finite residue searches certify only the displayed dimensions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Additional calculation

Run `python -B normal_forms.py` with Python 3.10 or later for modular subset sums, sign orbits and finite prefix tests. Compare the output with [normal_forms.txt](normal_forms.txt). The program uses only the standard library. Its finite tests do not assert an unbounded classification.

## Exceptional sets at fixed even shifts

Run `python -B coefficients.py` here with Python 3.10 or later and assertions enabled. The companion module [flags.py](flags.py) is included. The [transcript](coefficients.txt) gives the shift-twelve contributions for two choices of mark length and the fixed polynomials for several other shifts. Coefficients are in ascending order. The paper explains why the finite graph controls every sufficiently large dimension.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
