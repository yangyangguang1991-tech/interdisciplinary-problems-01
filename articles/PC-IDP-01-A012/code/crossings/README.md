# Independent checks on finite graphs and quadratic estimates

Run the commands in this directory using Python 3.11 or later with assertions enabled. No external data or third-party modules are required.

~~~sh
python -B crossing.py
python -B quadratic.py
~~~

The [crossing calculation](crossing.py) enumerates every labelled simple graph on two through six vertices for representatives of all possible overlaps of the terminal pairs. Simultaneous relabelling preserves both the property and the graph class. The program computes the components of every possible open set and sums their indicators over subsets. It separately enumerates minimum pairs of paths and checks the boundary costs and disjointness of their replacement events. The [output](crossing.txt) covers 101,586 graph and terminal configurations, including 87,610 feasible cases and 97,078 shortest path pairs. The counts refer to this labelling convention.

The [quadratic calculation](quadratic.py) checks the rational numerical estimates used in the proof for entry 249. Its [output](quadratic.txt) separates the two ranges of the product of degree and attachment fraction. The proof uses the full continuous range. The grid alone gives no bound off its grid and no proof of either graph input.

## Bounds from partitions of the edges

Run `python -B partition.py` with Python 3.12 and assertions enabled. Compare the output of the [program](partition.py) with the [reference](partition.txt).

Every edge of a complete graph through five vertices is either absent or assigned to one of the two parts. The checks test the rank and nullity bounds, minor monotonicity and path certificates. They do not test covariance for all choices of real activities.
