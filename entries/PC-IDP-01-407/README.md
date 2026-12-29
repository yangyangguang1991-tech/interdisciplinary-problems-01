# Higher local rank near independence

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-407 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Matroid theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

For free rank at most $d\ge4$ the proposed condition adds $1-q\le1/(2\sqrt{6d\,14^d d!})$.

## Argument and limitations

The rank bound counts both probes on the terminal minor. The essential-operation argument brings the rank of this minor within the free-rank budget. A uniform positive leading contribution then dominates all terms involving further boundary variables.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Response counts 9 6 and binary determinant {6: 58, 5: 104, 4: 25, 7: 12, 8: 1, 3: -116, 2: -100, 0: 16}
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A016/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Higher local rank near independence*, [PC-IDP-01-407](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-407), v1.0.0. Associated study [ PC-IDP-01-A016 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A016).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Respect the chosen deletion and contraction convention, rank, dual rank and scope of the activity limits. Coefficients at one corner do not determine all mixed boundary directions.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## A sharper count and a larger interval

A flag representative that was recorded as a blocker cannot use the same class again. Counting only the remaining choices gives $K_R=2\cdot8^R R!$ in the general bound. Centering the complementary weights yields $D\succeq 3P/8$ for $1-q\le1/\sqrt{R K_R}$, also with the alternative $K_R=64^R$ in the graphic case.

Run **python -B flags_bound.py** with Python 3.11 or later and assertions enabled. The [test](flags_bound.py) covers 6,692 configurations and 121,128 ordered sample pairs. See [expected output](flags_bound.txt).

[Derivation](Flag.md) · [Combined manuscript](article.tex)

The [dual comparison](Flag.md#a-stronger-comparison-on-both-sides-of-duality) strengthens the coefficient bound to $D\succeq3P/5$ in the same rank or dual-rank interval. See the [exact tests](flags_dual.py).
