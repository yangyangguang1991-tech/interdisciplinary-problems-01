# A dimension-independent transition at high noise

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-168 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Analysis of Boolean functions |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

For sufficiently small nonzero absolute correlation and $49/100\le q<Q(|\rho|)$, only signed dictators maximize $J_q$. In dimensions at least two the two-bit orbit ties them exactly at the crossing and is the only maximizing orbit on a uniform interval just above it.

## Argument and limitations

After the local expansion, uniform bounds exclude means close to the endpoints. A first-level comparison leaves only two types of limiting extremizer. Rigidity and a strict estimate against small changes give the dimension-independent statement. The constants are existential.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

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

Yang-Guang Yang, *A dimension-independent transition at high noise*, [PC-IDP-01-168](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-168), v1.0.0. Associated study [ PC-IDP-01-A010 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A010).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Check the normalization of the entropy difference, the allowed means and the dimension. The threshold theorem requires small nonzero absolute correlation. Endpoints have extra ties.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
