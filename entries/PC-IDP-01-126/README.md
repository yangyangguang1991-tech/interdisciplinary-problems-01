# A spectral zero-free interval in any real direction

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-126 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Proofs and computations for this entry

A spectral-radius condition gives an entire complex polydisk free of zeros. It implies the real-direction bound by taking coordinatewise moduli.

[Interior fourth cumulants and strict growth bounds in the cubic Ising model](Interior.md) · [PDF](Interior.pdf) · [TeX](Interior.tex)

[current_check.py](current_check.py) · [Output](current_check.txt)<br>
[bubble_check.py](bubble_check.py) · [Output](bubble_check.txt)

[Lee-Yang zero counts and even cumulants from finite cubes to infinite volume](Zeros.md) · [PDF](Zeros.pdf) · [TeX](Zeros.tex)

[zeros_check.py](zeros_check.py) · [Output](zeros_check.txt)

Run `python -B bubble_check.py` to check the current identities and finite deletion comparisons on all 64 labeled simple graphs with four vertices. Use Python 3.11 or later with assertions enabled.

## Statement and scope

For a finite zero-field ferromagnetic Ising graph and a nonzero real vector $v$, the characteristic function in direction $v$ is nonzero for $|t|<1/\rho(V^{1/2}PV^{1/2})$, with $V=\operatorname{diag}(|v|)$ and $P_{xy}=\sqrt{\langle\sigma_x\sigma_y\rangle}$.

## Argument and limitations

The multivariate disk theorem gives stability after a local fractional linear change. The discriminant inequality, entrywise integral comparison and contradiction at a first zero work even when some entries of $v$ are negative. Only the later scale estimates need infinite-volume inputs.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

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

Yang-Guang Yang, *A spectral zero-free interval in any real direction*, [PC-IDP-01-126](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-126), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep the temperature, boundary condition, field and volume fixed when applying each comparison. Cumulant and shell estimates require uniform constants before any limit.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
