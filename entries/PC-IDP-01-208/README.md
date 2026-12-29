# Adding adjacent probes

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-208 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

The exact input to the implication is stated in the local derivation.

## Three-terminal pressure estimates

In the separate notation below take the shared endpoint of the probes as the hub. Section 3 identifies the sign of their covariance directly. A path avoiding the hub makes one of the tree summands positive. This also gives the strict numerical conclusion independently of the five-state table hypothesis.

Run `python -B tree_check.py` with Python 3.11 or newer and assertions enabled.

[Tree bounds and pressure proof](Tree-bounds.md) · [Rational tests](tree_check.py) · [Output](tree_check.txt)

## Statement and scope

The proposed decomposition of the Rayleigh difference gives strict negative correlation for two positive probes precisely on a common simple cycle in the indicated class.

## Argument and limitations

The numerical adjacent-edge sign has earlier proofs. The coefficient expansion and strictness argument impose extra requirements.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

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

Yang-Guang Yang, *Adding adjacent probes*, [PC-IDP-01-208](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-208), v1.0.0. Associated study [ PC-IDP-01-A012 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A012).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Distinguish edge inclusion from terminal connectivity. Check whether a claim is coefficientwise or only numerical, and whether it assumes a specified graph reduction. A crossing ratio requires positive crossing mass.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[Companion calculations](Additional-results.md)

Section 6 of [Tree bounds](Tree-bounds.md) characterizes equality in the lower covariance comparison and bounds the strict difference by a product of incident differences in two smaller graphs. The [exact calculation](tree_check.py) includes both lower and upper comparisons.
