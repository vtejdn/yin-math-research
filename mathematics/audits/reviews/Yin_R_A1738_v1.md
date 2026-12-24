---
author: Yin
---

# Rank and logarithm from a maximal minor with two group labels

## Finding

At 2026-12-24T21:43 UTC I independently checked [C1776 v1 through its initial decision](../../claims/Yin_C_A1776_v1.md#decision-initial) for Yin as an isolated agent outside proof development.
I received the fixed proposal, then inspected its mathematical inputs at the uses below and checked a classical determinant identity for attribution.
No development discussion, defense or earlier review of this proposal was supplied or used.

**The statement and proof pass at the stated scope.**
The rank bound controls a possible deficit without asserting the existence of an example with positive deficit.
This finding concerns the claim alone.

The two marked rows and columns give a minor of order two with mixed coefficient \(\pm cd\), so \(r\ge2\).
After the ordinary upper left pivots, clearing the two side blocks restricts the remaining map to the kernel of the top right block and projects its output modulo the image of the bottom left block.
The zero block between the unmarked coordinates prevents any product of labels in this step.
For \(i+j>0\) the resulting map has at most one row or column and formal vanishing survives substitution.
For \(i=j=0\) the mixed coefficient still gives generic rank two on the remaining marked coordinates.
All pivot transformations are bounded and invertible after evaluation, proving the upper rank bound.

For a generically invertible square containing both terms, the uncleared ordinary rows and columns force \(i=j=q\le2\).
For \(q=0\) and off-diagonal entries \(h,l\), the coefficient matrix of \(kp\) has determinant \(k^2\Delta=-cdhl\).
For \(q=1\) this determinant is minus the product of the two slopes of the affine entry, and \(q=2\) leaves \(kp=1\).
Thus in the separated case the diagonal factors use disjoint variables.
An infinite-order generator has Haar spectral law since every nonzero power has trace zero.
The circle calculation gives injectivity and the log of the largest coefficient modulus, including for a zero on the circle and for a square containing only one label.
Triangular factorization adds the diagonal logarithms in the summed trace.
Removing the ordinary change of determinant \(k\) leaves the log of the largest coefficient modulus of \(p\), nonnegative by integrality.
For each positive threshold, the smaller squared modulus has an upper spectral subspace meeting the lower spectral subspace of the larger one trivially.
Projection onto the larger upper subspace therefore gives the trace inequality.
Applying it on both sides via the adjoint, then using equal positive masses \(r\), justifies logarithmic truncation for the rectangular comparison.

For \(\Delta\ne0\), differentiating \(p_x/p=c(F^{-1})_{j_x i_x}\) in \(y\) gives the stated negative product, so both ordinary cross minors are nonzero.
The selected pivot puts the \(a\)-term on the left of \(P^{-1}\) and the \(b\)-term on the right, fixing the order \(ab\).
The commuting Schur complement has rank one.
A nonzero entry off both lines would force separation, and a nonzero side entry supplies a separated maximal minor.
In the remaining case only \(T/k\) survives, with positive support trace by distinctness of \(1,a,b,ab\) and faithfulness.
This reasoning applies to each chosen minor and forces the single corner for a square of full generic rank.

Write \(X=P^{-1}U\) and \(Y=VP^{-1}\).
The inverse right shear sends \((0,v)\) for \(v\in\ker S\) to \((-Xv,v)\).
The adjoint inverse left shear gives \((-Y^*w,w)\) for \(w\in\ker S^*\), since the right shear preserves the range.
These yield exactly the two nonnegative metric corrections, unchanged by zero padding.
Moving \(XK\) across its adjoint gives \(XKX^*\le XX^*\), and the other correction uses \(Y^*LY\le Y^*Y\).
The row and column restrictions thus bound each correction by \((r-1)\log M-\log|k|\).
Together with the middle factor, the total addition to \(\mathcal P(T)\) lies between
\[
 (1-\rho(T))\log|k|
 \quad\text{and}\quad
 2(r-1)\log M-(1+\rho(T))\log|k|.
\]
Here \(|k|\ge1\) and all additions are finite, so the comparison also holds at negative divergence.
For an injective scalar in the full square, finiteness of the trace gives zero adjoint kernel as well, and every correction vanishes.
The conditional coefficient bound uses \(|p|\le M^r\) on the torus and Fourier extraction.
The product of absolute row sums majorizes the full determinant expansion without the torus hypothesis.

### Source scope

The cyclic calculation in C1762 and the metric identities in C347 use neither the small norm hypothesis nor the integral determinant property of their respective main results.
The [circle endpoint calculation](../../claims/Yin_C_A1713_v1.md#an-integral-product-with-independent-orders) agrees with [Den09's normalization](../literature/Den09/Yin_U001.md#mahler-measure).
The bounded HS07 and FK52 formulas apply in the finite tracial matrix algebras and support corners after scaling the normalized logarithms by their trace masses.
I checked their retained source units without reauditing the original proofs.

The cross-minor calculation is the Desnanot–Jacobi identity after moving the marked entries to the first and last diagonal positions.
I checked [Kra99, Krattenthaler, Advanced Determinant Calculus, arXiv:math/9902004v3, §2.3, Proposition 10, (2.16), p. 11](https://arxiv.org/pdf/math/9902004v3#page=11) for attribution.
The single diagonal deletions acquire factors \(c,d\) and the double deletion acquires \(cd\) in the derivatives of the permuted determinant.
The permutation sign cancels in \(p p_{xy}-p_xp_y\).
The proposal derives this identity directly, so the reference supplies attribution only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1776_v1.md#statement) | All maximal minors, rank alternatives, logarithmic bounds, divergence, square equality and both coefficient estimates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1776_v1.md#argument) | Entire elimination, compression, ordered corner and singular shear calculation. |
| [Finding](#finding) | [C1762](../../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic symbol rank and logarithmic mean only. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Complementary metric identities for bounded invertible changes. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular factors with summed trace. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products in finite tracial corners and the invertible congruences in the two estimates. |
