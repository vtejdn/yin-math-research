---
author: Yin
---
# A marked motion test using only three orders

A single three-dimensional action suffices when enough pairwise differences have infinite order in the motion image.
This avoids any hypothesis on the other two-generator subgroups.
The last example has no infinite planar motion image and no nonzero additive real character on a subgroup of index at most five.

I derived this consequence on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) in [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1728](Yin_C_A1728_v1.md#statement) and [C1729](Yin_C_A1729_v1.md#statement).

## Statement

Let \(Q=\langle x,y\rangle\) be torsion-free with \(1,x,y\) distinct.
Suppose \(Q\) acts by motions of \(\mathbb R^3\) with infinite image and finite linear part.
Form the unordered list of orders of the images of
\[
                            x,\ y,\ y^{-1}x .
\]
Use the following two conclusions.

* The **selection conclusion** is the first outcome of C1728, with both unique product assertions and the rank and logarithmic bounds for arbitrary invertible homogeneous blocks there.
* The **scalar conclusion** is injectivity and finite ordinary logarithmic determinant for \(\alpha+\beta x+\gamma y\) with arbitrary nonzero complex scalars, and nonnegative logarithm summed over embeddings for algebraic integers in a common number field.
  In particular the logarithm is nonnegative for Gaussian integers.
  Also, in any crossed product over a division ring by \(Q\), a sum of three nonzero homogeneous terms of the indicated degrees has no nonzero left or right annihilator.

If all three orders are infinite the selection conclusion holds.
If at least two are infinite the scalar conclusion holds.
More precisely, for an irreducible linear part the only lists requiring any further test for the scalar conclusion belong to
\[
                     (2,4,\infty),\quad (2,4,6),\quad
                     (2,6,10),\quad (2,10,10).                         \tag{1}
\]
For the selection conclusion add \((3,\infty,\infty)\) and \((3,6,6)\) to the possible exceptions in the irreducible case.
These are sufficient tests with no claim of failure on the exceptions.

For any fixed finite irreducible linear action \(P\) in dimension three there is another sufficient condition for the selection conclusion.
It suffices that the real vector space of translation cocycles
\[
                  c_{g k}=c_g+P_g c_k
\]
modulo the cocycles \(c_g=v-P_g v\) has dimension at least two.

## Argument

### Orders and cocycles

Right normalization and permutation of three labels preserve the unordered orders since each left difference of the form \(g_i^{-1}g_j\) is conjugated, up to inversion.
For finite linear part the order of an affine motion with linear order \(k\) is \(k\) or infinity according as its \(k\)-th power has zero or nonzero translation.
On the spanning vectors in C1728 this is a finite score test.
For the third element \(z=y^{-1}x\) use
\[
                 w_z(i)=w_x(i)-w_y(z i).
\]
For any of the three elements \(g\) of linear order \(k\), sum \(w_g\) around each permutation cycle.
Vanishing on all cycles is equivalent to zero translation for the \(k\)-th power, since its list repeats each such sum \(k\) divided by the cycle length times.
This test is unchanged by gradients or a common nonzero scale.

For clarity, substitution in the table of C1728 gives the following triples in the order \(x,y,z\).
The middle column gives the linear orders and the last gives precisely the positions with nonzero cycle sum.

| Row | Linear orders | Nonzero positions |
| --- | --- | --- |
| B5 | \(4,2,3\) | \(z\) |
| B6 | \(4,4,3\) | \(x,y\) |
| B8 | \(2,4,6\) | none |
| B10a, B10b | \(3,6,6\) | none |
| H7 | \(2,6,10\) | none |
| H9 | \(2,10,6\) | none |
| H10 | \(2,10,10\) | none |

Thus the first outcome of C1728 suffices outside the six indicated lists in the irreducible case.
The selected cycle bound gives the sum over embeddings by taking any one fixed matching and summing its logarithms, using the nonzero integer norms as in [C1729](Yin_C_A1729_v1.md#scalar-logarithms).
The remaining cases B6 and B10a, B10b also give the scalar conclusion by C1729.
This proves the irreducible order tests.

For the dimension condition, a cocycle gives finite image exactly when it is a coboundary.
Indeed averaging any orbit of a finite image gives a fixed point, and a fixed point conjugates the action to the finite linear action.
For each fixed normalization and choice of axes the score pair modulo gradients is linear in the cocycle class.
Coboundaries give gradients by taking inner products with the vertices, and the map is injective by the kernel argument of [C1728](Yin_C_A1728_v1.md#score-space).
Only finitely many choices of normalized labels, numbering and signs of the pole axes occur for \(P\).
The preimages of all exceptional lines therefore lie in a finite union of subspaces of dimension at most one.
A real plane cannot be covered by this union.
Choose a class outside it and apply C1728.

### A reducible linear part

If the linear part is reducible, an irreducible summand of dimension at most two gives an infinite motion image by orthogonal projection.
Thus [C1498](Yin_C_A1498_v1.md#statement) and [C1499](Yin_C_A1499_v1.md#statement) give the scalar conclusion.
In the special identity-degree case of C1499 use its formula (3) at exact cancellation and otherwise the nonzero signed sum of the two cycle products in [C1496 (2)](Yin_C_A1496_v1.md#statement).
After summing over embeddings the former uses any one original coefficient and the latter the norm of the signed sum, with isolated edges handled by their own norms.

Suppose all three orders are infinite in the original action.
The only alternative to the desired selection in C1498 requires \(xyx=y^2\) after normalization.
Then \((yx)^2=y^3\), so \(y^3\) commutes with both \(y\) and \(yx\) and is central.
Its image has a nonzero translation as a positive power, since \(y\) still has infinite order and the full linear part is finite.
The translation vector is fixed by the full linear image by centrality.
Pairing the translation cocycle with this vector gives a real character nonzero on that power.
After a choice of sign it has a strict maximum on one label, giving the selection at index one.

### An explicit target for a marked quotient

On the standard basis \(e_0,e_1,e_2\) take the two linear maps with lists of images
\[
            X=(e_0,e_2,-e_1),\qquad Y=(e_1,-e_0,e_2).
\]
Use the motions \(p(t)=X t+e_0\) and \(q(t)=Y t+e_2\).
Every torsion-free \(Q\) mapping \(x,y\) to \(p,q\) has the selection conclusion.
Indeed their fourth powers translate by \(4e_0,4e_2\).
The translation of \(q^{-1}p\) is \(-e_1-e_2\), with nonzero pairing against the fixed vector \(e_0-e_1-e_2\) of \(Y^{-1}X\).
Thus all three orders are infinite.

Here are two features of the target \(M=\langle p,q\rangle\) itself.
Its linear image \(D\) consists of all 24 determinant-one signed permutation matrices, since the underlying transpositions generate \(S_3\) and the squares generate the four even sign changes.
Its action is irreducible, since the even sign changes split the space into the three coordinate lines and the permutation action is transitive on them.
The translation subgroup \(L\) lies in \(\mathbb Z^3\) and contains \(4\mathbb Z^3\) by conjugation.

If a subgroup \(H\) of index at most five in \(M\) has a nonzero real character, its restriction to \(H\cap L\) is nonzero because \(H/(H\cap L)\) is finite.
That restriction extends uniquely to a linear functional on \(\mathbb R^3\), fixed by the image of \(H\) in \(D\).
Its orbit has at most five members.
But a nonzero vector stabilizer in \(D\) is cyclic, and the maximum element order is four.
Indeed a signed transposition has order at most four, a signed three-cycle here has order three by the determinant condition, and diagonal signs square to one.
Thus every nonzero orbit has size at least six, a contradiction.

There is also no homomorphism of \(M\) with infinite image in the isometry group of the plane.
Infinite linear image there would give a nonzero real character on a subgroup of index at most two by the finitely generated rotation image, as in [C1498](Yin_C_A1498_v1.md#infinite-planar-images).
For finite linear image its kernel \(J\) would have a nonzero real character by translation.
The same restriction argument gives a nonzero vector fixed by the image of \(J\) in \(D\).
This fixed space is \(D\)-invariant by normality, hence full.
Thus \(D\) would be a quotient of a finite planar linear group and would have a cyclic subgroup of index at most two, impossible by the order bound.
These assertions concern the target, and do not assume that characters of an arbitrary group mapping onto it must factor through it.

## Current assessment

[Selected decision](#decision-reviewed-marked-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:02 |
| status | open |
| reason | The order computations and the marked test with its example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order tests for a single marked action, a cocycle dimension test, and an explicit three-dimensional target with no small-index real character or infinite planar motion image. |
| argument | [Argument](#argument) | Cycle sums for all eight lines, avoidance by varying the class, the central relation in the reducible case and the signed coordinate rotations. |
| dependency | [C1728](Yin_C_A1728_v1.md#decision-reviewed-solid-motions) | The dichotomy, axes, full score table and first outcome. |
| dependency | [C1729](Yin_C_A1729_v1.md#decision-reviewed-complementary-covers) | The three additional scalar cases and the norm argument. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-reviewed-planar-images) | The two planar cases and both annihilator assertions. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Planar logarithms and the exact cancellation formula. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Cycle logarithms including the signed sum for an identity return. |

### Decision reviewed-marked-orders

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:04 |
| status | proved |
| reason | I accept the proof. The actual motion orders distinguish the three scalar cases from the five further reductions. The two screw motions meet the three-order test even though their image has no small-cover character or infinite planar motion image. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Order tests for a single marked action, a cocycle dimension test, and an explicit three-dimensional target with no small-index real character or infinite planar motion image. |
| argument | [Argument](#argument) | Cycle sums for all eight lines, avoidance by varying the class, the central relation in the reducible case and the signed coordinate rotations. |
| dependency | [C1728](Yin_C_A1728_v1.md#decision-reviewed-solid-motions) | The dichotomy, axes, full score table and first outcome. |
| dependency | [C1729](Yin_C_A1729_v1.md#decision-reviewed-complementary-covers) | The three additional scalar cases and the norm argument. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-reviewed-planar-images) | The two planar cases and both annihilator assertions. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Planar logarithms and the exact cancellation formula. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Cycle logarithms including the signed sum for an identity return. |
| review | [R1692](../audits/reviews/Yin_R_A1692_v1.md#finding) | Isolated verification of all order lists, the variation of cocycles, the planar alternative and the explicit quotient. |
