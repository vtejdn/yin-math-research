---
author: Yin
---

# Independent review of the common multiplier list and the conjugacy orbit in C2285

## Finding

At 2026-12-29T07:29 UTC I independently reviewed the whole [initial proposal of C2285 v1](../../claims/Yin_C_A2285_v1.md#decision-initial) for Yin.
I was a separate agent with no role in proof development.
I received the fixed proposal and read its needed mathematical inputs without proposer discussion, defenses or prior review findings.

**Mathematical finding.** All three assertions pass at the stated scope.
For each padded shape the coefficient slots make C2282 applicable with fixed labels and automorphisms on the reference realization.
Its bound counts the union over all parameter tuples there.
Consequently an excess multiplier on a second realization has error at least \(\eta\) on the reference even at the second realization's tuple.
The gap is at least \(\eta/2\), and summing the bounds and minimizing the tolerances handles the finite choice of shapes.

Every dimension in the defect is a difference of ranks obtained by adding rows to a kernel system.
The marks include the transformed coefficients' group labels, so these matrices require no action on a limiting group.
Agreement through increasing radii gives one common marked limit on a subsequence and convergence of all star moments of the bounded word tuples.
If both sides recovered all fixed complex ranks, C972 would give uniform slope comparison to this same target on each side.
For each matrix the limit of its slope under positive dilations is its nullity.
The uniform bound includes every dilation and hence bounds the rank discrepancy even for moving coefficients.
This contradicts the fixed defect gap.

Under (1), right cosets give exactly the same regular spectral measures and the subgroup inclusions preserve coefficient sums.
C476 therefore rules out the discrepancy at fixed \(C\).
Finitely many lists then suffice, and the enlarged polynomial system is stable under coefficient automorphisms fixing the algebraic numbers by C476.
Every transcendental element has infinitely many images by translation in a transcendence basis.
The resulting algebraic list also covers any restrictions on conjugate slots.

For torsion-free markings the limit satisfies the power rule, and the separate product markings in C449 remain torsion-free and converge.
A fixed integral nullity fails to converge, with the same failure for its square Gram matrix.
Upper semicontinuity forces a subsequence below \(h-2\rho\).
For each \(j\) a continuous minorant supported below the threshold and equal to one at zero has limiting integral at least \(h\).
The strict lower bound \(h-\rho\) on its integral and the strict upper bound on nullity hold together on a finite word neighborhood.
C447 supplies a recursive realization and a two-generator embedding by words depending only on the marking length.
C413 supplies arbitrarily late odd indices for each pair.
The intervening embeddings preserve the summed spectral measures by right cosets.

The linearization uses one fixed triple since all substitutions are fixed words.
The extension of inputs includes the original vector and has output norm \(\|Yx\|\).
Its image of the low spectral space is closed and has the original dimension by the bounded coordinate inverse.
It intersects the strictly higher spectral space only in zero, so its dimension is at most that of the new low spectral space.
Unique reconstruction gives equality on kernels, leaving at least \(\rho\) of positive mass at or below \(e^{-j}\).
The common norm bound controls the positive logarithm while the negative integral has magnitude at least \(j\rho\).

A uniform lower bound for this template excludes that sequence and thus gives the local cardinality bound and finiteness.
Algebraicity in part 1 uses the additional coefficient invariance there.
An error strictly between zero and one forces a nonintegral complex rank by the summed rank formulas, so C1114 applies.
For exact error zero off the unit circle, C2282 gives the individual tail on a finitely generated torsion-free group.
Either individual tail contradicts determinant class.

**Source scope.** The declared project inputs cover the uses checked here, including the [tail conclusion (3)](../../claims/Yin_C_A2222_v1.md#balanced-products) specified by C2282.
I found no missing source at these interfaces.
I took the cited results as inputs and did not re-audit their proofs, external sources or a Task completion chain.
The review establishes neither the occurrence of the proposed excess nor individual divergence from the sequence alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2285_v1.md#statement) | All hypotheses, uniform bounds, conditional conclusions and individual alternatives. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2285_v1.md#argument) | Whole proof from the moving discrepancy through the spectral and individual conclusions. |
| [Finding](#finding) | [C2282](../../claims/Yin_C_A2282_v1.md#decision-reviewed-projected-multipliers) | Tolerance, rank formulas, independent slots and exact off-circle implication. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed ranks and moments imply uniform comparison of slopes. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Common logarithmic bound, marked convergence and coefficient invariance. |
| [Finding](#finding) | [C449](../../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Integral nullity jump on a fixed product sequence. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Semicontinuity, recursive realization and fixed embedding words. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Repeated pairs at odd distances and fixed integral linearization. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free individual implication of a noninteger rank. |
