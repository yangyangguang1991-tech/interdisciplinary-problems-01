# Essential operations and a quantitative margin

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-280 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Conditional argument |
| Status in this edition | Partially Resolved |
| Evidence | Conditional proof proposed |

## Local derivation

The local example includes the full cactus argument. Run `python -B cactus_check.py` with assertions enabled.

[Entry-specific derivation](Derivation.md) · [Tree and cycle cases](cactus_check.py) · [Output](cactus_check.txt)

## Statement and scope

With positive crossing mass and all external operations essential under the finite core hypotheses of at most fifteen interior edges or at most nine interior endpoints, the proposed ratio is bounded in modulus by $1-h\max(x,u)$.

## Argument and limitations

For positive crossing probability this gives $1-\lvert R\rvert\ge h\max(x,u)$. A quantitative reachability bound therefore yields slack.

The conclusion requires the indicated inputs. The calculation cannot certify its own premises.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Sharp path examples 216
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Essential operations and a quantitative margin*, [PC-IDP-01-280](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-280), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

The assumed ratio estimate is used only with positive crossing mass and a lower bound on at least one relevant marginal.

For $R=1-hc/p$, $|R|\le1-h\max(x,u)$ implies $1-R\ge h\max(x,u)$ and $1+R\ge h\max(x,u)$. Hence $c\ge p\max(x,u)$ and $hc\le p(2-h\max(x,u))$. If the two marginals both tend to zero, the numerical slack supplied by this argument can vanish. The $p=0$ branch has to be treated without division.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[Scope of the essential comparison](Additional-results.md)

The [supporting proofs](support/proof.md), [three-cover calculation](support/Cover.md), [marked transfer](support/Marked.md) and [sources](support/references.md) are included here. These materials are reproduced from [PC-IDP-01-261](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/blob/main/entries/PC-IDP-01-261/proof.md).

## A uniform margin at fixed cluster weight

At fixed cluster weight strictly between zero and one, a path after deleting every strong edge characterizes a uniform strict margin as exterior activities vary. The core assumptions are stated in the proof.

[Derivation](Marginal.md) · [Combined manuscript](article.tex)
