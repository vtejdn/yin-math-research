---
author: Yin
---

# Independent review of the analytic divergence curve in C2297

## Finding

At 2026-12-29T09:32 UTC I independently reviewed for Yin the whole [initial proposal of C2297 v1](../../claims/Yin_C_A2297_v1.md#decision-initial).
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed proposal and inspected the six cited inputs at their uses, without development discussion, author defenses or prior findings on the proposal.
I find the argument sufficient for all the stated conclusions.

The two marker systems use disjoint lamp sites, each with a corner of trace \(1/4\).
Consequently \(\tau(F_n E_{K_n})=2^{-8-n-K_n}=2^{-8-N_n}\).
Although \(K_0=K_1=0\), the cylinders \(F_0\) and \(F_1\) are disjoint.
The extra permutations preserve the prescribed actions of the old labels.
The two locally finite extensions, the edge count lift and the finite number of site orbits give the asserted group properties with the respective lamp hypotheses.
The argument only uses commutation of the resulting events and the indicated actions on them.
In particular it needs no commutation relation between lifts of disjoint permutations.
The weighted marker returns read powers \(n+1,j+1\) before removal of one letter each.
The array commutator then tests precisely \((n,j)\), since the difference between an infinite cyclic shift and the identity has full support.
This works for the threshold predicate as well as equality.

For \(0<l<2^m\) the exponent of two in \(2l\) lies between \(1\) and \(m\), so the corresponding translate of \(D_m\) misses \(D_m\).
At \(l=2^m\) every prescribed bit returns, also for \(m=0\).
Since \(t\) fixes each \(F_i\), the return on \(Q\) cannot stop early in another piece.
The projected solution in (5) at weight one is unique because \(V(1-q)x=x\) forces \(qx=0\).
Thus comparison with weight \(1/2\) gives exactly \(2^{-2^{N_i}}\) on the \(i\)-th piece.

On \(A^rF_nA^{-r}\) the markers bracketing the position are at \(-r\) and \(n+1-r\), with the latter allowed to be zero.
This determines both indices, justifying the single contribution of \(R^*\) even though \(R\) is affiliated.
The backward visit at \(1\le r\le n\) has weight \(h^{n-r}\) and passes the test because \(N_{n-r}\le N_{n-1}=K_n\).
The initial marker contributes nothing, including when \(n=0\).
This verifies (6) with only the inverse of \(1-hL\) varying, and \(\|L\|\le1\).

On the curve the weighted negative logarithm of the \(n\)-th difference tends to \(2^{-8}\log 2\) by the two tail bounds.
Every difference is positive there.
Off the curve the tail stays away from zero and only exact zeros among finitely many early terms affect rank.
This proves the two assertions for \(M\) with the stated kernel convention.

For the passage to an integral affine system, the spectral cuts for a product discard at most the sum of the two tail dimensions because the extra excluded dimension is bounded by the rank of the projection onto the left factor's discarded space.
Together with the sum estimate this gives the required closure under block operations.
The graph equations of C837 preserve rational coefficients and give both \(L_0L_0^\dagger C_0=C_0\) and \(D_0L_0^\dagger L_0=D_0\) after padding.
These identities remove the two couplings with each fixed block even when it has a kernel.
The amenable determinant bound makes the positive logarithm of \(L_0^\dagger\) integrable.
Hence the eliminations and their inverses satisfy C1192 (3), which allows a divergent logarithm of the matrix being transformed.
Separate scalar equations preserve affinity.
The remaining triangular block is invertible throughout the strip, and its size plus one still bounds the remaining rank outside the strip.
Thus the fixed auxiliary ranks give the same global upper bound attained along the curve.

The coefficients give infinite radius and growth faster than any polynomial on the positive ray, contradicting the root bound for an algebraic function.
At algebraic \(h,v\), restriction of scalars includes the original matrix as a summand up to constant invertible changes.
The other bounded summands cannot offset negative divergence, so the integral determinant bound rules it out.
This proves the separate value assertion.

The torsion-free construction uses the conditional half projection from C2202.
This review covers neither a resolution of the integral questions nor a Task completion, and does not re-audit the dependency proofs or external sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2297_v1.md#statement) | All quantifiers, group choices, divergence, rank, transcendence and the regular expression. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2297_v1.md#argument) | Whole proof from the marker systems through the algebraic parameter exclusion. |
| [Finding](#finding) | [C2202](../../claims/Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Conditional lamp, shift lift, bit comparison, periods and variable powers. |
| [Finding](#finding) | [C2296](../../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) | Additional stream and site permutations and their action on the bits. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Independent array law and support test for each predicate. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graph construction on affiliated columns with rational group-ring data. |
| [Finding](#finding) | [C2294](../../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Amenable determinant sign and number field multiplication matrices. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Logarithmic quantile estimate for elimination and restriction of scalars. |
