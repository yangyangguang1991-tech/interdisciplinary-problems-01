# A candidate at arity sixty

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-142 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Statement and scope

The displayed sixty-point coefficient list cannot give the prescribed approximation by a bounded number of progressions. More generally the obstruction holds for a base with distinct first coordinates and a joint maximum together with a positive vertical translate.

## Argument and limitations

The window of Fourier zeros has a vertical marginal that depends only on the second valuation. A finite convolution extends the concentration estimate to scales separated in the two coordinates. Explicit digit sets then yield two kernels with incompatible Fourier and concentration bounds.

The stated special case leaves the wider question unsettled.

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

Yang-Guang Yang, *A candidate at arity sixty*, [PC-IDP-01-142](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-142), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The explicit candidate is excluded by a theorem for two layers. The other coefficient configurations at arity sixty are outside this argument.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## The two-layer example

Run `python -B layers.py` with Python 3.10 or later and compare with [the reference output](layers.txt). The calculation constructs all sixty points, checks both maxima and enumerates the directions. The obstruction to approximation is proved analytically.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Further mathematical details](Further-details.md)
