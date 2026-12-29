# Reading an entry

Choose a question in the [entry catalog](CATALOG.md). The entry number is permanent within the volume. Each directory has the statement, its limitations, a mathematical discussion, a complete TeX source, references, software and reuse terms. Its companion study supplies common derivations and places related questions in context. An object describes the underlying structure. A family groups the related problems. The [entry table](Contribution-map.csv) gives local paths.

## What a result covers

A proof proposal is a mathematical argument submitted for scrutiny. A conditional argument assumes the indicated hypotheses. A partial result answers a specified subcase. A counterexample refutes the exact quantified assertion stated beside it. A construction or numerical check has only the domain proved or exhaustively searched. Attribution notes distinguish the original problem, published inputs and derived claims. A question remains open here if the entry gives no general answer.

## Offline use

Extract the complete repository first. With Python 3.11 or newer, run the commands below from its root. The first writes one independent ZIP. The second illustrates a selection of entries. Use a separate destination for each export.

~~~sh
python -B export.py 249 --out one
python -B export.py 6 9 162 199 232 297 466 --out selection
~~~

Use `python -B export.py all --out collection` for all 466 files. Every export contains a companion study PDF and source, all the study programs, local data, expected outputs, citation details and licenses. Keep the extracted directory structure. External links identify cited research and the publication location. Local checks use the supplied files.

To typeset an individual manuscript, run `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error article.tex` in the entry folder. Run twice to resolve references. The volume uses the same command with `IDP-01.tex` in the volume folder. TeX Live with Latin Modern, AMS packages, geometry, fancyhdr, needspace, xcolor, mathtools and hyperref is suitable. Some supplements also use microtype.

See [reproduction instructions](Reproduction.md) for computational dependencies and the distinction between a local example and an exhaustive test.

## Reading each result

1. Find the identifier in [Papers](Papers.md). Read the claim and the hypotheses in its entry. Each entry links to its sources and identifies the relevant companion study.
2. Follow the [direct links to derivations, programs and data](Derivations.md). The article presents the main argument. Separate papers in the same directory develop the subsidiary results.
3. Use **python -B export.py 162 --pdf --out example** to build the entry and include the PDF. Inside an extracted entry use **python -B verify.py**. Its finite example tests the stated special case. For a larger calculation, use the specific command and expected output in the accompanying proof.
4. Cite the entry by author, linked title, identifier and version. Cite the source of a problem or theorem directly as well. The [source list](PROVENANCE.json) distinguishes different versions of a paper. A reference to a later version does not imply separate priority.

## Scope of selected statements

| Entry | Read together | Boundary of the conclusion |
| --- | --- | --- |
| [111](entries/PC-IDP-01-111/README.md) | [Path estimate](entries/PC-IDP-01-111/Midpoint.md) | The deletion correction assumes finite susceptibility. |
| [162](entries/PC-IDP-01-162/README.md) | [Unequal levels](entries/PC-IDP-01-162/Rows.md), [equal levels](entries/PC-IDP-01-162/Levels.md) and [permutations](entries/PC-IDP-01-162/Common-axis.md) | Both matchings must preserve the same axis under the nine-cell assumptions. |
| [249](entries/PC-IDP-01-249/README.md) | [Gluing](entries/PC-IDP-01-249/Three-site-unions.md) and [allocation](entries/PC-IDP-01-249/Marked.md) | The sharpness example concerns the first-order coefficient of the adjusted sum. |
| [261](entries/PC-IDP-01-261/README.md) | [Three covering vertices](entries/PC-IDP-01-261/Cover.md) and [four covering vertices](entries/PC-IDP-01-261/Marked.md) | Four covering vertices may miss one distinct query site. The finite core search is a separate result. |
| [383](entries/PC-IDP-01-383/README.md) | [Flag count](entries/PC-IDP-01-383/Flag.md) | The estimate uses the rank including both probes. The path count needs a graphic representation. |
| [466](entries/PC-IDP-01-466/README.md) | [Interior graph](entries/PC-IDP-01-466/Hubs.md) and [terminal trials](entries/PC-IDP-01-466/Terminal.md) | The 2-core criterion compares the first two tails and does not establish every threshold. |
