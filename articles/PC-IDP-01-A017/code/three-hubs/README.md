# Three hubs

Minimum cuts for 320 residual matching configurations, 300 exact mixtures of the five partitions and 72 tests in the complete bipartite graph on three and four vertices. Each independent-edge test uses 4096 configurations. The first-index tests use integer powers for the three-trial comparison and a bounded logarithm series for the opposite-terminal Poisson comparison. Python 3.12 standard library.

Run in this folder with assertions enabled.

~~~sh
python -B check.py
~~~

Compare standard output with [observed.txt](observed.txt). The check is finite and does not verify hypotheses outside the stated model.
