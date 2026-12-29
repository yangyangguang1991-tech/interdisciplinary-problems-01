# Higher even cumulants

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-129 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Proofs and computations for this entry

The following papers give the direct argument. Other approaches in the entry use the hypotheses stated with them.

[Interior fourth cumulants and strict growth bounds in the cubic Ising model](Interior.md) · [PDF](Interior.pdf) · [TeX](Interior.tex)

[current_check.py](current_check.py) · [Output](current_check.txt)<br>
[bubble_check.py](bubble_check.py) · [Output](bubble_check.txt)

[Lee-Yang zero counts and even cumulants from finite cubes to infinite volume](Zeros.md) · [PDF](Zeros.pdf) · [TeX](Zeros.tex)

[zeros_check.py](zeros_check.py) · [Output](zeros_check.txt)

Run `python -B bubble_check.py` to check the current identities and finite deletion comparisons on all 64 labeled simple graphs with four vertices. Use Python 3.11 or later with assertions enabled.

## Statement and scope

In a free cubic box the signed cumulant $(-1)^{j-1}\kappa_{2j}$ of the spin sum has order $V X_s^j s^{3j-3}$ for each fixed $j\ge1$.

## Argument and limitations

Here $V$ is the volume and $s$ is the smaller of the box radius and the half-mass radius regularized from below by one. The estimates follow from the first two reciprocal moments and the zero-free disk.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Eleven exact repeated-site cumulant identities
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Higher even cumulants*, [PC-IDP-01-129](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-129), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Use the same positive reciprocal-zero representation at each order, accounting for any factorial constants in the cumulants.

Let $m_k=\sum_j y_j^k$ for nonnegative $y_j$. Cauchy--Schwarz gives $m_k^2\le m_{k-1}m_{k+1}$. Thus $m_k\ge m_1(m_2/m_1)^{k-1}$ for $k\ge2$ when $m_1>0$. If $y_j\le M$, also $m_k\le m_1M^{k-1}$. These estimates match in scale when $M$ and $m_2/m_1$ are comparable. Constants can depend on $k$.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
