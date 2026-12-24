---
author: Yin
---
# Inverse moments of critically sampled interval projections

## Finding

On 2026-12-24T13:59 UTC I independently checked the full statement and argument of [C1679 v1 through its initial decision](../../claims/Yin_C_A1679_v1.md#decision-initial), including the single interval comparison and both special regimes.
I had no role in developing the proof.
I received the fixed proposal in an isolated context and consulted the applicable rules and its mathematical prerequisites at the points of use.
I saw no development discussion, author defense or earlier review of this proposal.
The proof passes at the stated scope.
I used the accepted inputs below at their indicated interfaces without repeating their full proofs or assessing Task completion.

### Critical sampling and the two corners

All interval lengths are strictly between zero and one.
For the two groups of terms put \(d_1=q-p_n\) and \(d_2=p_n\).
The sum of the two operator norms is at most \(\sum_i w_i\le1\).
C1669 gives the support traces \(d_i\) at retention one and the nullities \(f_i(x)=(x-d_i)_+\) at every retention.
Since \(f_j^*(v)=d_jv\), the slack \(f_j^*(v)-f_i(qv)=\min(d_jv,d_i(1-v))\) is positive for \(0<v<1\).
These curves supply the strictness in C1676, and torsion freeness supplies the separate column condition in C1677.

The polar part of \(B^{1/2}E_y\) identifies the positive spectral measures with the unnormalized traces.
For a single interval the rank is \(p_i\) above \(p_i\), so the kernel of dimension \(y-p_i\) on the sampled side does not enter the range test.
At the inductive retention \(d_1\) injectivity on the sampled side gives injectivity on the range side by equality of the two domain traces.
Increasing retention then increases the range operator on a fixed corner, so its low spectral dimensions cannot increase.
Consequently both tests have positive thresholds at a common \(\max(d_1,d_2)<y<q\), starting with two single intervals.
C1678 (2) gives the claimed bounds, and a finite moment of order \(r>0\) bounds the mass through \(s\) by \(s^r\mathrm t_Y(A^{-r})\).

### Endpoint and full retention

Writing \(t=t_q(s)\), one has \(J_q(s)^2\ge qs/(1+t)\) and \(t\to0\).
Thus \(M(s)\gtrsim\sqrt s\), forcing divergence of the integral of \(M(s)s^{-1/2}\,ds/s\) at zero.
This checks the endpoint separately from the supremum of admissible orders.

The strict inequality in the tree argument concerns the sum \(a_1+a_2\) of support traces.
Each nonroot coset receives exactly its parent edge, so the coordinate estimate on each coset sums to \(\|D_i z_i\|^2\le a_i\|z_i\|^2\).
The partition need not be stationary for this norm estimate.
Since \(\arcsin\sqrt{a_1}+\arcsin\sqrt{a_2}<\pi/2\), the two complementary terms give the stated \(\rho<1\).
For \(z_i\in\operatorname{ran}R_i\) the addition map \(U\) therefore satisfies \(\|U(z_1,z_2)\|^2\ge(1-\rho)(\|z_1\|^2+\|z_2\|^2)\).
Since \(UU^*=R_1+R_2\), the same gap holds for the sum on its support.

At \(q=1\) the gap applies separately to both proper groups, giving \(m(1,t)\asymp t\) and hence \(M(s)\asymp\sqrt s\).
If \(c\sqrt s\le M(s)\le C\sqrt s\) near zero, the mass through \(Ls\) is at least \((c-2C/\sqrt L)\sqrt s\) by the stated multiplier comparison.
Fixing \(L>(2C/c)^2\) before taking \(s\) small gives the lower estimate after rescaling.
The upper estimate and finiteness of all moments below order \(1/2\) follow from the same resolvent bounds.

### Uniformity for two intervals

The complementary retention \(1-y\) is below the complementary length \(1-p_i\) by \(y-p_i\).
The absolute tail rate in C1671 therefore gives a finite moment for \(0<2r<c(y-p_i)\), \(r<1\), by the first comparison in C1672's negative moment argument.
This remains uniform as \(p_2\to0\).
At \(y=p_1+p_2/2\) both gaps are at least \(p_2/2\) once \(p_2\le p_1\).
At \(y=q\) only the first interval needs the compact-range upper estimate.
The map \(u\mapsto u/(1+u)\) lies between \(u/2\) and \(u\) on \([0,1]\), and a positive weight multiplies an individual moment by \(w_i^{-r}\) without changing finiteness.
These facts give uniform constants for the threshold comparison.

### Source scope

The cited project statements and arguments cover the mathematical inputs used here.
The expression for \(\rho^2\) also suggests the upper spectral edge for the compression of one free projection by another.
The proof derives the needed inequality directly on the tree.
Checking this possible overlap against a precise source for the law of two free projections remains an attribution question outside the supplied review inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1679_v1.md#statement) | All lengths, weights, critical retention, inverse moment bounds, endpoint, full retention and the shrinking interval. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1679_v1.md#argument) | Whole proof, including both inductions, the kernel and trace conventions, the spectral comparison and uniformity. |
| [Finding](#finding) | [C1653](../../claims/Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Right coset decomposition and tree incidence only. |
| [Finding](#finding) | [C1665](../../claims/Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Rank and completeness above the interval length. |
| [Finding](#finding) | [C1669](../../claims/Yin_C_A1669_v1.md#decision-reviewed-abelian-free-sums) | Grouped support traces and nullity curves for the finite family. |
| [Finding](#finding) | [C1670](../../claims/Yin_C_A1670_v1.md#statement) | Fourier interval convention and single interval comparison at equality. |
| [Finding](#finding) | [C1671](../../claims/Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) | Absolute single site tail rate for every positive gap. |
| [Finding](#finding) | [C1672](../../claims/Yin_C_A1672_v1.md#decision-reviewed-logarithm-and-moments) | Complementary open spectra, uniform lower bound from the tail and compact-range upper bound. |
| [Finding](#finding) | [C1676](../../claims/Yin_C_A1676_v1.md#decision-reviewed-common-scale) | Critical strict inequalities from the two nullity curves. |
| [Finding](#finding) | [C1677](../../claims/Yin_C_A1677_v1.md#decision-reviewed-critical-resolvent) | Column condition, range operators and expected traces. |
| [Finding](#finding) | [C1678](../../claims/Yin_C_A1678_v1.md#decision-reviewed-critical-moments) | Resolvent comparisons, full retention clause, inverse integral and both threshold inequalities. |
