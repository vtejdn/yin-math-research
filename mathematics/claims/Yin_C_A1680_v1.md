---
author: Yin
---
# Exact critical logarithmic loss for arbitrary positive multipliers on separate intervals

On each free generator take a positive contraction with interval support and arbitrary positive values almost everywhere inside that interval.
At the sum of the lengths, independent compression adds exactly the individual logarithmic losses to the loss for the projections alone.
The latter loss is finite when at least two intervals are present.
The positive spectra also satisfy a comparison with an error bounded by a power at zero.

I obtained the result for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The restrictions are random and the multipliers can have infinite propagation.
The proof separates the contributions of their values from that of the relative positions of their supports.

## Statement

Take \(n\ge2\) finite, interval projections \(P_i\) on the separate generators of the free group, weights \(w_i>0\) with \(\sum_i w_i\le1\) and retention probability \(q=\sum_i p_i\le1\), where \(p_i>0\) is the interval length.
Use \(Y\) and \(A=Y(\sum_i w_iP_i)Y|_Y\) of [C1679](Yin_C_A1679_v1.md#statement).
On each factor take a positive contraction \(B_i\) of support \(P_i\), and set
\[
           V=Y\Big(\sum_i w_i B_i\Big)Y|_Y,\qquad
           B=\bigoplus_i B_i|_{P_i}.
\]
All traces on corners are unnormalized.
Then \(V\) is almost surely injective and
\[
            \boxed{\quad \mathrm t_Y\log V
                         =\mathrm t_Y\log A+\sum_i\tau_{P_i}\log B_i .
                         \quad}                                    \tag{1}
\]
The term \(\mathrm t_Y\log A\) is finite.
For a positive contraction \(W\) in its indicated corner write \(N_W(s)=\mathrm t\mathbf1_{[0,s]}(W)\).
For some \(C,\kappa>0\) depending on the projections and weights, and for all \(0<s,t<1\),
\[
         N_B(s)\le N_V(s),\qquad
         N_V(st)\le N_B(s)+N_A(t)\le N_B(s)+C t^\kappa .            \tag{2}
\]
Thus for each \(\gamma>0\) the trace of \((-\log V)^\gamma\) is finite exactly when the corresponding traces for all \(B_i|_{P_i}\) are finite.
A negative moment of some positive order is finite exactly when this holds for every \(B_i|_{P_i}\).
If for some \(d>0\) and \(0<c<\infty\)
\[
                     \lim_{T\to\infty} T^d N_B(e^{-T})=c,
\]
then the same limit holds with \(V\) in place of \(B\).

## Argument

### Factoring through the range spaces

In the stationary algebra on the free group use the column operator
\[
             F:Y\longrightarrow\bigoplus_i P_i,\qquad
             F z=(\sqrt{w_i}P_i z)_i .
\]
The trace on each output component agrees with the factor trace on the given multiplier, since the cosets give copies of that operator.
We have \(A=F^* F\) and \(V=F^* B F\).
By [C1679](Yin_C_A1679_v1.md#statement), \(F\) is injective, and its range is dense since the two spaces have the same finite trace \(q\).
Thus the polar factor is unitary between the indicated corners.
The operator \(H=FF^*\) on the output space is unitarily equivalent to \(A\).
All three of \(F,B,H\) are contractions and \(B\) has zero kernel there, so \(V\) is injective.

The polar factor of \(B^{1/2}F\) also identifies the entire corners.
It gives \(V\) the same spectral measure as \(B^{1/2}H B^{1/2}\).
Apply [bounded determinant multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on the output corner to obtain (1), multiplying the normalized trace formula by \(q\).
There is no subtraction even if an individual logarithm diverges.
By C1679 the logarithm of \(A\) is integrable since some positive inverse moment is finite.

### Comparing the low spectra

The inequality \(B^{1/2} H B^{1/2}\le B\) and quadratic form comparison give the first bound of (2).
For the second, discard the low space of \(A\) through \(t\), and also impose that \(Fz\) be orthogonal to the low space of \(B\) through \(s\).
The latter linear constraint costs at most \(N_B(s)\) in dimension by polar decomposition of the low projection times \(F\).
On the remaining subspace every nonzero \(z\) satisfies
\[
           \langle V z,z\rangle>s\|Fz\|^2>st\|z\|^2 .
\]
This gives the second bound by intersecting with the low space of \(V\), and C1679 supplies the last inequality.

Take \(s=t=e^{-T/2}\) in the upper bound.
Integration with \(\gamma T^{\gamma-1}\,dT\) and the first bound of (2) give the equivalence for logarithmic moments.
If each individual inverse moment is finite at some positive order, take a common smaller positive order.
Markov's inequality then gives a power upper bound for \(N_B\), hence for \(N_V\) by (2), which implies finiteness of a negative moment of smaller positive order.
The reverse implication follows immediately by spectral comparison.
Finally for fixed \(0<\epsilon<1\) set \(s=e^{-(1-\epsilon)T}\) and \(t=e^{-\epsilon T}\).
The limsup of \(T^d N_V(e^{-T})\) is at most \(c(1-\epsilon)^{-d}\) while its liminf is at least \(c\).
Let \(\epsilon\downarrow0\) to obtain the asserted limit.

## Current assessment

[Selected decision](#decision-reviewed-weighted-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:58 |
| status | open |
| reason | The range factorization, multiplicativity with infinite deficit and the tail consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact critical logarithmic integral for arbitrary positive interval multipliers, two low spectral inequalities, moment equivalences and preservation of the leading constant for a logarithmic power tail. |
| argument | [Argument](#argument) | Identify the input and the sum of the range spaces by polar decomposition, use bounded determinant multiplicativity and compare the dimensions lost by the two low spectral cutoffs. |
| dependency | [C1679](Yin_C_A1679_v1.md#decision-initial) | Critical injectivity and some finite positive inverse moment for the projection sum. |
| dependency | [FK52, U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant product on the finite output corner, including zero determinant. |

### Decision reviewed-weighted-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:01 |
| status | proved |
| reason | I accept the proof after independent inspection of the corner dimensions, the ordinary determinant formula including infinite loss and the two cutoff comparison. C1679 establishes the estimate used conditionally in R1640. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact critical logarithmic integral for arbitrary positive interval multipliers, two low spectral inequalities, moment equivalences and preservation of the leading constant for a logarithmic power tail. |
| argument | [Argument](#argument) | Identify the input and the sum of the range spaces by polar decomposition, use bounded determinant multiplicativity and compare the dimensions lost by the two low spectral cutoffs. |
| dependency | [C1679](Yin_C_A1679_v1.md#decision-reviewed-free-intervals) | Critical injectivity and some finite positive inverse moment for the projection sum. |
| dependency | [FK52, U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant product on the finite output corner, including zero determinant. |
| review | [R1640](../audits/reviews/Yin_R_A1640_v1.md#finding) | Whole proposal, including preservation of the leading constant and the finite tracial adaptation of bounded multiplicativity. |
