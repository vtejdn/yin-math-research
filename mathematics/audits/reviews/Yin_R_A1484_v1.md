---
author: Yin
---
# Polynomial potential tests for rectangular matrices

## Finding

At 2026-12-24T00:58 UTC an independent agent for Yin checked the full statement and argument of [C1525 v1](../../claims/Yin_C_A1525_v1.md#decision-initial) as submitted at 00:56 UTC.
The reviewer took no part in development and received the fixed proposal, its required mathematical inputs and the review rules in isolation, without development dialogue, defenses or earlier findings on this submission.
The rank assertion holds directly, and the logarithmic bound and its zero-cost consequence follow given [C1524](../../claims/Yin_C_A1524_v1.md#statement).
That premise was open in the supplied decision and was checked here only for applicability.
I found no gap in the deduction.

The right side of (1) is finite even at a multiple root, so compact support rules out atoms in each marginal.
The exceptional fibers where all coefficients of a nonzero polynomial in its last variable vanish lie in the zero set of one nonzero coefficient.
Induction and atomlessness thus give the exact null-set hypothesis of C1512.
Clipping gives a Borel corner logarithm bounded above on compacts.
The companion calculation in C1521 represents each slice having a finite value with mass at most \(hd_i\), since any mass at zero in the companion Brown measure contributes nothing.
Constant and identically minus infinite slices are allowed.
The missing weight goes to the zero kernel at infinity, including weight one when the finite set is empty.

Monicity makes reduction of \(x^{m_p}\) integral over the Gaussian coefficient ring, and the tensor positions keep all substitutions commuting with each other and the original coefficients.
The worst negative exponent is bounded below by \(-a\), including when some \(v_i=0\).
At each fixed nonzero \(\xi\) the finitely many critical values exclude only null sets of phases.
Evaluation on the distinct roots gives an invertible scalar change of basis on each remaining fiber.
Its logarithm and that of its inverse cancel under multiplicativity even for a singular block.
Only the original bounded matrices need spectral integration, so clipping before the limiting logarithm requires no integrable bound on these inverses.
Each of the \(m\) diagonal blocks has trace mass \(h\) and scaling contributes \(-h a t\) per block.
The normalized sum over the root tuples, averaged in the independent phases, has exactly the product law in C1524.
This proves (4), also for \(m=1\) when all tests are at infinity.
At \(\xi=1\) any specified root fixes its phase, so the atomless product rank calculation gives total rank \(mh\).

Cyclic permanence iterates over all fresh Haar coordinates.
Padding and the conjugate blocks in realification give nonnegative omitted-zero logarithms for the rectangular Gaussian integral sections.
The diagonal partial isometry leaves their output Gram matrices unchanged because its final projection is the input support bound for each section.
Thus C1514 applies with inherited trace \(mh\), even for a constant polynomial by taking a positive degree bound.
Dividing its corrected circular mean by \(m\) gives \(f_{\mathbf p}(tv)+(\alpha/m-ha)t\).
Its finite nonnegative infimum is its limit at infinity, so the signed slope, the lower bound for all \(t\) and the finite nonnegative initial value required by C1524 all follow.

In the last construction the central substitution gives \(|A|^{2j+3}\) on \(e\).
C1512 bounds this dependent evaluation by the scalar maximum, already at most \(\rho\) by support.
Reflection preserves monicity, Gaussian integrality and the reduced value at roots.
The two independent normal tuples therefore cost \((2j+1)\rho\sum_i d_i c_i\) in (3).
Finiteness there forces rank \(\rho\) for the product, and the partial isometry identifies its omitted-zero logarithm with the full corner logarithm.
Each individual factor has rank \(\rho\) by C1512, so every nonempty consecutive subproduct has rank \(\rho\) by factorization and C1523 applies repeatedly.
The adjoint polynomial at the reflected law has the same positive singular law as \(P(Z)\).
The lower bound excludes either fixed logarithm being minus infinity, and the two outside contributions vanish after division and passage to the limit.
Equality of ranks permits C1521 (2) for the original tuple.
Rank zero gives zero omitted logarithm, and finitely many coordinates permit taking all costs to zero together without fixing the tests.

The cited interfaces suffice for source coverage at this scope.
For similarity I used the recorded HS07 multiplicativity result on bounded elements after normalizing the corner trace and restoring its mass.
I did not re-audit the original source proof, the prerequisite claims or any wider Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1525_v1.md#statement) | All hypotheses, rectangular rank and logarithmic bound, empty tests and arbitrarily small costs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1525_v1.md#argument) | Whole deduction through the amplified sections, product integration and removal of the corner, assuming the stated C1524 premise. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Diffuse products, normalized corners and the dependent substitution bound. |
| [Finding](#finding) | [C1514](../../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Corrected circular means and section limits in trace mass \(mh\). |
| [Finding](#finding) | [C1515](../../claims/Yin_C_A1515_v1.md#decision-reviewed-square-test) | Cyclic permanence for the group determinant inequality. |
| [Finding](#finding) | [C1518](../../claims/Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Rectangular padding and Gaussian integer realification. |
| [Finding](#finding) | [C1521](../../claims/Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Compact support, slice representation and comparison at equal ranks. |
| [Finding](#finding) | [C1523](../../claims/Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Alternating construction and equal-rank product inequality. |
| [Finding](#finding) | [C1524](../../claims/Yin_C_A1524_v1.md#decision-initial) | Statement only, including expanding circles and signed slopes, assumed for the integral bound. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity under bounded scalar similarity in each fiber. |
