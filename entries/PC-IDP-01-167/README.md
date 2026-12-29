# A high-noise crossing for symmetric Tsallis information

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-167 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Analysis of Boolean functions |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Local derivation

[Entry-specific derivation](Derivation.md)

## Statement and scope

For the dictator and a two-bit AND up to sign changes, the limiting crossing order is $q_*=2+a_*$ where $(3/2)^{a_*}+(1/2)^{a_*}=4$.

## Argument and limitations

The second-order coefficients give a simple root near $5.3581486$. The uniform comparison identifies the competing classes near this transition. At the opposite endpoint the fixed-dimension first crossing above order three changes its competing class at dimension five. The first orbit is unique for fixed dimension at sufficiently small noise. A multiplicatively periodic correction is obtained when the dimension grows in the specified window. An exact optimizer at intermediate noise is not asserted.

The stated special case leaves the wider question unsettled.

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

Yang-Guang Yang, *A high-noise crossing for symmetric Tsallis information*, [PC-IDP-01-167](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-167), v1.0.0. Associated study [ PC-IDP-01-A010 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A010).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The comparison is uniform at small positive absolute correlation. No effective threshold or full phase diagram at fixed correlation is asserted.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the proposed proof

The comparison in the specified noise regimes is the subject of the proposed proof. The partial status concerns the full optimization problem across noise levels. The root equation determines a limiting order, with no claim that it gives an optimizer for every fixed positive noise level.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.
