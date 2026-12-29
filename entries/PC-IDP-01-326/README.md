# Transferring a graph law to regular bipartite graphs

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-326 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Extremal graph theory |
| Record | Proposed proof |
| Status in this edition | Partially Resolved |
| Evidence | Proof Proposed |

## Statement and scope

The proposed construction approximates the edge law of a finite connected loopless multigraph in simple bipartite $d$-regular, $d$-vertex-connected graphs with prescribed girth.

## Argument and limitations

The proof builds separated ports in expanding bipartite blocks, balances them around a cycle, verifies connectivity after vertex deletions and bounds strip activity by counting erasures. It preserves the chosen spanning tree distances.

Read the argument as a proposed derivation. Any step marked as necessary or pending remains a proof obligation.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Series reductions at three cluster weights
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A014/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Transferring a graph law to regular bipartite graphs*, [PC-IDP-01-326](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-326), v1.0.0. Associated study [ PC-IDP-01-A014 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A014).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Check the order of limits, degree restrictions and where probes are read after replacement. A sign retained in the limit needs an error estimate smaller than the margin.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
