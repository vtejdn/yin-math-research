---
author: Yin
---

# Sharp spectral tails and the two angle estimates for scaled products

## Finding

At 2026-12-29T13:43 UTC an isolated agent outside proof development independently checked the full statement and argument of [C2339 v1 through its initial decision](../../claims/Yin_C_A2339_v1.md#decision-initial), Git blob `8470ddffb63052dfee5df2af1182c7cb08e49456`.
The reviewer received the fixed proposal first, then inspected its declared inputs and the scope of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without proposer discussion, defenses or prior findings on the proposal.
The proof establishes (1) and (6), the conclusions (2)–(5) under equality in the limsup bound, and sharpness in the stated abelian class.
I found no substantive gap.

Finiteness and faithfulness make the polar parts of the injective factors unitary, so adjoints have the required singular laws and the products have no kernel.
With \(r=e^d\) in C2324, the depth in layer one has the law of the depth in layer zero plus \(d\).
The difference of the truncated depths in this coupling lies in \([0,d]\) and tends to \(d\), giving the sign in (7).
C1327 applies to \(A_i,B_i^*\) at total cutoffs \(T,2T\), splitting the latter equally.
At equality both nonnegative losses tend to zero since \(\int_T^{2T}c\,dt/t=d\).
Any fixed deficit of \(TF(T)\) persists at half size on an interval of fixed positive logarithmic length by monotonicity, contradicting (7).

On \(I-R_{2T}\), C2337 bounds the sum of the traces of the two untruncated logarithmic depths by a finite trace.
Subtracting their truncations there and using the constant \(2T\) on \(R_{2T}\) gives (8) without subtracting infinite integrals.
The two displaced cutoffs bound the cross traces outside the intervening spectral band.
Its trace times \(T\) tends to \(c\epsilon/(1-\epsilon^2)\), which vanishes as \(\epsilon\downarrow0\).
This proves (3) and fixes the layer zero factor constants via the trace differences.
The two interval averages for layer one bound the lower and upper limits of \(TF_{X_1}(T)\) by \((c/2)\log(a)/(a-1)\) from below and \(a\) times that quantity from above.
Thus the matching of truncated integrals suffices.

The smoothing error is bounded pointwise by \((\log 2)/2\) and tends to zero.
The invertible product rule of FK52 passes to the summed block trace by scaling.
The two shear eliminations give simultaneous invertibility and equal logarithmic determinants, since each shear is similar to shears tending to the identity.
I checked both expansions in the order \(DE\).
The first adds \(s(1-s)(I-D)(I-E)\) to \(D_sE_s\), and the second subtracts \(s(1-s)(D+E-2DE)\) from it.
The positive sandwich in the first identity is invertible, and the contraction product in the second gives \(sI\le |W_s|\le I\) with an inverse by the geometric series.
This verifies both signs and the factors of two in (6).

The discarded trace bounds follow by intersecting the low spaces and using the initial support of the discarded component for right multiplication.
In layer one the product of the norms of the restricted inverses is at most \(3\), giving the divisor \(9\) after squaring.
The logarithmic weight is \(2(1-\theta)T+O(1)\) for each fixed \(0<\theta<1\).
In layer zero the two errors on \(R\) give
\(\|W_{s'}R\|\le s'+2e^{-\epsilon T}+e^{-\theta T}\).
The low singular space at this bound has trace at least \(\tau R\), even if \(R\) does not reduce \(W_{s'}\).
The resulting logarithmic loss forces \(T\tau R\to0\).
Compression and then \(\epsilon\downarrow0\) give the lower limit in (4), with the upper limit from \(\tau p_0\).
For (5), transport preserves counts and any fixed smaller positive exponent absorbs the doubled threshold.

The harmonic sum gives \(2\log 2\) before reflection and the shift \(d\) after reflection and scaling.
Each endpoint contributes \(d/(4T\log 2)\) asymptotically to the tail of \(h\), while the product depth has law \(2h\).
The periodic extension is smooth at the flat zero, and two integrations by parts give summable Fourier coefficients.
The multiplication operators are injective because their symbols are positive almost everywhere.
The group-ring application assumes the scaled equality and automorphic factors.
The example supplies no finite group-ring realization or Task completion.
This review uses the accepted inputs at the interfaces below and does not re-audit their proofs or the original FK52 article.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2339_v1.md#statement) | Both layers, critical constant, output projections, input angles, automorphism consequence, smoothing and abelian attainment. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2339_v1.md#argument) | Whole proof including both saturations, displaced cutoffs, determinant identities, singular counts and circle construction. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Inequalities (2) and (3) for the nonnegative losses at the two cutoffs. |
| [Finding](#finding) | [C2337](../../claims/Yin_C_A2337_v1.md#decision-reviewed-single-product-cuts) | Comparison (1) for the full logarithms on the upper spectral space at depth \(2T\). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic multiplicativity for bounded invertibles in the finite algebra and its \(2\times2\) amplification. |
| [Finding](#finding) | [C2324](../../claims/Yin_C_A2324_v1.md#decision-reviewed-conditional-threshold) | Two-layer law, trace normalization and matching conditions in (1). |
