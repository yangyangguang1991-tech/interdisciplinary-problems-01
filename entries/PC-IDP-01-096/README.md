# A positive entropy gap outside characteristic three

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-096 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Quantum information |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

For prime dimension $q=p\ge5$ the proposed gap is at least $1/(1200q^{1+2(p+1)/(3p-9)})$.

## Argument and limitations

Use the basis of least rounding cost. Group the off-diagonal entries by affine line and midpoint. A nonzero algebraic integer has norm of modulus at least one. Counting restricted sums and bounding the combined exterior mass give the displayed rate, with a separate exponent for extension fields.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
All nine quadratic bases have five equally probable outcomes.
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A positive entropy gap outside characteristic three*, [PC-IDP-01-096](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-096), v1.0.0. Associated study [ PC-IDP-01-A004 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A004).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

The complete measurement family is the finite-field construction. Distinguish a ray and its orbit from a normalized representative. A complete search under a reflection assumption cannot certify exhaustion without that assumption.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## A bound uniform in the extension degree

The [discrete estimate](Discrete-gap.md) uses the even multiplicity of internal ordered pairs. For $q=p^n$ and $p\ge11$ the resulting lower bound for the entropy excess is at least $1/(1200 q^{7/4})$. The paper gives the sharper exponent for each characteristic, as well as the cases $p=5,7$.

[Paper](Discrete-gap.pdf) · [TeX](Discrete-gap.tex) · [Program](verify_gap.py) · [Output](verify_gap.txt)

For primes $p\ge11$ the affine-plane argument gives the additional bound $\Delta\ge1/(1200 q^{5/3}(2\log q)^{3/4})$. At $p=23$ the exponent can be reduced to $13/9$ in extension degrees at least two, with a different constant. Take the maximum of the applicable lower bounds.

[Proof](Discrete-gap.md) · [PDF](Discrete-gap.pdf) · [Program](plane_gap.py) · [Output](plane_gap.txt)
