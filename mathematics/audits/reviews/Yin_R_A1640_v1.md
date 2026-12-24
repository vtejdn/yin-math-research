---
author: Yin
---
# Critical logarithmic loss and low spectra for interval multipliers

## Finding

On 2026-12-24T14:00 UTC an isolated agent independent of proof development checked the whole [C1680 proposal](../../claims/Yin_C_A1680_v1.md#decision-initial) dated 2026-12-24T13:58 UTC for Yin.
The reviewer received the fixed proposal and access to its mathematical inputs, without proposer discussions, defenses or prior findings on the submission.
The argument passes conditional on the critical inverse moment bound in [C1679](../../claims/Yin_C_A1679_v1.md#decision-initial), taken at its initial decision of 2026-12-24T13:57 UTC.
This review checks the use of that bound and leaves its proof to separate inspection.

The number of factors, interval supports, weights and independent retention agree with C1679, including full retention at \(q=1\).
Under the [inverse moment convention](../../claims/Yin_C_A1678_v1.md#statement), a finite inverse moment of order \(r>0\) excludes a kernel, bounds \(N_A(t)\) by \(t^r\mathrm t_Y(A^{-r})\) and gives an integrable logarithm.
Faithfulness of the expected trace makes the zero kernel projection an almost sure assertion.
In the matrix algebra with the unnormalized matrix trace, \(Y\) and \(P=\bigoplus_i P_i\) each have trace \(q\).
The column \(F\) has \(F^*F=A\) and \(F^*BF=V\) because \(P_i B_i P_i=B_i\).
Both \(F\) and \(B^{1/2}F\) have zero kernel on \(Y\), since \(B\) has support \(P\).
Each polar isometry therefore has a final projection of trace \(q\) dominated by \(P\), forcing equality by faithfulness.
This proves injectivity of \(V\) and identifies both pairs of Gram operators with their full spectral measures.

The output trace divided by \(q\) is a faithful normal tracial state.
The positive sandwich formula in [FK52, U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies to \(B^{1/2}\) and \(FF^*\) there.
It gives \(\Delta(B^{1/2}FF^*B^{1/2})=\Delta(B)\Delta(FF^*)\), also when \(\Delta(B)=0\).
Taking extended logarithms and multiplying by \(q\) gives (1), since the trace on each diagonal block is the factor trace by the coset representation.
Every term is nonpositive, so the sum remains defined even if several terms are \(-\infty\).

The weight bound gives \(FF^*\le P\), hence \(B^{1/2}FF^*B^{1/2}\le B\).
The low space of \(B\) through \(s\) has zero intersection with the spectral space of this sandwich above \(s\), proving the lower bound in (2) by dimension comparison.
For the upper bound put \(E=\mathbf1_{[0,s]}(B)\).
The orthogonal complement of \(\ker(EF)\) has trace at most \(\mathrm t(E)\) by the polar isometry of \(EF\).
Intersecting the kernel with the space of \(A\) above \(t\) thus costs at most \(N_B(s)+N_A(t)\) in codimension.
On this intersection the two strict form inequalities in the proposal exclude every nonzero vector in the low space of \(V\) through \(st\).
These comparisons allow atoms at either cutoff and require no commutation of the projections.

With \(s=t=e^{-T/2}\) the error is \(O(e^{-rT/2})\), integrable against \(\gamma T^{\gamma-1}\,dT\) for every \(\gamma>0\).
The layer integral of \(N_B(e^{-T/2})\) against this weight is \(2^\gamma\) times the logarithmic moment of \(B\), and the reverse bound uses \(N_B\le N_V\).
For a common finite inverse moment of order \(b>0\) on the finitely many blocks, \(N_B(u)\le u^b\mathrm t(B^{-b})\) gives \(N_V(u)=O(u^{\min(b,r)/2})\).
Integration gives finite inverse moments of all positive orders below \(\min(b,r)/2\), with the converse again by the lower bound.
For fixed \(0<\epsilon<1\), the asymmetric split leaves \(T^d e^{-r\epsilon T}\to0\), so the scaled lower and upper limits lie between \(c\) and \(c(1-\epsilon)^{-d}\).
Sending \(\epsilon\) to zero proves preservation of the constant.

The recorded FK52 source inspection, including the finite tracial adaptation and the [ordinary determinant convention](../literature/MS24/Yin_U001.md#determinant-convention), covers the external input used here.
The reviewer checked the retained source argument at that scope without reopening the original article.
No substantive source gap was found.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1680 statement](../../claims/Yin_C_A1680_v1.md#statement) | All hypotheses, injectivity, extended logarithms, both spectral comparisons, moment equivalences and the limiting constant. |
| [Finding](#finding) | [C1680 argument](../../claims/Yin_C_A1680_v1.md#argument) | Whole argument including trace normalization, polar identifications, zero determinants, cutoff atoms and integrations. |
| [Finding](#finding) | [C1679 initial decision](../../claims/Yin_C_A1679_v1.md#decision-initial) | Conditional use of the positive inverse moment for the same critical sum, including full retention. |
| [Finding](#finding) | [FK52, U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Applicability of the bounded positive sandwich identity on the normalized finite output corner. |
