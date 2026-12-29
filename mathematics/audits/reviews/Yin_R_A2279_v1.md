---
author: Yin
---

# Independent review of compression along a one-sided chain

## Finding

At 2026-12-29T11:04 UTC I checked the full statement and argument of [C2311 through its initial decision](../../claims/Yin_C_A2311_v1.md#decision-initial), Git blob 0302c4bf4758dfb790932203137539e564de6045.
I was an isolated reviewing agent for Yin with no role in developing the proof.
I read the proposal and its indicated mathematical inputs without proposer discussion, defenses or prior reviews.
The argument establishes both conclusions for each fixed finite chain.

The compression to the disjoint sets \(fL\) preserves strict positivity of the quadratic form on every nonzero vector, even in the absence of a spectral gap.
For (8), the projection onto \(\ell^2(LM)\) commutes with each entry over \(L\) because \(LM\) is invariant under left translation by \(L\).
Among the finitely many left \(M\)-cosets meeting any block support, each one meeting \(LM\) has a representative in \(L\).
One choice per such coset works throughout this restriction, with \(e\) for \(M\), since multiplying on the right by a projection over \(M\) cannot move labels between cosets.
The new index \(fz\) determines the old \(fL\) and then \(zM\) even modulo \(L\cap M\).
Translating the pieces back to \(M\) compresses each cross term to \(E_M(z^{-1}B_{f,f'}z')\).
The \(L\)-bimodule property of \(E_L\) gives precisely the block in (8), including when \(LM\) is not a subgroup.
Each retained block uses a disjoint nonempty part of its original support, and (7) gives the entire identity as the block at \(e\).

The start of (9) costs only the fixed trace factor \(k\) in (1).
Multiplication by \(1+U_i\) restores (7) by (2) and costs at most \(1+s_i\) in length.
On the upper cut the squared norm grows by at most four, while the disjoint lower cut contributes \(O(e^{-2t})\).
The cross term vanishes under the trace, and \(q_i(t)\) belongs to the subgroup algebra by functional calculus of \(U_i^2\).
To pass from (10) to the preceding upper cut, right multiplication by \(p_{i-1}(t)\) contracts the \(L^2\)-norm of the first piece.
The second piece uses \(1-U_i^2\ge e^{-t}(1-q_i(t))\) and the fixed operator norm of the new column.
The triangle inequality thus preserves the squared error order without commutation between levels.
At zero, direct restriction to \(H_0\) costs no length, whereas the two-cut argument uses the factor \(1+s_0\).
This yields (3) also for \(m=1\), when the first product is empty.

For \(X=V_*P(t)\) the identity block gives \(X^*X\ge P(t)\) with support exactly \(P(t)\).
Polar decomposition gives \(XX^*\ge Q\) and equality of the summed traces of \(Q\) and \(P(t)\) across the two matrix sizes.
Pairing \(B\ge e^{-\lambda t}\mathbf1_{(e^{-\lambda t},\infty)}(B)\) with \(Q\) proves (4) with the stated error.
Right coset decomposition preserves the spectral trace over \(J\).
The lower bound \(kc/t\) has divergent integral and the error is integrable for each fixed \(0<\lambda<1\).
Injectivity excludes an atom at zero, so the omitted-zero logarithmic integral diverges to \(-\infty\).
For finite \(J\) this would contradict the positive minimum eigenvalue on the finite regular space.
Each label of \(aA_m\) contributes its coefficient block at most once per input coset, proving (5) with integral entries.
Scaling adds \(k|\mathcal F|\log a\) to the logarithmic integral.
Passing to the finitely generated support subgroup preserves that integral and supplies a marked realization for the template bound in the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).

For source coverage I checked the use of [C2173 (3)](../../claims/Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) in C2215 (1).
At \(x=e^{-t}\) the weighted test gives \(\tau(Ap_x)\le x^2 R\), and the interval test uses \(F(x)\le1\).
One can take common large-scale constants over finitely many pairs.
Symmetry and injectivity at the positive endpoint exclude both endpoint atoms for the last operator.
The automorphism in (6) preserves the trace and transports supports, signs and rationality, so its iterates meet the second choice of subgroup at every level.
The [earlier Gram argument](../../claims/Yin_C_A2113_v1.md#lifting-small-vectors) serves only as a comparison.
I found no missing substantive source input.
This review establishes a conditional implication and leaves existence of a qualifying group-ring pair and completion of A0006 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2311_v1.md#statement) | Both intersections, spectral and size estimates, integrality, finite-group exclusion and the automorphism example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2311_v1.md#argument) | Full compression, simultaneous choices, identity block, endpoint induction, range dimension and logarithmic and coefficient conclusions. |
| [Finding](#finding) | [C2215](../../claims/Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Estimates (1) from either one-sided test of C2173 at each consecutive pair. |
