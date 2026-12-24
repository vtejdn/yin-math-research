---
author: Yin
---
# Independent review of whole-block balancing by free unitaries

## Finding

At 2026-12-24T04:07 UTC I found no mathematical gap in [C1570 through its initial decision](../../claims/Yin_C_A1570_v1.md#decision-initial).
I reviewed the full statement and argument in an isolated agent context, with no role in development and no proposer discussions, defenses or prior findings on this submission.
I checked the two cited interfaces against the fixed inputs below and then checked the standard determinant attribution.
This finding covers C1570, including its endpoint cases and both volume bounds.
The submission contains no separate worked example.

### Rank tests

For \(e'=[(W^*)^{-1}e]\), the image of \(PW^*e'\) is the image of \(Pe\).
The positive contraction \(e'[WP]e'\) therefore has trace at most \(r(Pe)\).
Pairing the diagonal blocks of \([WP]\) with the moving projections \(e'_i\) incurs at most the sum of the block \(L^2\) errors weighted by \(\sqrt{\mathrm t(e_i)}\), since the invertible change preserves each block dimension.

To check that (2) implies (3), let \(R_{ia}\) restrict a column to copy \(a\) of block \(i\).
The coefficient of \(u_{jia}\) places \(PJ_iR_{ia}\) in row \(j\) alone.
For a column projection \(f\), taking the closed spans of the ranges of \(R_{ia}f\) over \(a\) gives the spaces of the proposed \(e_i\).
Thus \(f\le\bigoplus_i e_i^{\oplus m_i}\), and the combined coefficient image has dimension exactly \(l r(Pe)\).
The free Haar kernel formula of C883 applies with zero constant coefficient, product trace and distinct generators, so (2) forces zero kernel.
For coefficients in \(E\), the maximizing \(f\) can be taken over \(E\) by the discrete rank hypothesis of C883.
The \(e_i\) are the range projections of the corresponding horizontal lists over \(E\), hence lie over \(E\) by matrix star regularity.
The empty pencil has zero domain.
In reverse, restricting an injective pencil to the repeated \(e_i\) gives the required inequality with weights \(m_i/l\).
Exact rational weights suffice, and taking \(m_i=\lfloor lc_i\rfloor\) recovers arbitrary weights.

### Logarithmic comparison and descent

The identity \(J_i^*W=W_iJ_i^*\) gives \(V^*YP_l=BC^*\) even for nonnormal \(W\).
On \(P_l\), \(D=BC^*|_{P_l}\) has dense range because \(CB^*\) is injective.
Thus its initial support has trace \(b\), leaving exactly \(a-b\) for the term \(-2T(a-b)\).
Polar decomposition transfers the remaining trace to \(DD^*+e^{-2T}I_b\).
The two positive operator bounds use \(VV^*\le\|V\|^2 I\), \(Y^*Y\ge e^{-2T}I\) and \(BB^*\le e^{2T}I_b\).
For positive invertible \(Z\), the cyclic trace derivative in C1569 gives
\[
   \mathrm t\log(BZB^*)=\mathrm t\log Z+2\mathrm t\log|B|
\]
by removing the left polar unitary and varying \(|B|\) from the identity.
This verifies the sign, multiplicities and factor \(1/2\) in (5).

For \(T\ge1\) the integrand \(\log(\lambda+e^{-4T})/T\) on the spectrum of \(C^*C\) lies between \(-4\) and \(\log(1+\|C\|^2)\).
It tends to zero for every positive \(\lambda\), and injectivity gives zero spectral mass at the origin.
An integrable logarithm gives a constant lower bound by monotonicity.
For general weights the kernel term and the coefficient error each cost at most \(T(p-b/l)\) after division by \(l\).
Taking the lower limit for each fixed test before sending \(b/l\) to \(p\) proves the stated uniformity without a common spectral bound across tests.
When \(p=0\), \(P=0\) and every weight vanishes.

Writing \(R=[e^{tH}WP]\), differentiation of the range projection gives \(R'=(1-R)HR+RH(1-R)\) in the full matrix algebra.
The first derivative at zero is \(-\mathrm t(H^2)\) for the specified block direction, and the second derivative is \(2\|(1-R)HR\|_2^2\le2\mathrm t(H^2)\).
These computations of C1569 use no integer ranks or equal block sizes.
Since \(\|H\|\le1\), the drop of at least \(\mathrm t(H^2)/4\) at each half step and (4) with \(T=m/2\) force the mean squared error over \(m\) steps to tend to zero.
The resulting subsequence retains its block errors under removal of the left polar unitary because each target is scalar.

### Sources and limits

The cited C883 decision supplies the free Haar rank formula and the discrete maximizer.
I checked their application here and independently checked the two calculations in C1569 through its initial decision, without assuming the full C1569 claim.
The bounded volume identity is multiplicativity of the Fuglede–Kadison determinant in logarithmic form.
For attribution I checked [Pierre de la Harpe, *The Fuglede-Kadison determinant, theme and variations*, §3, (6) and pp. 8–9](https://arxiv.org/pdf/1107.1059v2#page=8), including the finite trace, matrix and corner conventions.
The local calculation suffices for the proof.
I found no missing proof input and made no assessment of priority, the remaining conclusions of either prerequisite or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1570 statement](../../claims/Yin_C_A1570_v1.md#statement) | All three equivalent conditions, rational and discrete restrictions, uniform sublinear and constant lower bounds. |
| [Finding](#finding) | [C1570 argument](../../claims/Yin_C_A1570_v1.md#argument) | Necessity, both pencil implications, rectangular comparison (5), limiting order and positive block balancing. |
| [Finding](#finding) | [C883 decision](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Application of (1) to the rectangular free Haar pencil and availability of a maximizing projection over the discrete coefficient algebra. |
| [Finding](#finding) | [C1569 initial decision](../../claims/Yin_C_A1569_v1.md#decision-initial) | Only the bounded volume identity and descent derivatives used by C1570. |
| [Finding](#finding) | [C1569 trace logarithm](../../claims/Yin_C_A1569_v1.md#a-lower-bound-with-sublinear-error) | Cyclic derivative and multiplicativity on bounded invertibles. |
| [Finding](#finding) | [C1569 descent](../../claims/Yin_C_A1569_v1.md#descent) | Range derivative, second derivative estimate, norm growth and subsequence argument for block changes. |
