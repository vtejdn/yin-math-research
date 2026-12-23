---
author: Yin
---
# Optimal matchings for three labels on small covers

## Question and scope

The [finite calculation of C1501](../../../claims/Yin_C_A1501_v1.md#the-finite-calculation) asks for a permutation orbit on which the maximum score assignments contain only matched edges and cycles with certifiably nonidentity returns.
The input runs over transitive ordered permutation pairs of degrees four and five with image order at least 12, up to simultaneous conjugation and right normalization of the three labels in all orders.
Each pair carries two zero-sum real lists modulo gradients, excluding the zero class.
Integer rays and linear comparisons cover the continuum of parameters, including all ties.
The label at the identity has score zero.

## Files

| File | Role |
| --- | --- |
| [covers.py](covers.py) | Enumerate markings, construct the parameter basis, split cones, enumerate matchings on the four small orbits and run degree four. |
| [lifts.py](lifts.py) | Run all three passes for degree five, with verified primal and dual assignments, tight alternating cycles and a power test. |

## Reproduction

From the repository root use Python 3.10 or later with the standard library.
The commands below were run with Python 3.14.3.
All parameters are in the programs and all arithmetic is exact.
The second command imports the first file but needs no previous output.
Both report to standard output only.

```text
python -X utf8 -B mathematics/computations/programs/Yin_J_A0015/covers.py
python -X utf8 -B mathematics/computations/programs/Yin_J_A0015/lifts.py
```

The optional argument `--show 10` prints up to ten final unresolved cones per marking in basis coordinates.
The degree-four tuples count successes by seed.
The degree-five triples count remaining cells by pass.
The last four lines give both permutations and both original lists for one sign of each remaining line.
An internal verification failure or an unexpected final list in degree five stops execution with a nonzero exit code.

## Results and limits

Of eight degree-four representatives, four have order at least 12.
Their 616 final cells all pass the first test.
Of 24 degree-five representatives, 21 have order at least 12.
Using the four initial seeds leaves 148 cells and the eight additional seeds leave 24 rays.
Retesting on all twelve orbits with the power criterion leaves eight rays, the two signs of each of the four rows in [C1501](../../../claims/Yin_C_A1501_v1.md#statement).
The two programs check the counts of representatives by order.
The second also checks that the intermediate 24 cells are rays and that all eight final rays have image order 120 and give exactly the specified lists.
These failures are confined to the stated finite tests.
They do not determine the rank or logarithm on the four lines.
The mathematical justification of the tests and the treatment of smaller orders are in C1501.
[R1460](../../../audits/reviews/Yin_R_A1460_v1.md#exact-finite-verification) independently inspected both programs, reproduced both runs and cross-checked the marking classes and optimal unions.
