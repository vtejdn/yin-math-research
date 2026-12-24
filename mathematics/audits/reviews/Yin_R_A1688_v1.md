---
author: Yin
---
# Three terms detected by motions in dimension three

## Finding

At 2026-12-24T17:49 UTC I independently reviewed the full statement and argument of [C1728 v1](../../claims/Yin_C_A1728_v1.md#decision-initial) as submitted at 17:44 UTC.
I was the isolated reviewing agent for Yin and took no part in development.
I received the fixed proposal, access to the necessary mathematical inputs, the governing rules and neutral standards.
I saw no development dialogue, defense, other version or prior finding on this proposal.

**The alternatives and the consequences of the first one are proved at the stated scope.**
The eight lines describe what the tests leave undecided.
This review makes no assertion of failure on any line and does not assess completion of a broader problem.

### Geometry and characters

The homomorphism \(P\mapsto\det(P)P\) preserves invariant subspaces and its kernel consists of the scalar transformations in the image.
In particular the rotation group is nontrivial.
The two fixed poles of each nonidentity rotation give the displayed orbit count.
Two singleton orbits or a two-point orbit would yield an invariant line, using the difference in the latter case.
This leaves the three orders \(12,24,60\).
The selected stabilizer order occurs once in each case, so antipodes belong to the same orbit and the original linear group also preserves it.

The sum of the axis projections is symmetric, commutes with the rotations and has trace \(m\), forcing the scalar \(m/3\).
For six axes the order-five stabilizer cycles the other five, so their common squared inner product with the fixed axis is \((2-1)/5\).
After orientation the relation \(S^2=5I\) forces degree two on the five remaining vertices, hence the specified cycle.
The Gram matrices therefore realize exactly the required coordinates, and a Gram-preserving permutation of the spanning vectors extends to an orthogonal map.

The score identity follows by moving \(P_g\) across the inner product.
The gradient map on the three-dimensional space of lists has trivial kernel by irreducibility.
If the pair were a gradient then every element in the linear kernel would have zero score on a spanning set, so the motion would factor through the finite linear image.
Right normalization still generates the same group since the original identity supplies the translating element among the new labels.

On a seed orbit the coordinate permutation gives the required cocycle by reindexing the sum.
Restriction at the seed is additive on its stabilizer, and changing to coset representatives adds a gradient as in [C1501](../../claims/Yin_C_A1501_v1.md#characters-and-permutation-orbits).
Its total on every matching vanishes.
The [potential construction](../../claims/Yin_C_A1493_v1.md#retaining-the-union-of-the-optimal-matchings) used in C1496 allows parallel edges.
Every simple cycle containing an edge outside the optimal union has strictly negative gain, so the small increase there preserves all cycle inequalities.
Negating the subtracted row potential gives exactly the sign of \(p\) in C1728.

### Finite verification

I inspected [solid.py](../../computations/programs/Yin_J_A0016/solid.py) and the invoked routines in [covers.py](../../computations/programs/Yin_J_A0015/covers.py) and [lifts.py](../../computations/programs/Yin_J_A0015/lifts.py).
I ran the unrestricted [J16 command](../../computations/programs/Yin_J_A0016/readme.md#reproduction) under Python 3.14.3 and summed the marking rows.
The counts by projective and full order agree with the claim.
As a separate check I reconstructed six-axis signs from the image of the first vector and the five incident inner products, and enumerated both groups using permutation multiplication tables.
Partitioning ordered pairs by conjugation and all six right normalizations gave exactly one program representative per eligible class.
The \(1248\) eligible three-axis pairs and \(9120\) eligible six-axis pairs gave \(12\) and \(32\) classes respectively.

The two coefficient lists use the extended rows of the Gram matrix up to a common scale, and the elimination inserts gradients first.
Each pivot operation preserves the span with the earlier rows and the retained original vectors give a complement of dimension three.
The integer-pair comparisons distinguish opposite signs by squares, and multiplication by the positive choice of conjugate followed by division by the common divisor preserves ray orientation.
The seed action composes with the inverse permutation as required for the chosen scores.

The \(26\) initial relatively open orthants include all nonzero coordinate supports.
Choose an optimum at the sum of the generating rays.
If it is optimal at every ray, a competitor ties it at a strictly positive combination exactly when all the separate differences vanish.
If a competitor beats it at one ray, the improving difference has both signs, since it is nonpositive at the sum.
Cancelling the opposite contributions of two rays gives a positive multiple of the new ray with either one old ray left or neither.
These three disjoint cases preserve independence and cover the equality face.
Each split reduces the number of rays with nonzero value for that comparison, and subsequent subdivisions preserve its fixed sign.
Only finitely many matching differences occur on the finite list of orbits.

The sum of the verified row and column bounds equals the matching sum, so every optimum uses only tight edges.
A tight alternative belongs to an optimum exactly when it closes an alternating cycle, including a loop after contraction.
In a second run I recomputed these edges by strongly connected components of the tight graph and checked the cycle test using the shortest literal period of each return word, composing in reverse travel order.
A nontrivial permutation of any repeated root implies a nonidentity return by torsion-freeness.
The results agreed on all \(2047\) three-axis calls and \(70969\) six-axis calls to the assignment solver, including ray and rational-coordinate tests.

The first pass certified \(1400\) and \(47736\) cones and left \(10\) and \(18\) single rays.
On a remaining six-axis ray the normalized scores on generators differ from scaled actual scores by a gradient.
Consequently every relation still has zero scores, and all word scores lie in \(\mathbb Z[\sqrt5]\) by addition, subtraction and permutation.
The rational coordinate is additive and commutes with permutations, so it preserves these relations and yields valid stabilizer characters.
It resolved \(2,2,6,2\) rays at markings \(11,12,16,19\), respectively.
I compared both permutation prefixes and both expanded score lists on the remaining rays with all eight table rows, including the two different lines at B10 and the signs of \(\sqrt5-1\).
Each row occurs with both signs.

### Consequences and sources

The [consequences in C1501](../../claims/Yin_C_A1501_v1.md#consequences-of-the-selection) use only the selected graph at this stage.
A lifted cycle has no circuit because its return has infinite order.
The highest occupied columns therefore have a singly reached row on an isolated edge or at an end of their finite part of a path.
Reversing the edges and negating levels proves the other product assertion after inversion.

For blocks, the [induced entries and comparison in C1499](../../claims/Yin_C_A1499_v1.md#induction-and-homogeneous-binomials) require normality of the coefficient kernel alone.
The pulled-back levels compare all displacements of a given block alike, as required by [C1425 (5)](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets).
The representatives telescope to conjugation of the return, so [cycle elimination](../../claims/Yin_C_A1499_v1.md#return-products) gives a binomial of infinite order degree with zero kernel and nonnegative logarithm under the respective hypotheses.
Each matching contributes one block per column, giving the minimum bound after division by the index.
Right translation permutes the corresponding finite-set questions and multiplies the operator by a unitary.
I used these established comparisons at their indicated scope without reauditing the underlying analytic theory.

The submitted proof gives the pole count locally but omits attribution of this classical step.
I checked the same count and stabilizer triples for a nontrivial finite subgroup of \(SO(3)\) in the proof of Theorem 10.2 in [Pavel Etingof, *Groups Around Us*, Lecture 5, §10, p. 22](https://math.mit.edu/~etingof/groups.pdf#page=22).
This is an attribution correction only.
The proof needs no external classification assumption.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1728_v1.md#statement) | Both alternatives, all eight lines and the product and homogeneous block consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1728_v1.md#argument) | Whole proof including the rotation reduction, cover construction, exact assignment calculation and rational-coordinate test. |
| [Finding](#finding) | [C1501](../../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) | Right normalization, orbit characters and consequences of a selection at arbitrary finite index. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Realization of the optimal union by potentials on a possibly nonnormal cover. |
| [Finding](#finding) | [J16](../../computations/programs/Yin_J_A0016/readme.md) | Both models and every seed, direction and remaining score list, including the invoked J15 operations and full rerun. |
