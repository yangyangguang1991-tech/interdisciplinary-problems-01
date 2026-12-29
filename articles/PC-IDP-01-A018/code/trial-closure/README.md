# Trial closure

Checks every pair from 125 ordered parameter profiles with trial budgets one through four and parameters in quarters. Each interior bound is witnessed by dyadic bracketing with integer arithmetic.

Run Python 3.12 with assertions enabled. The program uses only the standard library. This is a finite check of the specified step.

~~~sh
python -B check.py
~~~

~~~text
Profiles 125 unordered pairs 7875
Nontrivial bounds for sums 23982 and minima 7486
PASS exact rational comparisons
~~~

## Tail comparisons for sums and monotone systems

The [research paper](paper.pdf) gives the addition theorem and the generalization from minima to increasing Boolean rules on threshold indicators of independent inputs. This includes order statistics and bottleneck values. The system description is standard. See [Dukhovny and Marichal, Theorem 2](https://arxiv.org/pdf/0809.1332#page=5). Run [the second program](systems.py) with Python 3.12 to check all 166 nonconstant increasing four-bit rules on the five listed profiles, with 103,750 cases and 143,942 nontrivial bounds. See the [second transcript](systems.txt).

~~~sh
python -B systems.py
~~~

The addition result is also part of the main study. The result is used in entry 466. It leaves the question for arbitrary networks open. The [editable manuscript](paper.tex) can be built with pdflatex using the command below.

~~~sh
pdflatex -no-shell-escape -halt-on-error paper.tex
~~~

The comparison with ultra-log-concavity refers to [Liggett's theorem](https://doi.org/10.1006/jcta.1997.2790) as stated in [Yu, Theorem 2](https://arxiv.org/pdf/1010.2043#page=4). Compare [Gladkov, Conjecture 10.2](https://arxiv.org/pdf/2408.08457v2#page=19). These references describe background and the scope of the question. No exhaustive priority claim is made.
