# Chains of modules with two constrained sides

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-217 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Computational study |
| Status in this edition | Partially Resolved |
| Evidence | Finite check proposed |

## Statement and scope

The four coefficient comparisons are proposed for any finite chain whose blocks each have two recursive three-terminal sides.

## Argument and limitations

Apply the gluing identities at every joint and retain all positive normalizing polynomials. The length must be finite.

The stated totals are tied to the specified finite search. The local example checks only the quantities listed below.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Sharp path examples 216
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Chains of modules with two constrained sides*, [PC-IDP-01-217](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-217), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Distinguish edge inclusion from terminal connectivity. Check whether a claim is coefficientwise or only numerical, and whether it assumes a specified graph reduction. A crossing ratio requires positive crossing mass.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Additional exact checks

Run `python -B capacity_check.py` with Python 3.10 or later and compare the [expected output](capacity_check.txt). Rational elimination, the 943 capacity pairs and the 64 complementary star colorings. Add `--witnesses` to print the doubled integer coordinates of all witnesses. This checks the allocation stage independently of the larger host enumeration.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[Companion calculations](Additional-results.md)
