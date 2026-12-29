# Magnetization in positive field

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-132 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Proofs and computations for this entry

If the positive-field logarithmic power exists, it is determined by the lower two-point exponent. The proof combines finite-volume comparisons with the wired estimates of Li, Mei and Xia.

[Interior fourth cumulants and strict growth bounds in the cubic Ising model](Interior.md) · [PDF](Interior.pdf) · [TeX](Interior.tex)

[current_check.py](current_check.py) · [Output](current_check.txt)<br>
[bubble_check.py](bubble_check.py) · [Output](bubble_check.txt)

[Arm events and magnetic fields without assuming a two-point exponent](Powers.md) · [PDF](Powers.pdf) · [TeX](Powers.tex)


Run `python -B bubble_check.py` to check the current identities and finite deletion comparisons on all 64 labeled simple graphs with four vertices. Use Python 3.11 or later with assertions enabled.

## Statement and scope

At criticality the cited wired bound implies $M(h)\le C_a h^a$ for every $0<a<1/5$ as $h$ decreases to zero.

## Argument and limitations

The finite plus-boundary derivative is controlled by free susceptibility via the GHS inequality. Optimizing the radius gives the claimed powers, including those below $1/13$. The estimate uses Li, Mei and Xia. Combining their bound with Wang gives powers strictly above one fifth as specified below. Compare the separate claims of Goel.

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

Yang-Guang Yang, *Magnetization in positive field*, [PC-IDP-01-132](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-132), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The field comparison proves powers strictly below one fifth using an external arm theorem. The endpoint and a matching lower bound are outside the deduction.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
