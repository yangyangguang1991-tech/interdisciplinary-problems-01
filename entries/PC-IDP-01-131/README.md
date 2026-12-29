# Wired one-arm powers

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-131 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Proofs and computations for this entry

The lower and upper logarithmic powers of the wired one-arm probability constrain both limiting magnetic powers. No assumption that either power converges is needed.

[Interior fourth cumulants and strict growth bounds in the cubic Ising model](Interior.md) · [PDF](Interior.pdf) · [TeX](Interior.tex)

[current_check.py](current_check.py) · [Output](current_check.txt)<br>
[bubble_check.py](bubble_check.py) · [Output](bubble_check.txt)

[Arm events and magnetic fields without assuming a two-point exponent](Powers.md) · [PDF](Powers.pdf) · [TeX](Powers.tex)


Run `python -B bubble_check.py` to check the current identities and finite deletion comparisons on all 64 labeled simple graphs with four vertices. Use Python 3.11 or later with assertions enabled.

## Statement and scope

At criticality the cited wired exponent bound gives $\pi_w(R)\le C_s R^{-s}$ for each $0<s<1/2$.

## Argument and limitations

Apply equation (1.2) of Li, Mei and Xia using the infrared estimate and the axial lower bound. This covers the proposed powers below $7/78$ without validating the mixed-current deletion argument. With Wang the upper estimate also holds for some powers strictly above one half.

The stated special case leaves the wider question unsettled.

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

Yang-Guang Yang, *Wired one-arm powers*, [PC-IDP-01-131](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-131), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The stated power follows from Li, Mei and Xia. The original deletion estimate for the mixed boundary law has no independent certification here. The limiting exponent itself need not exist.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
