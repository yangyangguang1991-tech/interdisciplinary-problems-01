# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-230](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-230)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `transfer/`, keep `proof40.py`, `vertices41.py`, `cross41.py`, `formula41.py` and `refine41.py` together. Run `python -B vertices41.py`, `python -B cross41.py` and `python -B formula41.py` before the larger calculation `python -B refine41.py 1`. This uses NumPy. The last argument is the worker count. For the integer calculation in `coefficient-check/`, run `node --max-old-space-size=4096 verify.js transfer` with Node.js 24.

The four triangular networks form two modules whose shared interface is the pair 45. The negative six-vertex control for the old input family does not invalidate the induction on the strengthened child constraints.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
