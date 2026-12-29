# Edge-disjoint paths and binomial comparison

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-A018 · First edition · v1.0.0

How sharply can consecutive distance tails be compared with binomial and Poisson laws? The sharp trial budget for distance and the additional two-column representation for flow have distinct proofs.

[Article PDF](article.pdf) · [TeX source](article.tex) · [Bibliography](references.bib) · [Extended checks](code/README.md)

| Entry | Subject of the record | Assessment |
| --- | --- | --- |
| [PC-IDP-01-441](../../entries/PC-IDP-01-441/README.md) | Poisson parameters inferred from distance tails | Partially Resolved |
| [PC-IDP-01-442](../../entries/PC-IDP-01-442/README.md) | A binomial comparison with an edge budget | Partially Resolved |
| [PC-IDP-01-443](../../entries/PC-IDP-01-443/README.md) | The Poisson conjecture for a facial pair | Partially Resolved |
| [PC-IDP-01-444](../../entries/PC-IDP-01-444/README.md) | All thresholds from the disconnection probability | Partially Resolved |
| [PC-IDP-01-445](../../entries/PC-IDP-01-445/README.md) | The first zero-length cluster | Partially Resolved |
| [PC-IDP-01-446](../../entries/PC-IDP-01-446/README.md) | A leaf dominates both answers to every ancestral query | Partially Resolved |
| [PC-IDP-01-447](../../entries/PC-IDP-01-447/README.md) | A three-edge warning about inspection order | Partially Resolved |
| [PC-IDP-01-448](../../entries/PC-IDP-01-448/README.md) | A stopped-subtree inequality | Partially Resolved |
| [PC-IDP-01-449](../../entries/PC-IDP-01-449/README.md) | Lowering the threshold on the residual network | Partially Resolved |
| [PC-IDP-01-450](../../entries/PC-IDP-01-450/README.md) | An exact identity for the Poisson slack | Partially Resolved |
| [PC-IDP-01-451](../../entries/PC-IDP-01-451/README.md) | A concave curve from two binomial tails | Partially Resolved |
| [PC-IDP-01-452](../../entries/PC-IDP-01-452/README.md) | The tangent obtained by adding one trial | Partially Resolved |
| [PC-IDP-01-453](../../entries/PC-IDP-01-453/README.md) | Strict decrease in the number of trials | Partially Resolved |
| [PC-IDP-01-454](../../entries/PC-IDP-01-454/README.md) | Lowering both binomial indices | Partially Resolved |
| [PC-IDP-01-455](../../entries/PC-IDP-01-455/README.md) | A convex function of the conditional probability | Partially Resolved |
| [PC-IDP-01-456](../../entries/PC-IDP-01-456/README.md) | The moving tangent at the lower endpoint | Partially Resolved |
| [PC-IDP-01-457](../../entries/PC-IDP-01-457/README.md) | Trial accounting in an adaptive exploration | Partially Resolved |
| [PC-IDP-01-458](../../entries/PC-IDP-01-458/README.md) | Comparing a leaf to an affine bound | Partially Resolved |
| [PC-IDP-01-459](../../entries/PC-IDP-01-459/README.md) | Backward induction with a shared record | Partially Resolved |
| [PC-IDP-01-460](../../entries/PC-IDP-01-460/README.md) | Sharpness at a fixed tail probability | Partially Resolved |
| [PC-IDP-01-461](../../entries/PC-IDP-01-461/README.md) | The sharp uniform binomial budget | Partially Resolved |
| [PC-IDP-01-462](../../entries/PC-IDP-01-462/README.md) | Log-concave tails without a Poisson comparison | Partially Resolved |
| [PC-IDP-01-463](../../entries/PC-IDP-01-463/README.md) | A Poisson comparison without log-concave tails | Partially Resolved |
| [PC-IDP-01-464](../../entries/PC-IDP-01-464/README.md) | Enumeration of binary distance laws | Partially Resolved |
| [PC-IDP-01-465](../../entries/PC-IDP-01-465/README.md) | Rational checks of the binomial lemmas | Partially Resolved |
| [PC-IDP-01-466](../../entries/PC-IDP-01-466/README.md) | All terminal positions on complete bipartite graphs with three hubs | Open |

## Local check

Use Python 3.11 or later with assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Exact tails on independent parallel routes 25
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018/code/) carries the computational appendix.

## Sources and attribution

1. [Nikita Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19)
2. [Gladkov, event definitions](https://arxiv.org/pdf/2408.08457v2#page=17)
3. [Gladkov, manuscript](https://arxiv.org/abs/2408.08457)
4. [Gladkov, Conjecture 1.4](https://arxiv.org/pdf/2408.08457v2#page=2)
5. [Integer flows and capacities](https://arxiv.org/abs/2406.07838)
6. [van den Berg and Kesten, Inequalities with applications to percolation and reliability](https://doi.org/10.2307/3213860)
7. [Barlow, Marshall and Proschan, monotone hazard rates](https://kylewoodward.com/blog-data/pdfs/references/barlow%2Bmarshall%2Bproschan-the-annals-of-mathematical-statistics-1963A.pdf#page=1)
8. [Saumard and Wellner, review of log-concavity](https://arxiv.org/abs/1404.5886)

## Citation

Yang-Guang Yang, *Edge-disjoint paths and binomial comparison*, [PC-IDP-01-A018](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018), v1.0.0.

## A random source cut

[Exact finite check](code/terminal-arcs/README.md) and [transcript](code/terminal-arcs/observed.txt).

## Binomial comparison with bounded increments

[Separate proof](code/terminal-arcs/paper.pdf) and [editable source](code/terminal-arcs/paper.tex). This includes arbitrary independent admissible capacities on directed arcs with one common tail or head.

## Extension to six

The [matching theorem](code/terminal-arcs/paper.pdf) permits arbitrary independent edge probabilities and a fixed subgraph if the maximum possible matching size is at most six. The [certificate](code/terminal-arcs/six.py) verifies a finite polynomial inequality used in the proof. A bipartite graph gives a directed random intermediate layer.

## Matching number seven

The [terminal arcs supplement](code/terminal-arcs/README.md) contains the proof and finite certificates. The unrestricted network question remains open.

## Separated events and the highest matching gain

The [projection calculation](code/terminal-arcs/separated.py) verifies the scalar step from two through eight independent coordinates with exact rational brackets. Run `python -B separated.py` in its directory using Python 3.12 with assertions enabled. Compare the [interval counts](code/terminal-arcs/separated.txt). The proof appears in the section on separated events in entry 466 and study A018. In the matching application the deterministic baseline cannot improve by adding a single sampled edge.

The [separate paper on product spaces](code/separation/separation.pdf) gives a direct proof for every finite dimension. It includes the final comparison for the gain in a sampled matching subject to the single-addition hypothesis.

## Related results on maximum flow

Cao and Xiao prove the general weak log-concavity conjecture. Their first version uses orientation reversal. Their second version treats feasibility of integral demands and additional dependent choices. The equality question and the fitted Poisson comparison require separate arguments.

- [Xu Cao and Wenxuan Xiao, Log-Concavity of Maximum Flows in Random Networks](https://doi.org/10.5281/zenodo.25332540).
- [Disjoint paths and log-concavity in random networks](https://doi.org/10.5281/zenodo.25720964).
- [Branden and Huh, Lorentzian polynomials](https://arxiv.org/abs/1902.03719).
