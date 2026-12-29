---
author: Yin
---

# Independent review of sharp correlated substitution costs and the regularized integral realization

## Finding

At 2026-12-29T03:10 UTC an isolated reviewing agent for Yin checked the whole statement and proof of [C2232 v1 as proposed](../../claims/Yin_C_A2232_v1.md#decision-initial).
The reviewer had no part in developing the proof and received the fixed proposal, its required dependency texts and the review instructions without development discussion, author defenses or prior verdicts on the proposal.
The proof passes at the stated scope.

**Projection costs.**
The support condition gives \(BB^*\le\|B\|^2e\).
In the bound for \(I+YY^*\) only the block on \(e\) grows quadratically, so the coefficient of \(\log^+|z|\) after taking half the summed trace logarithm is at most \(\mathrm t(e)\).
The smooth subharmonicity and disk mass argument of C468 therefore give exactly the mass bound required by (5).
The two laws satisfy the compact support condition in C508, and the smooth planar density ignores the real line even for atomic laws.
Subtracting \(m\log l\) leaves a regularization by \(l^{-2}I\) that tends uniformly to the full logarithm on real inputs by the strict imaginary part bound.
Each isolated coordinate has support bounded by \(I_m\otimes p_i\) even when the argument of the logarithm fails to commute with \(p_i\).
Conditioning on the other independent coordinates gives (2) with the summed trace factor \(m\), including zero change on zero projections.

**Joint law and transport.**
After moving shifts to the right, invariance keeps the allowed coefficients in the commutant of the projections.
Orthogonality and the common scalar law give the same centering constant on every summand at one vertex.
Edge commutation permits the same word reductions as in the original graph product.
Each surviving nonempty reduced centered word has zero graph trace term by term, while the projections in the other tensor factor keep their order.
Thus no commutativity between nonneighboring vertices is needed.
The trace at the identity of the acting group then preserves all mixed star moments, which determine the bounded spectral laws used here.

The two unit triangular realizations and Hermitization of C2214 multiply both the logarithm and the call count by four.
Pairing adjoints bounds the changed principal corner by \(4N_O\) indices, including repeated uses of a call's output.
Under equivariance of the indexed partition, translation to the forced site gives the same stabilizer-fixed \(p_{o,i}\) in every affected entry.
In C1905's finite coset decomposition these coefficients lie in the common base.
The two forced pencils lie in the tensor algebra of that base with the vertex at \(o\), while the same remainder in both evaluations belongs to the algebra off \(o\).
This gives precisely the freeness and common remainder law for C1808 (1) after matrix amplification.
The common complementary block cancels in the real logarithms, and testing the imaginary part on the graph of \(-Z_{22}^{-1}Z_{21}\) retains the strict lower bound on the changed corner.
Consequently (5) controls the target minus source there uniformly in the interpolation argument.
The bounded vertex sums introduce no new shifts, so the finite paths of C1905 still suffice for polynomial differentiation.
The trace error for the difference is bounded by the uniform derivative error times \(4N_O\) times twice the common norm bound, independently of the compression.
This justifies integration before the polynomial limit and the subsequent logarithmic limit at the invertible endpoint realizations.

**General laws and optimality.**
The supremum defining \(b_\rho\) is measurable by continuity off the real axis.
For finite mean cost the spectral approximants stay within \(\eta\) in norm and exceed the allowed mean cost by at most \(\eta\) per call.
Faithfulness discards null spectral parts, and infinite cost gives a vacuous bound.
The finite measurable maximizing coefficient at one vertex stays a positive distance from the real axis.
Its limiting logarithmic difference is the mean of the finite maximum, increasing to the full cost after subtraction of a bounded first function.
This proves sharpness for a cost required to hold at every positive regularization, even for infinite optimal cost.
Convexity of distance on the interval and the two scalar endpoint tests give the universal constant.
For the unrestricted coefficient example the fiber determinant is \(t^2\) at the source and \(L/2\) at the target, so the normalized logarithms differ by \(1+\tfrac12\log(L/2)\) in the target minus source order.

**Marker and enlarged matrix.**
The common height and infinite order assumptions supply the potential bound and both endpoint values of C2214.
Its bounds give \(d\ge\log 2\), so the proposed harmonic majorant is nonnegative at infinity.
The boundary estimate follows by bounding the absolute difference of the two nonnegative products by their maximum.
The farther endpoint attains the bound by vertical limits, also for the midpoint and the two extreme choices of \(t\).

The auxiliary diagonal blocks have finite logarithms and inverses in the HS07 ring.
Triangular substitution gives the claimed bounded complement and uses only integral entries in the enlarged equations for integral inputs.
Removing the auxiliary regularization lowers the Gram matrix.
The right shear of the tall matrix acts by a square congruence on that Gram matrix, so multiplicativity applies even for unbounded shear entries and a possibly vanishing determinant.
The first pivot is bounded below by \(sI\), and the residual factor between \(C^*\) and \(C\) is \(s(P(f)P(f)^*+sI)^{-1}\).
The second pivot thus contributes at least the sum of the auxiliary logarithms after the factor of one half.
Subtracting the mean cost in (3) from each such contribution gives (4).
The explicit gain is positive exactly when some used orbit has interior spectral mass, and added rows can only increase the left side.
Division by the negative kernel scale reverses the inequality and gives the stated nullity order, accounting for the extra columns in the rank comparison.
At equal nullities the common kernel terms cancel before monotone passage to the logarithms off zero.

**Source scope.**
The declared project arguments and the HS07 source unit supply the interfaces used above.
I found no missing substantive source input at this scope.
This review accepts those inputs at their indicated uses and does not re-audit their full proofs, the original literature or any Task completion chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2232 initial decision](../../claims/Yin_C_A2232_v1.md#decision-initial) | Fixed proposal and selected inputs of 2026-12-29T03:08 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2232_v1.md#statement) | All hypotheses, costs, optimality and coefficient restrictions, marker realization, regularization and kernel conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2232_v1.md#argument) | Whole proof including (5), joint law, resampling, approximation, sharpness, (3), Gram elimination and limits. |
| [Finding](#finding) | [C2214](../../claims/Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Circuit, determinant factors, cost bounds, endpoint potential identities and triangular pivots. |
| [Finding](#finding) | [C1905](../../claims/Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Stabilizer action, graph decomposition, matrix freeness, finite paths and uniform derivative estimate. |
| [Finding](#finding) | [C1808](../../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) | Interpolation (1) over the matrix base and the real part of the traced logarithm. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Smooth subharmonicity and mass bound with the projection trace growth coefficient. |
| [Finding](#finding) | [C508](../../claims/Yin_C_A0508_v1.md#decision-reviewed-conditional-lamp-rates) | Disk formula for the difference of the two compactly supported means. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion, adjoints and multiplicativity for the summed matrix trace. |
