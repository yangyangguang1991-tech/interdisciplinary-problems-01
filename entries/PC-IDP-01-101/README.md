# Fitting matrices on strong graph products

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-101 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Extremal graph theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

For walk-regular graphs with at least one edge per graph the minimum of Li's expression on the real multilinear adjacency span with unit diagonal is $\prod_j n_j c_j^2$, with $c_j=\min_u\mathbb E\sqrt{\lvert1+uZ_j\rvert}$ and uniform eigenvalue $Z_j$ counted with multiplicity.

## Argument and limitations

The conditional one-variable minimum tensors by homogeneity. This optimizes an upper bound and supplies no lower bound on capacity.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Two mask partitions and the spectral value agree. Costs require the original grid.
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A005/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Fitting matrices on strong graph products*, [PC-IDP-01-101](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-101), v1.0.0. Associated study [ PC-IDP-01-A005 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A005).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Li's expression supplies a capacity upper bound. Minimization within a span and local minimality among Hermitian matrices have different domains. For the array, distinguish a row constraint from a complete square extension.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.
