---
author: Yin
---

# Independent review of the correction of a whole group list over its base

## Finding

At 2026-12-31T18:34 UTC an isolated agent who took no part in developing the proof checked the entire statement and argument of C2791 v1.
The initial inputs were the fixed mathematics, the dependency passages cited below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior findings or development discussion.
I find the claim proved at the stated scope.
I checked the cited results at their interfaces and did not re-audit their full proofs.

The free product normal form separates the conjugates of \(x\) by the distinct \(f_v\), so projection to \(F\) certifies freeness even with repeated \(g_v\).
The domain of the HNN conjugation meets \(\mathbb F(a_0,a_1)\) trivially, which separates the cosets indexed by the reduced differences \(f_u f_v^{-1}\).
Removing the maximal common suffix therefore gives exactly the rows of \(D\) by [C2787 (4) and (5)](../../claims/Yin_C_A2787_v1.md#common-suffixes-give-the-separate-errors) with one label coset and inputs \(Q_v Z\).
The common right cuts increase to the identity since the sum of the finitely many omitted traces tends to zero.
Normality applied to \(W p W^*\) for each row and for the total residual \(W\) gives the extended norm identity.

The wrong-bit sums give \(E_v\), and each contributing row is a forward prefix product applied to \(E_v\).
Subtracting \(T_{i,b}(U_{w0}+U_{w1})\) from \(U_{wb}\) gives \(E_{wb}-E_{w(1-b)}\), verifying (4) in the indicated order.
The downward recursion gives (5) from zero residual.
Conversely the wrong-bit equations make each \(R_{wb}X\) fixed by its matching gate, so the two child values sum to both \(U_w\) and \(R_wX\) in the upward induction.
This proves equality of the affiliated kernels without assuming idempotence of the gates.

The left Gram matrices of the normalized coefficients sum to \(C_A-C_A^2\), and \(C_A\) has an affiliated inverse.
The free subgroup commutes with \(H\) and intersects it trivially, so [C883](../../claims/Yin_C_A0883_v1.md#statement) applies with free Haar generators and the stipulated complex regular closure.
Each strict kernel decrease costs at least \(1/j\) in trace, giving at most \(j(k+n)\) selected rows and the asserted subgroup for the kernel projection by functional calculus.
For the full pencil, the least coefficient projection \(E\) carries \(p_0\) and belongs to that closure.
The disjoint terminal output blocks give
\[
   \sum_v r(B_v E)\le r([B_0 E,(B_v E)_v])=\mathrm t E-\mathrm t p_0\le k+n .
\]
The same rank grid bounds the number of nonzero terminal terms by \(j(k+n)\).
Off the union of the two address sets, cancellation of the normalization on \(p_0\) gives \(Q_vZ=0\), hence \(R_vX=0\).
All old solutions survive simultaneous changes there, and every new solution satisfies the unchanged selected rows.
This proves both inclusions in the base for replacements and deletions.

Along a path the summation maps act on disjoint residual blocks and have operator norm at most \(2^{-i}\sqrt{2^{i-1}}\) at each depth \(i>0\).
Substituting (4) into the scaled difference gives (7), with the final wrong-bit output requiring the retained \(e_{v_i}\).
Only fixed dimensions incur positive logarithmic cost per update by [C1312 (4) and its product bound](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale).
The unused coordinates carry identities, the initial copying is isometric, and the final rescalings act on boundedly many rows.
This yields (6) uniformly under the changes above.
Equality of initial supports gives \(S^\dagger V D D^\dagger=(I-p_0)D^\dagger=D^\dagger\), as required for the loss estimate.

In [C1577 (3)](../../claims/Yin_C_A1577_v1.md#statement) the action on the bounded coefficient entries is trivial, reduced words have zero conditional expectation and the grid gives the required rank increments.
The selected formats are bounded in number, and a purely constant stack can be tested over \(H\) directly.
The two tails of [C516 (1)](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) use the output selector for the coefficient tests and the input selector for each gate.
In the [graph equations (3)](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails), \(y=A^*w\) imposes initial support and \(A^*(Ay-v)=0\) prescribes the range component of \(v\).
The [chain construction of C2786](../../claims/Yin_C_A2786_v1.md#selecting-coefficients-before-returning-to-the-group) thus needs only bounded duplication outside the products.
Clearing denominators locally and padding gives bounded entry sums and total size and coefficient sum \(O(d+l)\), including the \(2d\) fixed-size gate tests.
The linear loss consequence uses the logarithmic sign \(\mathcal P_H(M)\ge0\), since then \(L_-(M)\le J(M)\le\mathrm t(M^*M)\).

Finally put \(W=\binom X Z\).
The right kernel cut in (3) loses at most \(b_D(t)\) by polar decomposition and leaves
\[
  (I-p_0)Wq=\mathbf1_{(t,\infty)}(|D|)D^\dagger DWq .
\]
The multiplier on \(DWq\) has norm at most \(1/t\), so the single corrected pair \(p_0W\) works at every accuracy.
The conclusion concerns only columns over the base and does not resolve the general determinant questions of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2791_v1.md#statement) | Entire statement, including simultaneous changes, uniform test bounds and the single correction for every accuracy. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2791_v1.md#argument) | Entire proof and the cited interfaces for affiliated kernels, free ranks, logarithmic costs and graph size. |
