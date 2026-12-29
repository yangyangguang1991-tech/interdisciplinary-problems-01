# A criterion for bounded digit memory

**Yang-Guang Yang** / [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544) / [PC-IDP-01-154](https://github.com/yangyangguang1991-tech/interdisciplinary-problems-01/tree/main/entries/PC-IDP-01-154)

## Continuations and output

Consider a deterministic recursion with an initial carry and finite input alphabet, producing one output symbol per transition. Assume it is defined on every finite input word. Declare two reachable carries equivalent if they yield the same future output word for every continuation. If a finite-state transducer implements the same map, any two input prefixes ending at its same state must lead to equivalent carries. Consequently the number of carry classes is bounded by the number of states.

Conversely, if the number of classes is finite, for each class and input digit choose a representative and use its next output and successor class. The output is independent of the choice by testing that single digit. Equality on longer continuations beginning with that digit shows equality of all future outputs of the successors, so the next class is also well defined. Induction on word length proves equivalence of the machines.

For example, start at zero and let one digit increment a nonnegative counter silently with output zero. A second digit decrements it if positive and reports one exactly when the counter was zero before that transition. From two values $a<b$, a string of $a+1$ decrements distinguishes them. If instead one always reports parity and increments on every digit, the counter grows unboundedly yet only two states are needed. Thus a numerical carry bound and a finite-state bound differ. Applying this test to a specific proposed correction requires the actual recursion and separating continuations. It cannot by itself disprove the approximation conjecture.

[Sources and related work](references.md)
