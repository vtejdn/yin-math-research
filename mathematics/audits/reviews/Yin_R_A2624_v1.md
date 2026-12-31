---
author: Yin
---
# Rank and logarithms with at most one rational relation among the occurrences

## Finding

At 2026-12-31T01:00 UTC an isolated agent who had no part in developing the proof independently checked the entire statement and argument of C2642 v1.
The initial inputs were the fixed mathematics, the indicated direct dependencies, the original Task contract and the applicable rules.
The reviewer saw no prior assessment of the proof, development discussion or author defense.
I find the argument valid for all the stated matrices and coefficients.

Passing to \(H\) preserves the spectral trace by the decomposition into right cosets, with the identity vector in the copy on \(H\).
For a sublist, a relation in the rational abelianization of its own subgroup maps to a relation in that of \(H\), extended by zero on the omitted indices.
Thus the bound of one on the relation dimension passes to all coordinate submatrices.
Occurrences count separately even at identical positions.
Numerical static matrices satisfy both static hypotheses of C2641 for every character, including the zero character.
The coefficient for a fixed choice of occurrences is the signed complementary minor times the selected scalars, since the variables distinguish the choices.
Thus absence of a feasible choice gives the asserted rank loss, and existence makes the full square eligible for C2641.
Strict separation on the finite projected support allows rational approximation and scaling, so a vertex with a single preimage gives the coefficient bound by C2641 (1).
This includes the nonzero constant polynomial with no occurrences.

In the remaining case a difference between two binary exponents in one fiber generates the lattice kernel, since a nonzero coordinate has modulus one and the rational kernel has dimension one.
On its support \(S\) the two endpoint patterns are forced by the signs of this difference.
Restriction modulo its span descends to the real projected space and has the same value at every vertex.
Consequently even interior feasible exponents restrict to the same affine line, whose binary points are exactly those two patterns.
This reasoning precedes any cancellation on collecting equal projected exponents.

Multiplication by \(L_M^{-1}\) turns simultaneous row replacements at \(A\) into identity rows off the replaced set and the principal block \(C_{A,A}\) after elimination.
Full rank is equivalent to feasibility of the toggled choice by the coordinate pivots in C2641.
Thus a nonsingular principal block meeting \(S\) must contain it, and the block on \(S\) itself is nonsingular.
On a shortest cycle through a specified vertex, a supported permutation must use all vertices in the cycle through that vertex.
Its first deviation from the given order would skip a vertex and shorten the cycle through the specified start.
The unique determinant term therefore survives.
Applying this inside any proposed cycle meeting only part of \(S\) excludes that cycle.
It follows that the permutation on \(S\) is a single cycle and any additional arrow there would close a cycle on a proper subset.

The cycle on \(S\) has weight zero, so the maximal mean in C2641 is zero.
On the vertex set of a shortest zero cycle through an outside vertex, every supported permutation has the same total weight, since weights depend only on sources and the potential differences telescope.
Nonpositivity forces equality on every arrow used.
The preceding shortening argument now stays within equality arrows and again gives a nonzero principal determinant.
The toggle would be a third maximizer, impossible at the exposed projected point.
This proves the asserted description of \(C_0\), including a loop when \(|S|=1\).

For \(q\ne1\), eliminating in reverse order leaves
\[
   1+(-1)^{l-1}\left(\prod_{j=1}^l c_{e_j}C_{e_j,e_{j+1}}\right)q,
   \qquad e_{l+1}=e_1 .
\]
The group factors occur in forward order because the incoming entry multiplies the outgoing entry on its left.
All scalar factors are nonzero.
Torsion freedom makes every nonzero power of \(q\) have trace zero, giving the uniform circle law.
Rotation and the integrable domination in C2639 cover modulus one, with no atom at zero.
Factoring out the larger modulus otherwise gives the claimed nonnegative full logarithm, so C2641 (2) yields the bound at \(M\).

For \(q=1\), a path between successive visits to \(S\) must end at the cycle successor.
After deleting interior repetitions, any other endpoint would close a cycle missing a member of \(S\).
Prepending a fixed path from the last visit to \(S\) determines the first hit from each outside vertex in the same component, even if the concatenation repeats an interior vertex.
The recursion returns \(q^{-1}W_{e_1}=W_{e_1}\).
It gives \(W_i^{-1}k_iW_j=1\) on every internal arrow out of \(S\) and \(W_j=W_i\) on other internal arrows.
Thus the change works on entire diagonal blocks.
If a diagonal block of size \(d\) has rank at most \(d-1\), the corresponding prefix of columns loses at least one unit of dimension, and later columns add at most their number.
For injective blocks of finite logarithm, C513 permits elimination with their affiliated inverses and gives additivity of the full logarithm.
Neither argument requires deleting off-diagonal blocks to preserve arbitrary singular ranks.
Splitting the common linearization by invertible operations preserves nullity for both \(T\) and \(Z\).

The remaining abelian images are independent because conjugation fixes the images, inversion changes signs and the relation is supported on \(S\).
Rational extension of the prescribed heights followed by a common positive scaling suffices for strict maximization.
For each block, elimination of the unitary diagonal in the new linearization preserves nullity and full logarithm.
Its scalar determinant is the block polynomial times \(\prod_i x_i^{-1}\).
The added entries are now separate diagonal occurrences with inverse labels, so C2641 detects a rank loss for the zero polynomial and exposes each nonzero coefficient separately by the corresponding signs of the heights.
The same alternatives for a constant block follow by numerical elimination.
Disjoint variable sets give a unique product for each nonzero coefficient of the product polynomial.
In C2641 (4) the scalar row scalings leave the prefactor \(\det L_M\prod_{e\in M}a_ex_e\).
After setting \(x_e=1\) on \(S\), sign changes and translation of the remaining exponent vectors are injective.
The prefactor therefore converts the block bound exactly to a coefficient bound for the specialized determinant, including when no variables remain.

In a smallest submatrix of nonintegral rank \(t+\theta\), deletion of any column loses at least \(\theta>0\).
Submodularity bounds each earlier increment below by this loss, so every proper prefix adds one per column by integrality and the unit upper bound.
The final increment lies strictly between zero and one.
The same argument for rows forces both dimensions to be \(t+1\), contradicting the square alternative.
The resulting integer ranks permit successive coordinate selection in both directions as in C2641.
At equal positive rank the minor and the matrix have equal positive spectral mass, and compression decreases upper singular counts.
Integrating the increasing truncated logarithm and then removing the truncation gives the required lower bound for the omitted logarithm.
Boundedness controls its positive part, rank zero gives zero, and every nonzero coefficient used for integral data has modulus at least one.

The direct mathematical inputs cover the cited uses, and I found no missing source for a further substantive step of C2642.
This review accepts the indicated results at their stated scope and does not re-audit their upstream proofs or literature.
For A0006 v2 the nonnegative bound applies only to torsion-free instances satisfying the occurrence hypothesis.
The unrestricted individual and uniform questions remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2642 statement](../../claims/Yin_C_A2642_v1.md#statement) | All quantifiers, square alternatives, coefficient bounds, rectangular rank and omitted logarithms. |
| [Finding](#finding) | [C2642 argument](../../claims/Yin_C_A2642_v1.md#argument) | Entire proof, both ordered product cases, specializations and passage to rectangles. |
| [Finding](#finding) | [C2641 statement](../../claims/Yin_C_A2641_v1.md#statement) | Static hypotheses, rank upper bound and both maximizing comparisons. |
| [Finding](#finding) | [C2641 argument](../../claims/Yin_C_A2641_v1.md#argument) | Coordinate selection, submodularity, row replacements, identity (4), cycle potentials and equal-rank compression as used here. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Inverses, multiplicativity and block shears in the summed trace. |
| [Finding](#finding) | [C2639 circle integral](../../claims/Yin_C_A2639_v1.md#the-two-lifts-and-the-logarithm) | Infinite-order law and the logarithmic integral at modulus one. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and scope of the restricted lower bound only. |
