# Degree and leading term for higher lifts

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-067 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive number theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

The proposed degree at $s\ge2$, $p>1$ is $\Omega(p)$.

## Argument and limitations

The leading term should separate the binary labels from the odd prime factors. A dimension count yields at most an upper bound until maximal cells have been exhibited.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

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

Yang-Guang Yang, *Degree and leading term for higher lifts*, [PC-IDP-01-067](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-067), v1.0.0. Associated study [ PC-IDP-01-A002 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A002).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep the modulus, the shift and the equivalence on lifts fixed. An identity for an odd projection can discard binary labels. Finite residue searches certify only the displayed dimensions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Exceptional sets at fixed even shifts

Run `python -B coefficients.py` here with Python 3.10 or later and assertions enabled. The companion module [flags.py](flags.py) is included. The [transcript](coefficients.txt) gives the shift-twelve contributions for two choices of mark length and the fixed polynomials for several other shifts. Coefficients are in ascending order. The paper explains why the finite graph controls every sufficiently large dimension.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Prime factors and the next term of the count

Maximal paths in the translation recurrence factor at their loop vertices. For fixed $s\ge2$, removing the elementary part and the full level-one term from the normalized count leaves $4(s-1)k/M^2+O_{s,p}(M^{-2})$.

Run **python -B top_terms.py** in this directory with Python 3.11 or later. The [program](top_terms.py) uses [the local transitions](flags.py). Compare the [expected output](top_terms.txt). Both calculations share transition rules.

[Derivation](Factors.md) · [Combined manuscript](article.tex)
