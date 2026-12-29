# Companion calculations

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-213](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-213)

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. The bag program `transfer/proof40.py` is also supplied as `test-03/check.py` and as `test-04/proof40.py`. Keep the latter next to `test-04/check.py`, which imports it. Run `python -B run.py test-03` for the bag enumeration and `python -B run.py test-04` for the separate checks. The drivers use `test-03/check.py` and `test-04/check.py` with NumPy. In `coefficient-check/`, use Node.js 24 and `node --max-old-space-size=4096 verify.js bags` for the integer computation. The unrestricted negative controls are expected.

The two-face control returns $(0,-2,-2)$ for one witness. The count of 324 refers to all failing assignments of formal input tables. In the entry directory `python -B formal_tables.py` gives the separate calculation recorded in `formal_tables.txt`.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
