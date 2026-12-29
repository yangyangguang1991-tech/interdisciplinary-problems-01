# Child intersections smaller than three

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-202](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-202)

Root the tree at the marked bag. Assign each edge to one bag containing its endpoints. Use the running intersection property to see that a child subtree shares exactly its parent intersection with the exterior, treating all vertices of the bags as present even if isolated. A zero-vertex intersection contributes the entire partition sum of the subtree as a common multiplier. At one vertex the identification removes exactly one component, so the multiplier is the subtree partition sum divided by $q$. Neither case needs a new connection state.

For an intersection of size two let $S,T$ be the child masses for separation and connection, counting the two terminals. Joining to a fixed exterior removes two components except when both sides already connect the terminals, when it removes one. Thus the child contributes $S/q^2$ and one virtual edge of activity $qT/S$. Its quadratic powers of degree $j=0,1,2$ receive factors $q^{j-4}S^{2-j}T^j$, nonnegative at fixed $q$. An arbitrary such child may therefore be used directly as a two-terminal replacement of a single edge on a parent triple.

Only the size-three intersection needs a recursive table. Its three labels occur in both bags and no fourth vertex of the child is identified with the parent. Fill a bag of smaller size to four with private isolated vertices if necessary. Every edge and every two-terminal replacement in the bag can be assigned to one of the two triples in the four-vertex bag that contain both endpoints. On each triple combine all assigned inputs by parallel composition, using the empty triangle for an unused triple. Choose the actual parent intersection as the output wherever a recursive table is required. The four triples contain each vertex three times. Thus only the four-vertex part of the local enumeration and the parallel rule are needed. Padding adds no rank to any state, and its constant component factors cancel upon normalization.

## Companion calculations

The standalone package keeps the programs under `replication/`. In the complete collection the same directory is `articles/PC-IDP-01-A012/code/`, next to the study manuscript `article.pdf`. Take that code directory as the starting point for paths below. Use Python 3.12 with assertions enabled. Run `python -B run.py test-03` for the bag enumeration and `python -B run.py test-04` for the separate checks. The drivers use `test-03/check.py` and `test-04/check.py` with NumPy. In `coefficient-check/`, use Node.js 24 and `node --max-old-space-size=4096 verify.js bags` for the integer computation. The unrestricted negative controls are expected.

The same bag program is supplied as `transfer/proof40.py`, `test-03/check.py` and `test-04/proof40.py`. Keep the last of these in place for its import from `test-04/check.py`.

[Entry](README.md) / [Main argument](proof.md) / [References](references.md)
