---
author: Yin
---

# The kernel projection does not supply an inverse row for the same matrix

On 27 December 2026 UTC I tested the remaining implication in [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) for Yin's [A0001](../tasks/Yin_T_A0001_v1.md#contract).
This is an exploratory obstruction checked by the main researcher without separate independent review.

## Keeping the original matrix

Take the free group on \(a,b\), torsion-free by cyclic reduction.
In its left regular representation put
\[
      B=3-a-b,\qquad A=\operatorname{diag}(B,0).
\]
Since \(\|a+b\|\le2\), the inverse \(B^{-1}=\sum_{n\ge0}3^{-n-1}(a+b)^n\) converges in operator norm.
The kernel projection of \(A\) is the constant matrix \(\operatorname{diag}(0,1)\).
Yet the equation \(CAA^*=A^*\) of [C2049 (2)](../claims/Yin_C_A2049_v1.md#statement) forces \(C_{11}BB^*=B^*\), hence \(C_{11}=B^{-1}\).

This entry is not a finite sum of right translates of affiliated elements on virtually abelian subgroups.
Indeed every bounded such sum has Fourier support in the union of those right cosets.
To see this take adjoints, and use the independent lamps of [C2046 (1)](../claims/Yin_C_A2046_v1.md#statement) for the corresponding left cosets.
Each summand is fixed by its own lamp translation since the lamp at the identity coset commutes with the subgroup and all its affiliated elements.
The product of the commuting differences therefore kills the sum.
For the bounded sum, at a label outside the union only the empty subset contributes to the coefficient without lamps, forcing that Fourier coefficient to vanish.
This elementary implication uses neither the descent nor the sofic hypothesis there.

The support of \(B^{-1}\) contains every positive word since each occurs with positive coefficient.
Its image under abelianization contains \(\mathbb N^2\).
Every abelian subgroup has image of rank at most one.
Indeed send \(a,b\) to \(I+E_{12},I+E_{23}\) in the integral upper unitriangular group of size three.
The two adjacent entries give abelianization, and the top right entry of the commutator is the determinant of these two-coordinate vectors by direct multiplication.
Commuting words must therefore have dependent images.
Passing to finite index does not change the rational span of the image, so each virtually abelian coset maps into an affine line or a point.
A finite union of these cannot cover the quadrant, as each line meets a square of side length \(n\) in at most \(n+1\) lattice points.

Replacing \(A\) by \(\operatorname{diag}(1,0)\) preserves the kernel and makes the row test immediate.
The example leaves open finding another group-ring matrix with the same kernel or lifting the projection directly under more general support conditions.
