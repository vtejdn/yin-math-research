---
author: Yin
---
# Assignment tests for three-dimensional motions

The [finite part of C1728](../../../claims/Yin_C_A1728_v1.md#exact-assignment-calculation) concerns pairs of signed permutations on three or six axes.
On six axes the signs and permutation must preserve the specified Gram matrix.
The calculation ranges over all nonzero real score classes in each of the resulting three-dimensional parameter spaces.
Its goal is a cover on which the optimal matchings leave only isolated edges and cycles with certifiably nonidentity returns.
The final eight lines are exceptions to the certificate search.
They do not certify a failure of any product or determinant assertion.

## Reproduction

Run [solid.py](solid.py) from the repository root with the [J15](../Yin_J_A0015/readme.md) directory as the explicit argument.
It imports permutation and vector operations, the initial orthants and assertion helper from [covers.py](../Yin_J_A0015/covers.py), and the verified assignment, tight union and return tests from [lifts.py](../Yin_J_A0015/lifts.py).
No prior run or other input is necessary.
Python 3.10 or later with the standard library suffices.
I ran the following command using Python 3.14.3.

```text
python -X utf8 -B mathematics/computations/programs/Yin_J_A0016/solid.py mathematics/computations/programs/Yin_J_A0015
```

All parameters are in the program.
The optional argument `--model 3` or `--model 6` restricts the run to the indicated number of axes.
The program prints to standard output only.
Each marking line gives the number of axes, zero-based marking number, two permutation prefixes, image order, order modulo scalar matrices, number of certified open cones before the rational coordinate test, number remaining at that stage and final number remaining.
In the following lines a pair of integers inside a scalar denotes the coefficients of \(1,\sqrt5\), respectively.
The lists after a remaining direction are the scores on the first half of the vertices for the two generators.

## Result and checks

| Axes | Markings | Cones certified before the rational test | Rays left before that test | Rays left afterwards |
| --- | --- | --- | --- | --- |
| 3 | 12 | 1400 | 10 | 10 |
| 6 | 32 | 47736 | 18 | 6 |

The final rays are both signs of the five lines at markings 5, 6, 8, 10 on three axes and the three lines at markings 7, 9, 10 on six axes.
The rational coordinate test applies only on six axes.
I compared the printed lists with the table in C1728 and checked the totals.
The program checks the marking counts, dimensions, splitting directions, final ray dimensions and exact sets of remaining rays.

The computation uses only integers and exact arithmetic in \(\mathbb Z[\sqrt5]\).
Signs of opposite summands are resolved by comparing their squares.
The second test on a single ray uses the rational part of a score after fixing its scale, as justified in C1728.
All assignment dual inequalities and matching equalities are checked for the actual weights.
The programs test permutation images of words and of roots that repeat literally.
They do not decide arbitrary word equalities in a torsion-free group.
