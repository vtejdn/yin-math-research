---
author: Yin
---

# Division points, their closed face and the prime spectrum comparison

## Finding

At 2026-12-29T17:28 UTC an isolated agent outside proof development and revision independently checked the full statement and argument of [C2393 v2](../../claims/Yin_C_A2393_v2.md#statement) for Yin.
The inspected working file had Git object ID `21de6ef9556149c93a87a48a0d62bb207ac89ce2`.
The review used the Task contract, the fixed Claim and its mathematical inputs without development discussion or prior review conclusions.
Only after reaching a verdict on v2 did the reviewer compare the v1 body for the change concerning visible points.

**All four conclusions hold as stated.**
The comparison of the rank space, division points and base spectrum applies to the base ring part of A0009 v6.
This finding covers neither the other structural modules nor completion of the Task.

### Projected equations and the two summands

In C982 the free left module on variables and witnesses modulo the equation rows gives witnesses for each implied formula.
The resulting column shear and elimination leave just its witness block, which verifies independence of the presentation.
Projection cancels the intermediate witness rank, and the graph of a matrix gives the image and kernel identity for additive subgroups.
These calculations also apply at zero mass by the size bound.
The addition map has kernel isomorphic by projection to the intersection, giving (4).
For nested formulas of equal dimension, monotonicity and (4) force equality after both intersection and sum with any fixed formula.
Subtracting the dimensions of intersections with the kernel then gives equality for images.
Passing through the common intersection justifies the substitutions modulo zero dimension, including transitivity.
Since \(M(E^n)\subseteq\operatorname{im}M\), the two defects in (1) give precisely (5) and are nonnegative affine functions of finitely many coordinates.

For the first summand, (5) bounds an iterated image by the image of the left factor on \(E^n\), and the kernel formula bounds it by the right factor's image.
For the second, \(M\) on \(V\) and on \(V\cap W\) has the same kernel, with \(V,W\) as in the Claim.
Its two image dimensions therefore differ by \(d(V)-d(V\cap W)\).
Applying this calculation to \(E^n\) in place of \(V\) gives difference zero by (5), so \(d(V\cap W)\ge ne\).
This proves the less immediate product bound.
Projection to the second output block yields both triangular inequalities, since the first diagonal image lies in the kernel and the added powers of \(E\) split by blocks.
Direct sums and the unit give the asserted additivity and masses, and (4) recovers \(\rho\) as the sum.

In (6), intersecting \(BE^n\) with \(\operatorname{im}C\) loses no dimension upon further intersection with \(E^m\).
The second test together with the first replaces \(\operatorname{im}C\cap E^m\) by \(CE^l\) there.
The restrictions of \(B\) to \(E^n\) and \(H\cap E^n\) again have the same kernel, proving (6).
Putting \(H=E\) gives \(d_{\rho_E}(E)=e\) and \(d_\sigma(E)=0\), so when \(0<e<1\) the two parts normalize to opposite endpoints.
Conversely at either endpoint the powers of \(E\) have full or zero dimension, so the tests hold and (3) returns the whole rank or zero.
Linearity thus forces each unnormalized part even if one has zero mass.

### Boundary, measures and restriction

In C814 the full square pivots meet both identity rank requirements for localization.
The border formula in C844 subtracts the pivot size, preserving integrality and turning every nonzero scalar of the faithful quotient into a unit at an integer rank.
Conversely elimination over a division stalk gives integer ranks and computes unary dimensions as dimensions of right subspaces of a single copy of that stalk.
Successive coordinate projections of any image and their kernels express its rank as a sum of unary dimensions.
Thus endpoint values force integrality and determine both terms of any nontrivial convex decomposition of an integer rank.
At an extreme point of the intersection of the faces, a fractional unary dimension would give distinct normalized summands by (6), a contradiction.

The rank axioms are closed in a product of compact intervals.
The minimal compact face argument and separation in the locally convex real product give the closed convex hull conclusion, including emptiness when there are no integer ranks.
On the compact integer locus the unary tests separate points, are clopen indicators and multiply by intersection.
Their span therefore contains indicators of all finite Boolean combinations, which suffice for uniform approximation by compactness.
Riesz representation on this compact Hausdorff space gives uniqueness and identifies probabilities with the closed set of positive unital functionals in the product of their coordinate bounds.
The barycenter map is continuous, and its compact convex image contains every integer point and satisfies all the tests.
This verifies the Bauer assertion without a countability assumption.
Entrywise restriction preserves integer values and composes as in C2361, so integration gives the pushforward rule for every unital map.
The zero ring admits no normalized rank.

### Comparing the three functors

For a commutative ring the division subring generated by the image is the fraction field of the quotient by the kernel.
Contraction of primes agrees with restriction, and finite minor tests and scalar levels give both inclusions of the constructible and rank topologies.
On \(M_n(\mathbb C)\) the equivalent orthogonal diagonal units have rank \(1/n\).
Complex elimination uses invertible block matrices and reduces any rectangle to whole identity blocks and at most one partial block.
This forces normalized complex rank and gives emptiness of the integer locus even for \(n=2\), where Reyes's theorem does not apply.
Mixing the two projections of \(\mathbb C\times\mathbb C\) distinguishes the full rank functor from the prime spectrum.

The only change in the mathematical body from v1 is the sentence on restricting arrows.
For every \(y\in Y\), C2346 gives \(\epsilon_X(fy)=\epsilon_Y(y)\), so \(fy\) is visible exactly when \(y\) is visible.
This corrects the contrary assertion in v1.
The field of three elements has three additive characters, two nonzero at the unit, and just one prime.
These cardinalities already exclude the required identification with primes for either the compact groups or their visible sets.
None of the four deductions depends on a failure of visibility preservation.

### The two faithful extreme ranks

With left coefficients the four choices at each subscript have distinct exponent triples, including \((1,-1,1)\) for \(h\).
Independence of the variables and the Laurent degree distinguish words over any field.
Reduction modulo \(\epsilon\) therefore sends every nonzero scalar of the free algebra to a unit, and the pivot \(b\) leaves Schur complements \(0\) and \(\epsilon\).
The latter has right \(D_0\)-image dimension one on a space of dimension two.
This gives the claimed difference with identical faithful scalar ranks.

Full square matrices over \(L\) act bijectively on finite-dimensional right \(D_0\)-spaces and have right \(L\)-linear inverses.
Faithfulness and the border formula identify the kernel of the localization map to \(L\) with the extended rank-zero ideal.
Every nonzero constant reached in division generation has full rank, so its inverse belongs to the image of the stalk.
This recovers \(D_0\) in both cases and then \(\epsilon\) by subtraction in the second.
In a proper convex decomposition each component attains the size bound on every prescribed pivot.
The border formula extends the average to the common localization, and positivity forces both ranks to vanish on its rank-zero ideal.
Entrywise insertion and subadditivity give descent to \(L\).
The unit pivot in the triangular test leaves \(-\epsilon^2=0\), bounding the rank of \(\epsilon\) by \(1/2\).
Unit elimination leaves a matrix over \(\epsilon D_0\), diagonalizable by constant operations since \(\epsilon\) is central.
Thus attainment of the bound forces both components to coincide on every matrix, proving extremality.

### Source scope

The recorded source checks below suffice at the indicated statements and conventions.
Liu and Zhang's valuation agrees after interchanging the coefficient names and negating one block.
Their general simplex theorem and Reyes's obstruction serve as comparisons.
The localization extension and Riesz representation are accepted at the recorded theorem statements and verified hypotheses.
I found no unresolved source issue for these uses and did not recheck the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2393_v2.md#statement) | Both tests and all four conclusions for arbitrary unital rings and the stated examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2393_v2.md#argument) | Whole proof, including (1)–(6), the face and probability identification, functor comparison, stalks and extremality. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Base ring and functor comparisons only. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_A2393_v1.md#why-the-prime-spectrum-obstruction-remains-valid) | Change in the sentence on visible points and its effect on the four deductions only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, sections, unit test and arrows on compact groups and visible points. |
| [Finding](#finding) | [C2361](../../claims/Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | Kernel measurements, rank axioms, pointwise compactness and entrywise restriction. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Invariance, monotonicity, products, projections and matrix images of positive primitive formulas. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realization by full square localization and faithful quotient for unital rings. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Bordered presentations, forced extended ranks and division generation. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Section 2.4 on normalization, rectangular matrices, faithfulness and division envelopes. |
| [Finding](#finding) | [Li21](../literature/Li21/readme.md#yin) | Theorems 2.4 and 8.4 in arXiv v2 for the full square maps used in C814. |
| [Finding](#finding) | [LZ26](../literature/LZ26/readme.md#yin) | Lemma 4.9 and Theorem C in arXiv v1 for comparison. |
| [Finding](#finding) | [BHV08](../literature/BHV08/readme.md#regular-probability-measures) | Appendix A.3, p. 316 of the draft, for positive functionals on a compact Hausdorff space. |
| [Finding](#finding) | [Rey12](../literature/Rey12/readme.md#yin) | Theorem 1.1 in arXiv v3 on set-valued extensions and complex matrix size at least three. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorem 37.3 on compact products with arbitrary index sets. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Theorems IV.3.9 and V.7.4 for separation and the closed convex hull of extreme points. |
