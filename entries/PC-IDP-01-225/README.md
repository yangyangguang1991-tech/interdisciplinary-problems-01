# Orientation of the output terminals

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-225 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Attribution note |
| Status in this edition | Literature review |
| Evidence | Source comparison |

## Statement and scope

The computation maps the originally distinguished first terminal to the third position before testing the 41 tasks.

## Argument and limitations

The comparison covers 16900 parallel inputs and 164 sampled direct expansions. An output permutation is essential when the measured pairs are fixed.

This comparison concerns the cited versions. It does not establish exclusive priority.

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

Yang-Guang Yang, *Orientation of the output terminals*, [PC-IDP-01-225](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-225), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Distinguish edge inclusion from terminal connectivity. Check whether a claim is coefficientwise or only numerical, and whether it assumes a specified graph reduction. A crossing ratio requires positive crossing mass.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Additional exact checks

Run `python -B capacity_check.py` with Python 3.10 or later and compare the [expected output](capacity_check.txt). Rational elimination, the 943 capacity pairs and the 64 complementary star colorings. Add `--witnesses` to print the doubled integer coordinates of all witnesses. This checks the allocation stage independently of the larger host enumeration.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[The permutation used by the transfer program](Additional-results.md)
