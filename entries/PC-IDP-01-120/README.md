# Strictly subquadratic growth

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-120 · First edition · v1.0.0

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

Run `python -B bubble_check.py` to check the current identities and finite deletion comparisons on all 64 labeled simple graphs with four vertices. Use Python 3.11 or later with assertions enabled.

## Statement and scope

For the cubic free Ising model $X_R/X_t\le C(R/t)^{2-\epsilon}$ for $R\ge t\ge1$ and $0\le\beta\le\beta_c$, with $\epsilon>0$.

## Argument and limitations

An arbitrarily long interval of nearly quadratic growth would violate the interior fourth-cumulant estimate. The direct proof does not assume a thermal scaling theorem.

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

Yang-Guang Yang, *Strictly subquadratic growth*, [PC-IDP-01-120](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-120), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

To pass from saturation to an exponent improvement one needs a fixed scale ratio at which a uniform deficit holds across the entire parameter range.

For example, suppose $X_{bt}\le (1-\eta)b^2 X_t$ uniformly for some fixed integer $b>1$, $0<\eta<1$. Iteration with $j=\lceil\log_b(R/t)\rceil$ and monotonicity gives $X_R/X_t\le C_b(R/t)^{2-\epsilon}$ with $\epsilon=-\log_b(1-\eta)$. Obtaining this deficit from the proposed compactness argument requires the full set of limit and regularity hypotheses.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Comparison at the first unstable radius

[Conditional estimate](thermal.pdf) · [TeX source](thermal.tex). The uniform conclusion uses the susceptibility comparison of [Goel, Theorem 7.1](https://hexagonmath.org/2612.07009v1).

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Additional derivation

[Critical relative growth and its temperature range](Consequence.md). The note gives the assumptions and links to the mathematical statements used.

[Further mathematical details](Further-details.md)
