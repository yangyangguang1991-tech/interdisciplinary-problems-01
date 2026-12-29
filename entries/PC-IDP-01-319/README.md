# A certified local optimum in fifteen activities

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-319 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Partial result |
| Status in this edition | Partially Resolved |
| Evidence | Partial argument |

## Statement and scope

Set $b=11207554721383137$. At the specified five-group center the transition satisfies $b<10^{21}q_c<b+1$ even under independent relative changes of at most $10^{-25}$ in all fifteen activities. Around the refined center the full fifteen-dimensional box of relative radius $10^{-12}$ has a unique interior maximizer, with a bracket of width $2\cdot10^{-50}$ for its value.

## Argument and limitations

Interval bounds on the four probe polynomials extend uniqueness to relative radius $10^{-10}$, with the narrow bracket asserted only on the smaller box. This controls fixed weights throughout each variation in $q$. A global fifteen-variable optimum is still undetermined. Positive definiteness at the refined center, derivative bounds throughout the box and a sign change in the minimum determine the local optimum without a symmetry restriction.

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

Yang-Guang Yang, *A certified local optimum in fifteen activities*, [PC-IDP-01-319](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-319), v1.0.0. Associated study [ PC-IDP-01-A013 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the result

The rational bracket is for the maximum in the specified fifteen-dimensional box on the fixed graph. It gives no upper bound outside that box.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)

## Exact transition calculation

Run **python -B Thresholds.py** with assertions enabled using Python 3.11 or later. Compare the [output](Thresholds.txt) of the [independent computation](Thresholds.py). It tests one varying activity and the full local Hessian. These bounds concern the indicated neighborhoods.

## A larger activity box and an eight-digit refinement

The local maximizer remains unique on the larger relative box of radius $10^{-11}$. Its value lies in a bracket of width $10^{-58}$. See the [center and certificate](Derivation.md).

[Proof](Refinement.md) · [Combined manuscript](article.tex)
