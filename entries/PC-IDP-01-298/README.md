# Origin of the eight-vertex example

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-298 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Attribution note |
| Status in this edition | Literature review |
| Evidence | Source comparison |

## Statement and scope

The Hexagon submission by Heng Guo presents the graph, the edge-correlation counterexample and the subdivision method. Its provenance statement credits GPT-6 Astra with the discovery and Gemini 4 Carbon with drafting the manuscript.

## Argument and limitations

The cited first version treats cluster weights through $10^{-8}$ and a uniform example with 50993 vertices. Public board contributions also discuss extension to other cores and grouped activities.

This comparison concerns the cited versions. It does not establish exclusive priority.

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

Yang-Guang Yang, *Origin of the eight-vertex example*, [PC-IDP-01-298](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-298), v1.0.0. Associated study [ PC-IDP-01-A013 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A013).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

Keep probe activities, base activities and the cluster parameter separate. The fixed-graph optimization is local. A strict edge covariance does not by itself give a four-terminal connectivity counterexample.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.

[Entry-specific derivation](Derivation.md)
