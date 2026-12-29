# A strip bound for the period difference

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-166 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Mathematical physics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

For the stated pair in the specified normalization, $P_+-P_->2^{-295}$.

## Argument and limitations

The strip from $-26$ to $65/32$ gives weights $161/897$ and $736/897$ at $-3$. Raising to the power 897 and using the strict lower bound at this point yields the exponent 295. The rational computations check the finite steps of the argument.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Conditional exponent 16123/54
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A009/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A strip bound for the period difference*, [PC-IDP-01-166](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-166), v1.0.0. Associated study [ PC-IDP-01-A009 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A009).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

An interval computation uses the specified normalization and convergence strip. Check pole cancellation and the boundary of the strip before shifting a contour or claiming a better exponent.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## The strengthened period bound

Run `python -B strip285.py` here with Python 3.10 or later, without optimization. Compare the [expected output](strip285.txt). This calculation checks the partition minima for both angular graphs, the radial bounds and the rational sine product in the square-integrable boundary argument.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
