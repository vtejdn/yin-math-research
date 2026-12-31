---
author: Yin
---

# Independent review of logarithmic loss on double coset intersections

## Finding

At 2026-12-31T16:34 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2772 v1](../../claims/Yin_C_A2772_v1.md#statement) and found them valid at the stated scope.
The reviewer had no role in developing the proof and received the fixed mathematics, the specified input passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without development discussions, assessments or prior findings.
The review checked the applicability of the cited mathematical inputs below and did not independently audit their external sources or the full dependency chain of the Task.

### The two restrictions

Compression to the subgroup preserves strict positivity of the quadratic form on nonzero vectors, hence injectivity even without a lower spectral bound.
Writing \(D=P^{-1/2}T\) gives \(D^*D=Q\), so \(D\) is bounded and the regularized products are \(D^*P(P+\epsilon I)^{-1}D\uparrow Q\).
Only bounded elements enter the expectation.
For \(S_\epsilon=E_H((P+\epsilon I)^{-1})\), the bounded monotone convergence \(TS_\epsilon T\uparrow N\) gives convergence in measure.
By the [measure calculus in C1926](../../claims/Yin_C_A1926_v1.md#construction-with-no-moment-assumption), \(S_\epsilon\to T^{-1}NT^{-1}\) and \(S_\epsilon^{-1}\to TN^{-1}T\) in measure.
The latter net decreases from a bounded term for \(0<\epsilon\le1\) and stays over \(J\) by Fourier restriction and bounded inversion.
Its strong limit therefore identifies the bounded element claimed in (2).
The argument exchanges \(P,Q\) because all three original matrices are affiliated units.
The positive square root after congruence by \(N^{-1/2}\), as in [C2769 (4)](../../claims/Yin_C_A2769_v1.md#fixed-gram-matrices), recovers \(T\) inside the generated subgroup, proving the support assertion in both directions of the exchange.

The expected Gram block gives \(TN^{-1}T\le M\) by regularization, so \(WW^*\le I\).
The two memberships in (2) give the asserted algebras for the two Grams of \(W\).
Its polar part is unitary by injectivity and finiteness.
Thus \(\mathrm t\log B=2\mathrm t\log |W|\), and [C513 on multiplicativity](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies to the bounded factors of \(T\) even at determinant zero.
This proves (4) without subtracting infinite logarithms.

### The intersection corner

The two clearing multipliers bound both sides of \(P_0T=TQ_0\) before separation by Fourier support, as in [C1973 on one double coset](../../claims/Yin_C_A1973_v1.md#relations-on-one-double-coset).
Equality of two labels \(x_i h y_j g\) forces the two left representatives into the same \(x_i I_g\) and then the right ones into the same \(I_g y_j\).
Hence \(F\) has exactly \(k m_g\) rows and nonzero left support \(f\).
Independence of the left cosets after right clearing gives \(e(xf)=f\), and independence on the right makes fixing \(Fy\) equivalent to fixing \(F\) for projections over the intersection.

For (7), the cleared compression has expectation \(b_0^*E_{I_g}(a_0^*a_0)b_0\) over \(K\).
Its vanishing is equivalent to \(e(a)b_0=0\) by the square root and support of the middle factor.
Faithfulness and cancellation give the test for rectangular affiliated matrices.
Applied to the graph equation it puts the stacked column in the extension of \(h\) to \(K\).
The lower coordinate range projection over the intersection therefore fixes \(D_0\) and equals \(f\).
The lower coordinate map on \(h\) has zero kernel by \(e(A_0)=f\), and the upper coordinate map has zero kernel by the same test and cancellation of \(P_0\).
Both range projections thus have trace \(\mathrm t(h)=\mathrm t(f)\) and equal \(f\).
Composing the upper map with the affiliated inverse of the lower one gives precisely a corner unit satisfying (8).

### Logarithms and the application

The relative inverse gives \(C_g C_g^\dagger=p_g\), so (8) yields reduction by \(p_g\) and the displayed identity for negative powers using \(C_g f=C_g\).
The join is full by the unit \(M^{-1/2}T\).
For fixed \(\epsilon,R\) the two errors from the [C1311 product bound](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) vanish after integration since each is bounded by its tail at \(e^{n\epsilon}\) times \(R\).
The substitution \(s=n(t-2\epsilon)\) costs exactly \(1/n\), cancelling the factor \(n\) in \(J_+(B_g^{-n})\le nJ_+(B_g^{-1})\) from [C1312 (4)](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale).
Zero extension preserves positive logarithms with the summed trace.
Taking these limits before exhausting the logarithmic axis needs no moment of either change of coordinates.
Each spectral projection commutes with every \(p_g\), so its range is the closed span of its intersections with their ranges even if the \(p_g\) do not commute with one another.
Trace subadditivity gives (3) with coefficient one.
For finite \(I_g\) the characteristic polynomial on the regular range of \(f\) has nonzero constant term and degree at most \(k m_g|I_g|\).
Its value at \(B\) annihilates \(C_g\), hence \(p_g\), giving the stated spectral bound by the product polynomial.

In (5) the phase cancels in \(TP^{-1}T\).
For \(c\ge\max(1,\|X\|)\) the pairs in [C2771](../../claims/Yin_C_A2771_v1.md#the-gram-equation) have products \(X/(cq)\) and \(X/c\), with all four singular laws equal to that of \((X/c)^{1/2}\).
[C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) gives divergence for this law with \(d=\log q\) and normalized trace, hence for \(T\) after squaring, scaling and multiplying the trace by \(k\).
Replacing \(g\) by \(xg\ell\) for \(x\in J,\ell\in L\) conjugates the intersection by \(x\), so testing the support suffices.
Finite intersections make the loss of \(B\) finite, forcing divergence of at least one integral restriction by (4).
Restriction only deletes coefficients after an automorphism and preserves matrix size.
This conditional implication supplies neither an instance of (5) nor an integral realization of the general corner units.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2772_v1.md#statement) | All hypotheses and conclusions, including the finite spectrum bound and scaled Gram application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2772_v1.md#argument) | Whole argument, including the expectation limits, double coset graph, integrated power estimates and cited input interfaces. |
