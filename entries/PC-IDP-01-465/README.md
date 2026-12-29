# Rational checks of the binomial lemmas

**Yang-Guang Yang** · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) · PC-IDP-01-465 · First edition · v1.0.0

| Field | Assessment |
| --- | --- |
| Subject | Probability theory |
| Record | Computational study |
| Status in this edition | Partially Resolved |
| Evidence | Finite check proposed |

## Statement and scope

The rational grid gives 44217 tangent comparisons, 24084 nested endpoint comparisons and 17925 diagonal comparisons.

## Argument and limitations

The matched parameters are bracketed in the direction required by the monotone tail. Reproducing the three-edge failure is a negative control. The algebraic proof handles the parameters between tested values.

The stated totals are tied to the specified finite search. The local example checks only the quantities listed below.

[Mathematical details](proof.md) · [Standalone TeX](article.tex) · [Source notes](references.md) · [Citation](CITATION.cff)

## Rational grids

Run `python -B tangents.py` and `python -B binomial.py` with Python 3.11 or later. Compare the [tangent output](tangents.txt) and [fitted-tail output](binomial.txt). The two programs use only the standard library. See [tangents.py](tangents.py) and [binomial.py](binomial.py).

For $2\le n\le18$ and $1\le k<n$, take both success parameters independently from the seventeen interior multiples of $1/18$. The two contact identities are checked at every first parameter. The tangent comparison is checked at all $153\cdot17^2=44217$ ordered inputs. The nested comparison uses just those inputs with $A_{n-1,k}(r)\ge A_{n,k}(p)$. The diagonal test requires $k>1$ and $A_{n-1,k-1}(r)\ge A_{n,k}(p)$. Here $A_{m,j}(s)$ denotes the probability of fewer than $j$ successes in $m$ trials of parameter $s$. Both programs also recover the three-edge failure with values $31/32$ and $29/32$.

An additional test uses $2\le n\le10$, $1\le k\le n$ and the seven interior multiples of $1/8$. It checks 378 contacts and 378 strict adjacent-trial comparisons. For $k<n$ it checks 315 nested endpoints and for $k>1$ it checks 315 diagonal comparisons. Each fitted parameter is bracketed by 56 rational bisections. Since a left tail decreases with the success parameter, the left endpoint bounds it from above and the right endpoint from below. Both grids are finite.

## Study calculation

Run this command in the entry directory with Python 3.11 or later and assertions enabled. No network access or third-party package is needed for this check.

~~~sh
python -B verify.py
~~~

After checking the manifest, the program reproduces the following study-level calculation.

~~~text
Exact tails on independent parallel routes 25
~~~

Only this finite calculation is attested by the output. Other claims and cited results require their own arguments. The [study code](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018/code/) carries the computational appendix.

## Citation

Yang-Guang Yang, *Rational checks of the binomial lemmas*, [PC-IDP-01-465](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-465), v1.0.0. Associated study [ PC-IDP-01-A018 ](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/articles/PC-IDP-01-A018).

[Text and code licenses](LICENSE) · [Third-party material](THIRD_PARTY.md) · [Provenance](PROVENANCE.json)

## Scope of the conclusion

A shortest path and a packing of disjoint paths are distinct random variables. Check the terminal placement, the trial count, the direction of the tail and the hypotheses for each series or parallel operation.

To reproduce the full study offline, use the computational appendix bundled with an individual export or the corresponding study directory in the volume. The short program above tests only the displayed calculation.

## Scope of the local check

The program also compares the identifier, statement, title, claim type and evidence description across the local record and manuscript files. The example is shared with other entries in its study. Agreement establishes that the displayed calculation is reproducible. It cannot establish the logical steps in the [argument](proof.md) or a claim of priority.
