# A borrow criterion for digit differences

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-072 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Additive combinatorics |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

For base $b$ and nonempty digit set $D$, reduction of the difference set modulo $b^j$ has vanishing density precisely when some residue is missing modulo $b$ and the absolute differences miss a consecutive pair in $[0,b]$.

## Argument and limitations

Determinize subtraction by tracking the subset of possible borrows. A missing pair gives a forbidden word of length two. The absorbing alternative gives a geometric sum.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Digit alphabets through base eight 501
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A003/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *A borrow criterion for digit differences*, [PC-IDP-01-072](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-072), v1.0.0. Associated study [ PC-IDP-01-A003 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A003).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Distinguish all labeled subsets from translation classes. In the sum problem keep the diagonal for ordinary sums and discard it for distinct summands. In the profile problem a common density is essential.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## Further results

[The transition matrix when the double state can be lost](Additional-results.md)
