# A parity test for four powers

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-137 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Local derivation

[Entry-specific derivation](Derivation.md)

## Statement and scope

For $P=B^a$, $Q=B^b$, $a,b$ positive coprime and distinct, the common-base criterion predicts approximation precisely for opposite parity.

## Argument and limitations

The exponent set has mask $(1+x^a)(1+x^b)$. The tiling test gives the parity condition. The common-step reduction and necessity are detailed in the section on compression using Johnson's framework.

The conclusion requires the indicated inputs. The calculation cannot certify its own premises.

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

Yang-Guang Yang, *A parity test for four powers*, [PC-IDP-01-137](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-137), v1.0.0. Associated study [ PC-IDP-01-A008 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A008).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Necessity uses the cited reduction from bounded-progression approximation to a translational tiling on a single multiplicative axis.

At a primitive root of order $2^j$, $1+x^a$ vanishes exactly when $v_2(a)=j-1$. When both exponents are odd, a period divisible by four therefore forces at least $v_2(N)-1$ powers of two in the complement size, but that size is $N/4$. In the opposite parity case the unused binary positions supply a direct complement, and the explicit digit construction proves sufficiency.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Further mathematical details](Further-details.md)

## Four signed powers

For exponents $0,a,b,a+b$ with distinct positive $a,b$, approximation with a bounded number of progressions is equivalent to $v_2(a)\ne v_2(b)$. No coprimality assumption on these two integers is needed.

[Derivation](Four-powers.md) · [Combined manuscript](article.tex)

## Companion argument

[From progression approximation to valuation factors](Transfer.md) · [PDF](Transfer.pdf) · [TeX](Transfer.tex)
