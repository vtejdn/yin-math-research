---
author: Yin
---

# Independent review of mixed rank limits and the integral approximation criterion

## Finding

At 2026-12-30T01:03 UTC I found the full statement of [C2499](../../claims/Yin_C_A2499_v1.md#statement) proved by its argument through the [initial decision](../../claims/Yin_C_A2499_v1.md#decision-initial), Git blob `5a0a6b37f353950e632edf35d61f332e6ca38f03`.
I reviewed it as a separate agent uninvolved in developing the proof.
I read the fixed proposal, the relevant mathematical inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) without proposer discussions, defenses or prior findings on the proposal.
I checked the cited results at the uses below, taking their established inputs at their stated scopes.
This review covers neither a fresh audit of the full dependency chain nor completion of A0006.

The logarithmic bound controls each singular tail separately, so the finite list has relatively compact laws by C1077.
On any convergent subsequence, polynomial approximation of the square root gives joint moments of \(U_i,V_i\), and the absence of an atom at \(1\) for \(|b_i|\) makes \(U_i\) injective at the limit.
Combining the two coefficients of \(U_i=U_i^*\) leaves three pivots \(I_k\otimes D_i\) per letter, including the pivot for \(V_i^*=D_i^{-1}X_i^*\).
Selecting any minor changes only the outer rows and columns in the Schur complement.
The determinant of the integral enlargement therefore clears that minor with the same denominator (3), independently of its order and of the pencil coefficients.
The exterior power at the ordinary rank bounds a nonzero minor by the product of positive singular values, with empty product one at rank zero.
Division of the logarithm by \(N\) gives the bound \(-3Ck\) required by C726 with summed outer trace.
The graph calculation applies to \(V_iU_i^\dagger\) and to every further fixed regular expression.

For \(b=Z^\dagger a\) the first graph equation confines \(b\) to the initial support and the second fixes \(Zb\) as the final projection of \(a\).
The stated witness depends linearly on \(a\), including for singular rectangular \(Z\).
Consequently each separate graph stage with input block \(F\) and remaining block \(G\) has a solution matrix \(K\) with \(F+GK=0\).
Eliminating in reverse order leaves a direct sum of the \(G\)'s and unused columns, even with shared inputs.
Separate rank convergence thus controls the subtracted term in (4), while product moments of the bounded transforms and C1074 give the required lower bound for the stacked rank.
This avoids subtracting two lower semicontinuity inequalities.

Separate graph ranks also show that equivalent expressions differ by sequences of vanishing rank.
The entrywise rank bound makes the quotient rank well defined, and tensoring supports gives the rectangular product formula.
For finite presentations the cost of changing either tensor component is bounded by the product in (2) applied to its difference and the unchanged component.
Common bases of both finite spans allow simultaneous approximations respecting every linear relation in the presentations.
These estimates pass the Sylvester axioms and both comparisons to the limit and force uniqueness for the chosen ultrafilter.
The three terms of [C417 (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) use only the relative inverse equations and the rank bounds, so they apply beyond group algebras.
The measure limit of a rank Cauchy sequence lies in each eventual closed rank ball as in C977, with no factor hypothesis needed.

For an arbitrary rank the same eliminated blocks have inner inverses in their separate factors.
Hence \(S\) has an inner inverse \(H\) in the algebraic product.
The complementary idempotents \(HS,\pi\) split the row-reduced stack into blocks \(S,T\pi\) by mutual factorization.
The identities \(T\pi=PV\pi\) and \(T\pi J=P\) then give (4) for this rank.
The separate left multipliers are affiliated units sending the finite component lists to bounded operators.
Tensoring the injective maps from these bounded spans to their trace Hilbert spaces proves faithfulness of the spatial verification.
Both polynomial systems in (4) lie over the starting subalgebras, so agreement passes first to regular expressions and then by the product estimate to both rank closures.

The commuting bounded pairs recover the affiliated entries, so joint spectral calculus applies in each commutative family.
For central \(z\) the two vanishing off-diagonal blocks make its support central, and inversion on that support commutes with the whole ring.
Thus finite linear equations give the required subspace projections even in the center.
At each dimension the subspaces of positive residual mass are pairwise disjoint modulo null sets for the residual measure, so there are at most countably many.
On each piece in \(W\) any nonzero linear functional on \(W\) has null kernel for that piece.
Independence and integration over the second variable therefore cover the zero event up to null sets by the specified rectangles, including the zero subspace.
Finite Boolean refinements and additivity on orthogonal idempotents give their finite union projections the spatial mass under \(\rho\).
Only the product probability needs continuity from below in the bound \(\rho(a)\le 1-\rho(p)\).
Equality on all central elements follows from (2) and includes their squares, so normality supplies both square identities for C1139 over \(\mathbb C\).
The resulting equality applies with either factor commutative.
When one limit generates an abelian algebra its rank closure remains commutative, and equality of every nonprincipal ultralimit forces ordinary convergence.
The proof leaves equality for general mixed matrices open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2499_v1.md#statement) | Both approximation assertions, uniqueness, both comparison principles, exchange of factors and the abelian limit case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2499_v1.md#argument) | Whole proof, including (1)–(4), singular graphs, tensor embedding, rank limits and central projections. |
| [Finding](#finding) | [C1077](../../claims/Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Tightness, subsequences, transformed coordinates and recovery of the affiliated tuple. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Uniform integral affine bound and joint moments imply complex rectangular polynomial rank convergence. |
| [Finding](#finding) | [C1128](../../claims/Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Finite graph equations on affiliated columns, unique outputs and the rank difference. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Lower semicontinuity for the stacked polynomial system under convergence of joint laws. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Factor three for rank distance under rectangular relative inversion. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Rank completeness by convergence in measure and closed rank balls. |
| [Finding](#finding) | [C1139](../../claims/Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Central scalar agreement and square identities determine all matrix ranks over a commutative extension of the rank-closed regular ring. |
