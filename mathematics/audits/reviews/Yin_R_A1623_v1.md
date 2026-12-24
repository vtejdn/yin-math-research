---
author: Yin
---
# Inverse moments under further independent erasure

## Finding

At 2026-12-24T13:03 UTC I independently checked the full statement and argument of [C1663 v1 through its initial decision](../../claims/Yin_C_A1663_v1.md#decision-initial).
I found the comparison, both constants and the equality of suprema proved under the stated stationarity and independence assumptions.
I worked in a separate agent context with no role in developing the proof.
I read the submission and its cited inputs at the scopes below, without proposer discussions, defenses, other versions or previous findings on the submission.
This review covers the comparison alone.

### Thinning and regularity

The joint law of the operator and the two independent masks realizes the fields of C1414 by translating the data themselves.
This includes deterministic invariant operators.
Its trace has mass \(n\), and the \(Y_t\) corner has mass \(nt\).
At fixed \(s>0\) the inverse bounds can be taken as \(c=(\|K\|_\infty+s)^{-1}\) and \(C=s^{-1}\).
The right side of (2) annihilates \(E\) on both sides, and left multiplication by the compressed shifted operator gives the identity on \(J\).
The subtracted term is positive and factors through \(E\).
This gives the diagonal bound after conditioning on survival, and hence monotonicity of \(M_p(t)/t\).

For each threshold \(b>0\), intersect the spectral space \(H>b\) with the kernel of the subtracted term.
The intersection loses at most \(ntz\) in trace dimension and meets the spectral space \(H'\le b\) trivially by the strict quadratic form bound.
Together with \(H'\le H\), this places the difference of the upper counts in \([0,ntz]\).
Integrating against \(p b^{p-1}\,db\) up to \(C\) verifies the Lipschitz bound even below order one.

Distinct selected indices are jointly deleted with conditional probability \(z^2\), so (3) bounds the trace norm of \(E(H-D)E\) by \(\sqrt{ntz}\,z\|H-D\|_2\).
Taking inverses costs at most a factor \(c^{-2}\).
For the trace of the power the cost is at most \(\sup_{[c,C]}p u^{p-1}\), by the stated polynomial approximation along the segment in the corner.
Thus each error divided by \(z\) vanishes at fixed shift.

### The two differential inequalities

For \(1<p<2\) the resolvent integral converges at both ends and preserves the order of \(H'\) and \(H\).
For \(p\ge2\) the functional on a slice is the normalized corner trace applied to \(BXB\).
It is a state on the full algebra, which suffices for scalar Jensen even though it need not be tracial there.
Positivity of the trace of a product of two positive operators gives the lower sum with terms \(l^p\mathrm t(B)\).
The mesh limit and cyclicity in (2) therefore give the stated \(H^{p+1}\) term for all \(p>1\).
After the inverse replacement, averaging the deletion indicator leaves the coefficient \(Q=\mathrm t((\operatorname{diag}H^{p+1})D^{-1})\).
The two applications of Hölder give \(F_p\le M_p^{1/p} Q^{(p-1)/p}\) with the same unnormalized trace throughout.

The quotient \((F_p(t)-F_p((1-z)t))/z\) tends to \(tF_p'(t)\) almost everywhere.
Both shifted moments are at least \(ntc^p\), so on \([x,y]\) the absolutely continuous function \(-F_p^{-a}\), \(a=1/(p-1)\), has derivative at least \(a(y/M_p(y))^a t^{-1-a}\).
Integration and inversion give the factor \((x/y)(1-(x/y)^a)^{-1/a}\) in (1).

For \(0<p<1\) and integration variable \(a>0\), the Schur complement of the first block of \(I+H/a\) on \(Y_t\) is
\[
 I_J+a^{-1}\bigl(JHJ-JHE(EHE|_E+aI_E)^{-1}EHJ\bigr)
 \ \ge\ I_J+a^{-1}H'|_J .
\]
With trace normalized by \(nt\), the two triangular shears have determinant one and all factors are bounded invertible.
Restoring the trace multiplies the logarithms by \(nt\), leaving the sum of the two unnormalized corner traces.
The positive log integral is finite by logarithmic growth at zero and the \(O(a^{-1})\) bound at infinity before weighting.
Integration gives the power comparison, and the corner error estimate gives \(tF_p'(t)\ge M_p(t)\).
The lower bound \(M_p(t)/t\ge M_p(x)/x\) on the integration interval yields exactly \(x/(y-x)\).

### Endpoints and sources

Scalar Jensen gives the same-probability inequalities, including \(x=1\), and equality at \(p=1\).
Monotone convergence on each selected domain includes any kernel contribution.
The subtracted limit below order one is used only when \(F_p(y)<\infty\), which also bounds \(F_p(x)\).
Finiteness at \(y\) transfers to every smaller positive probability in the needed direction, so the two suprema agree even for empty finiteness sets.
For example, \(K=0\) gives two empty sets, while a positive scalar multiple of the identity gives equality in the difference bound below order one.
The submission has no separate worked examples.

I checked the trace and intersection argument in C1414 and the recorded bounded specializations of HS07, Proposition 2.24, equation (2.60), and FK52, Theorem 1, including its finite tracial adaptation.
These suffice for the cited steps without a fresh inspection of the original proofs.
For attribution, the locally proved order comparison with exponent \(p-1\in(0,1)\) is the Löwner–Heinz inequality.
I checked the bounded positive operator statement in [Fur10, p. 49, Theorem LH](https://files.ele-math.com/articles/mia-13-04.pdf#page=1) as a secondary reference after checking the local argument.
The proof uses no further premise from that paper.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1663_v1.md#statement) | All orders, constants, probabilities, common shifts, increasing limits and finiteness thresholds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1663_v1.md#argument) | Whole proof from the coupled compression through the rank and corner estimates, differential inequalities and endpoint arguments. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Stationary field and trace conventions used in C1663. |
| [Finding](#finding) | [C1414 trace argument](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Covariance, traciality, spectral projections and intersection dimensions in the opening paragraph. |
| [Finding](#finding) | [HS07 U1](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant one for bounded triangular shears with identity diagonal blocks in the normalized corner. |
| [Finding](#finding) | [FK52 U1](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity of the determinant for bounded invertible factors in a finite tracial algebra. |
