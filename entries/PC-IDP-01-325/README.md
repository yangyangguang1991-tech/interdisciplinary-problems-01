# Fourth-power decay in the iterated limit

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-325 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Statement and scope

For fixed $0<q<1$ and fixed positive separation, the extremal absolute covariance of disjoint edges multiplied by $d^2$ is of order $(c-q)^4$ as $d$ tends to infinity first and then $c$ decreases to $q$. The graph class is simple with maximum degree at most $d$ and activity $c/d$.

## Argument and limitations

Four simultaneous explorations give the upper bound. Matched clique blocks give the lower bound and the positive-part version when a positive finite witness exists at this $q$. The companion paper on the critical window gives the joint order for absolute covariance at fixed positive separation on simple graphs of maximum degree at most $d$. Its lower examples have negative covariance. The joint rate for the positive part and restrictions on girth or regularity require separate arguments.

The stated special case leaves the wider question unsettled.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Connected spanning counts [2745995003438988821, 48532505376895461077, 350363554127435316515, 6192298626368348601635]
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Fourth-power decay in the iterated limit*, [PC-IDP-01-325](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-325), v1.0.0. Associated study [ PC-IDP-01-A013 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The limiting procedure is ordered. An estimate in a simultaneous critical window needs bounds uniform in both the scale and distance from the threshold.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md) · [A joint critical window](Critical-window.md) · [A joint critical window source](Critical-window.tex) · [A joint critical window PDF](Critical-window.pdf)
