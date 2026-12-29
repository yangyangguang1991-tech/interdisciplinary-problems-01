# Non-Gaussian subsequential limits

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-115 · First edition · v1.0.0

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

[Macroscopic clusters and normalized spin sums in the cubic Ising model](Observables.md) · [PDF](Observables.pdf) · [TeX](Observables.tex)


Run `python -B bubble_check.py` to check the current identities and finite deletion comparisons on all 64 labeled simple graphs with four vertices. Use Python 3.11 or later with assertions enabled.

## Statement and scope

In the cubic model, normalized spin sums with nonnegative weights at most one and total weight at least a fixed fraction of the box volume have no Gaussian subsequential limit at criticality.

## Argument and limitations

The same holds near criticality through each fixed multiple of the half-mass radius. A uniform fourth-moment gap and preservation of variance suffice.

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

Yang-Guang Yang, *Non-Gaussian subsequential limits*, [PC-IDP-01-115](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-115), v1.0.0. Associated study [ PC-IDP-01-A007 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A007).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Conditional step

Assume a uniform fourth-cumulant deficit for a centered observable of variance one along a weakly convergent sequence.

For centered variance-one variables the deficit gives $\mathbb E X_n^4\le3-\eta$. Thus $\mathbb E[X_n^2\mathbf1_{\{|X_n|>M\}}]\le3/M^2$. Uniform integrability preserves mean and variance in the weak limit. Testing against $\min(x^4,K)$ and sending $K$ to infinity shows that the limiting fourth moment is at most $3-\eta$. A centered Gaussian of variance one has fourth moment three. Equality of fourth moments in the limit is unnecessary. The all-scale result has a separate public attribution in the study.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Additional derivation

[Normalization and the exclusion of a Gaussian limit](Consequence.md). The note gives the assumptions and links to the mathematical statements used.

[Entry-specific derivation](Derivation.md)
