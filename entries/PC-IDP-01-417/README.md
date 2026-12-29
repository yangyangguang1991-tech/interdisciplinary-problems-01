# Counting paths that may share vertices

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-417 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Construction check |
| Status in this edition | Construction reviewed |
| Evidence | Finite check proposed |

## Mathematical supplements

[Entry-specific derivation](Derivation.md)

## Statement and scope

In independent bond percolation put $f(k)=\Pr(K\ge k)$, where $K$ is the maximum number of edge-disjoint open paths between two distinct vertices. The question is whether $f(k)^2\ge f(k-1)f(k+1)$ for every $k\ge1$.

## Argument and limitations

The disjoint occurrence operation uses disjoint open edge witnesses. Each such witness contains a path, and conversely the edge sets of disjoint paths witness the occurrences. Replacing these witnesses by internally vertex-disjoint paths changes the question. Gladkov states the conjecture in Section 1 and specifies the event in Section 9.

The construction belongs to the cited source. The check concerns the identified instance.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Integer tail comparisons on 125 paths
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A017/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Counting paths that may share vertices*, [PC-IDP-01-417](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-417), v1.0.0. Associated study [ PC-IDP-01-A017 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A017).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Specify the two terminal sets, independence of lengths and the embedding. A planar dual argument needs the relevant boundary incidence. The finite threshold and its limiting version have different equality cases.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

## General flow theorem

[Xu Cao and Wenxuan Xiao](https://doi.org/10.5281/zenodo.25332540) prove maximum-flow tail log-concavity for independent nonnegative integer capacities with log-concave tails on general networks. Their [further paper](https://doi.org/10.5281/zenodo.25720964) covers edge-disjoint open paths on locally finite graphs. The planar argument here recovers the cofacial case. This log-concavity result alone does not give the fitted Poisson comparison.
