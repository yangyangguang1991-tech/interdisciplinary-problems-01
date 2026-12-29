# The permutation used by the transfer program

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-225](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-225)

The exact output relabeling in the function `oriented_cases` is the list $[2,0,1]$ on zero-based indices. Its action on one-based labels is
$$
 1\longmapsto3,\qquad 2\longmapsto1,\qquad 3\longmapsto2.
$$
Thus it is a cycle. Its effect on the distinguished label agrees with the transposition of one and three. The difference between the two conventions is a swap of the two remaining output labels, which fixes the unordered pair in $P_{12}$. The full relabeling acts on every face, and each face is sorted again before the terminal states are generated. One cannot keep a previously ordered child tuple fixed while changing only its printed labels.

The independent orbit comparison minimizes over the swap of the two queried labels and permutations of the nondistinguished interior labels. At each order it checks both equality of the sets of canonical forms and equality of the lengths, thereby detecting duplicated representatives. The $164$ direct expansions are four per task. Only the two-input case tests all $130^2$ products in that separate comparison.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `transfer/`, keep `proof40.py`, `vertices41.py`, `cross41.py`, `formula41.py` and `refine41.py` together. Run `python -B vertices41.py`, `python -B cross41.py` and `python -B formula41.py` before the larger calculation `python -B refine41.py 1`. This uses NumPy. The last argument is the worker count. For the integer calculation in `coefficient-check/`, run `node --max-old-space-size=4096 verify.js transfer` with Node.js 24.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
