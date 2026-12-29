# The positive root of the giant equation

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-352 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Construction check |
| Status in this edition | Construction reviewed |
| Evidence | Finite check proposed |

## Statement and scope

The equation $e^{-c\theta}=(1-\theta)/(1-(1-q)\theta)$ has a unique root in $(0,1)$ exactly for $c>q$.

## Argument and limitations

Express the logarithmic quotient divided by $\theta$ as an integral with a strictly increasing integrand. The conditioning parameters are given below.

The construction belongs to the cited source. The check concerns the identified instance.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Exact fourth moment and sign bounds on 81 rows
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *The positive root of the giant equation*, [PC-IDP-01-352](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-352), v1.0.0. Associated study [ PC-IDP-01-A015 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A015).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Check the model, conditioning and normalizations before transferring concentration. Local convergence alone need not control the largest component or uniform bounds on marked vertices.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
