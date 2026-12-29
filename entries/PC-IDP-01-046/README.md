# Seven-term candidate polynomials

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-046 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive number theory |
| Record | Computational study |
| Status in this edition | Partially Resolved |
| Evidence | Finite check reproduced |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

Exactly nine primitive symmetric seven-term masks have every root on the unit circle. Of these, seven occur as centered sets of missing residues of distinct subset sums modulo $2^n+7$ for every sufficiently large $n$.

## Argument and limitations

The isolated torsion points and the rational lines give a degree bound of 372. Exact division identifies the nine masks. Reconstruction excludes $(4,5,6)$ and $(6,9,10)$, and binary perturbations realize the other seven.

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

Yang-Guang Yang, *Seven-term candidate polynomials*, [PC-IDP-01-046](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-046), v1.0.0. Associated study [ PC-IDP-01-A002 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep the modulus, the shift and the equivalence on lifts fixed. An identity for an odd projection can discard binary labels. Finite residue searches certify only the displayed dimensions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Five and seven terms

Run `python -B masks.py` in this directory with Python 3.10 or later. The [reference output](masks.txt) lists the torsion representatives, Gram determinants, nine factorizations and seven witnesses. The proof supplies the degree bound and the two exclusions. The program uses only the standard library.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Independent polynomial sieve

[Derivation](Independent.md) · [Program](masks.py) · [Expected output](masks.txt)
