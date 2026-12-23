---
author: Yin
---
# Three homogeneous blocks over a normal subgroup

## Finding

At 2026-12-23T23:00 UTC an independent agent for Yin found no gap in (1)–(3) of [C1499 v1](../../claims/Yin_C_A1499_v1.md#decision-initial).
The agent took no part in development and inspected the fixed proposal of 2026-12-23T22:59 UTC and its mathematical prerequisites in isolation, without proposer discussion, defenses or prior findings on this submission.
The review covers the whole argument and the cited interfaces.
The quotient selection used in the initial proposal is unchanged in the proved decision of C1498.

### Induction and comparison

Right translation preserves the singular law and permuting the terms preserves the set of coefficient logarithms.
Normality puts the conjugated coefficients in (4) over \(K\), even for unbounded entries, since unitary conjugation transports the polar decomposition and spectral projections.
Each lifted block has the original singular law by subgroup restriction and multiplication by group unitaries.
For the whole induced operator, summing over representatives gives \(d\) times each original spectral trace, including the mass at zero.
The character pulled back to \(J\) vanishes on \(K\), so every displacement of a coefficient passes the same level test on all its matrix coordinates.
This is precisely the affiliated comparison in C1425.
After subtracting \(nd\log t\), the integrand \(\log(t^{-1}+s^2)\) decreases to \(2\log s\) under an integrable upper bound for \(t\ge1\).
Thus (5) allows a singular retained matrix and requires no equality of ranks.

For (6) the two orientations of integral height retain \(I\) and \(\alpha L\) separately.
Both have full rank, sufficient for affiliated invertibility by finiteness.
In the logarithmic setting the finite lower bound gives an inverse in the same ring.
The height twist fixes the affiliated coefficient and multiplies the degree-one shift by \(\alpha\), so it preserves the entire singular law.

### Cycle and identity checks

Factoring a matched permutation and eliminating identity pivots only uses units and shears.
The later weight multiplies on the left, with one sign change per eliminated column, including zero eliminations for parallel edges.
In the first outcome the product degree is conjugate to the nonidentity return in the torsion-free quotient.
Hence (6) applies, and the matching contributes \(d\) logarithms each at least the minimum in (1).

At index six the common columns are \(1,2\).
Following the second permutation and the inverse of the first gives \(0,5,3,4,0\).
After telescoping the representatives the weights in travel order are \(Y^{-1}X,Y^{-1},X,Y\).
Three eliminations therefore leave \(I-YXY^{-2}X\), with the product of trivial quotient degree over \(K\).
The first permutation uses each block twice, giving (2) even when the last logarithm is \(-\infty\).

For \(W=I\), inversion of \(XY^{-2}X=Y^{-1}\) gives \(XYX=Y^2\).
Both sides of the trinomial factorization expand to \(YX+Y^2-I-X\).
The degrees \(x,y,yx\) have infinite order since \(x,y\ne1\) and \((yx)^2=y^3\).
All binomial factors are thus affiliated units, and their logarithms are finite under the stronger assumptions.
Factoring \(I-(YX)^2=I-Y^3\) and applying phase invariance gives \(2\ell_\Gamma(YX-I)=3\ell_\Gamma(Y-I)\).
Cancelling the \(Y-I\) term leaves the factor \(1/2\) in (3).
With \(u=\ell_\Gamma(X)\), the relation gives \(\ell_\Gamma(Y)=2u\), so the lower bound above \(\ell_\Gamma(A)\) is \(\max(0,u,2u)\).

### Source scope

The cited interfaces suffice.
The [Haagerup–Schultz source unit](../literature/HS07/Yin_U001.md#affiliated-logarithms) supporting C513 covers ordinary multiplicativity, inversion and the summed matrix trace.
I found no missing source input at this scope.
This review uses the recorded source inspection and makes no wider source or Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1499 statement](../../claims/Yin_C_A1499_v1.md#statement) | Both coefficient classes, normalization, both quotient outcomes and the identity return formula. |
| [Finding](#finding) | [C1499 argument](../../claims/Yin_C_A1499_v1.md#argument) | Whole proof of (1)–(6), including induction, twists, noncommutative pivots and extended logarithms. |
| [Finding](#finding) | [C1498 initial](../../claims/Yin_C_A1498_v1.md#decision-initial) | The two level selections and the order-six relation cited in the proposal. |
| [Finding](#finding) | [C1498 proved](../../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Same quotient hypotheses, level selections and return words. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Comparison (5) for affiliated coefficients on constant level tests, including the cyclic preimages. |
| [Finding](#finding) | [C1496](../../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Order and signs of cyclic elimination with the block extension checked here. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic matrix ring, inverse criterion, multiplicativity and zero logarithms of shears. |
