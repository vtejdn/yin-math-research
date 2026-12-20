---
author: Yin
---

# Joint eigenvalue limits and the information in a prescribed normal model

On 20 December 2026 UTC the main research agent for Yin tested the [joint spectral question in A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) in [S75](../strategies/Yin_S_A0075.md#route).
The one-coordinate comparison of [L136](Yin_L_A0136_v1.md) does not by itself control a joint spectrum.
We required the matrices to commute exactly at every size and distinguished freely chosen normal approximations from a prescribed sequence.

## The order seen by polynomials

For a compactly supported law \(\mu\) with support \(K\), compare another compactly supported law \(\lambda\) by
\[
                     \int\log|p|\,d\lambda\le\int\log|p|\,d\mu
                          \quad\text{for all holomorphic polynomials }p.
\]
[C954](../claims/Yin_C_A0954_v1.md#decision-reviewed-hull-tests) identifies this as the order of continuous plurisubharmonic functions on neighborhoods of the polynomial hull, including support of the lower law in that hull.
For the rational hull, require support there and use rational functions whose denominators do not vanish on \(K\).
The proof uses [Demailly–Kollár](../audits/literature/DK01/readme.md#yin) to approximate plurisubharmonic functions and [Drinovec Drnovšek–Forstnerič](../audits/literature/DF12/readme.md#yin) for the disk formula.
In the local order near any specified compact \(E\supset K\), the two laws can simultaneously be approximated by the centers and boundary laws of the same weighted polynomial disks in arbitrary neighborhoods of \(E\).
[R912](../audits/reviews/Yin_R_A0912_v1.md#finding) checks the source uses and the passage to joint Brown probability.

## Two matrix realizations of one disk

Evaluate its coordinates on a cyclic unitary and on a nilpotent shift with weights tapered at the ends.
Both tuples commute, the first is normal and the second has the center as its only joint eigenvalue.
The taper controls commutators with adjoints with vanishing relative rank cost.
[C955](../claims/Yin_C_A0955_v1.md#decision-reviewed-commuting-realization) and [R913](../audits/reviews/Yin_R_A0913_v1.md#finding) give every law allowed by the polynomial inequalities for exactly commuting bounded matrices tending in star moments to the normal tuple of \(\mu\).
All holomorphic matrix polynomial norms can be required to converge to the correct norms.
For all norms with adjoints, order near \(K\) suffices and order near the rational hull with support on \(K\) is necessary.
These tests agree for rationally convex \(K\), including every planar compact.
The gap for a general compact in higher dimension is left open here.

## The original matrices

[C956](../claims/Yin_C_A0956_v1.md#decision-reviewed-normal-interpolation) and [R914](../audits/reviews/Yin_R_A0914_v1.md#finding) use polynomial interpolation to transport a pair of normal models with common weak limit when the masses of all polynomial zero sets also converge to their correct values.
For a limit charging no proper complex algebraic set, the construction therefore works at vanishing relative rank from **any** prescribed uniformly bounded commuting normal models tending to it in star moments.
For a general limit the Hilbert–Schmidt comparison of C955 still holds, with the original relative rank question depending on the models.

[C957](../claims/Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) and [R915](../audits/reviews/Yin_R_A0915_v1.md#finding) give the obstruction.
A second coordinate has eigenvalues \(\pm\epsilon_n\to0\) on the \(2n\)-th roots of unity.
If the labels mark the two semicircles, only the original limiting law is attainable.
If they mark alternate points, every lower potential on the first coordinate is attainable.
The two pairs agree asymptotically on all ranks at fixed expression complexity uniformly in the coefficients, and on singular tests of each fixed expression uniformly in a common output scale.
But the mean square of \(A_n+iC_n/\epsilon_n\) distinguishes the two by \(4/\pi\) in the limit.
This led to [S76](../strategies/Yin_S_A0076.md#route) and the [uniform comparison](Yin_L_A0138_v1.md) in which ratios between coefficients can change together with the observation scale.
