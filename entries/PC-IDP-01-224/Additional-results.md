# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-224](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-224)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. In `transfer/`, keep `proof40.py`, `vertices41.py`, `cross41.py`, `formula41.py` and `refine41.py` together. Run `python -B vertices41.py`, `python -B cross41.py` and `python -B formula41.py` before the larger calculation `python -B refine41.py 1`. This uses NumPy. The last argument is the worker count. For the integer calculation in `coefficient-check/`, run `node --max-old-space-size=4096 verify.js transfer` with Node.js 24.

A positive terminal count of inspected candidates would not contradict successful elimination. The relevant terminal count is the number of candidates with some negative coefficient after the full summation.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
