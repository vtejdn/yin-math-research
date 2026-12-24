---
author: Yin
---
# A positive inverse moment at critical sampling for sums of interval projections

A single interval projection has infinite logarithmic deficit at critical sampling.
With two or more intervals, each placed on its own free generator, the sum at the total critical density has a finite negative moment of positive order.
The threshold of finite negative moments is at most one half, and for two factors it is of order the smaller interval length when that length tends to zero with the other one in a fixed compact subinterval of \((0,1)\).

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(2\le n<\infty\), take the free group on \(n\) generators and use its decomposition as the free product of the infinite cyclic groups on those generators.
On each factor take an interval projection \(P_i\) of length \(p_i>0\), as in [C1670](Yin_C_A1670_v1.md#statement), and let
\[
          q=\sum_{i=1}^n p_i\le1,\qquad
          S=\sum_{i=1}^n w_i P_i,\qquad
          w_i>0,\quad\sum_i w_i\le1 .
\]
Let \(Y\) retain sites independently with probability \(q\) and set \(A=YSY|_Y\).
Using the inverse moment threshold \(a\) of [C1678](Yin_C_A1678_v1.md#statement), one has
\[
                   0<a(A)\le 1/2 .                                  \tag{1}
\]
Thus for some \(C,\kappa>0\) the expected trace of the spectral space through \(s\) is at most \(C s^\kappa\) for \(0<s\le1\).
The inverse trace at order \(1/2\) is infinite.
When \(q=1\), \(a(A)=1/2\) and the spectral mass through \(s\) is comparable to \(\sqrt s\) for small \(s\).

For \(n=2\), \(p_1\) in a fixed compact subinterval of \((0,1)\), and \(p_2\) sufficiently small,
\[
                          a(A)\asymp p_2                             \tag{2}
\]
with constants depending only on the compact subinterval, independently of the weights.

## Argument

### The individual range spaces

For \(p_i<y\le1\), take independent sites \(E_y\) on the factor.
The operator \(P_i E_y P_i|_{P_i}\) has the same positive spectral measure as \(E_y P_i E_y|_{E_y}\) by polar decomposition.
There is no kernel on \(P_i\) by [C1665](Yin_C_A1665_v1.md#statement).
For \(y<1\) its inverse moment threshold is therefore positive by [C1672](Yin_C_A1672_v1.md#statement), and at \(y=1\) it is the identity.
Multiplying by a positive constant does not affect the threshold.

For clarity, for any positive contraction \(B\) of support \(R\) on a factor and independent retention \(y\), the same polar comparison applies to
\[
               B^{1/2}E_y B^{1/2}|_R,\qquad E_y B E_y|_{E_y}.
\]
It uses the map \(B^{1/2} E_y:E_y\to R\) in the stationary algebra.
If \(y=\tau(R)\) and the second operator is injective, so is the first since both domains have the same dimension.
As \(y\) increases, the first operator increases in the uniform-label coupling.
Its threshold cannot decrease by spectral comparison.

### Induction over the factors

Split \(S\) into the first \(n-1\) terms and the last term, with supports in the two free factors of this grouping.
By [C1669](Yin_C_A1669_v1.md#statement) these supports have traces \(q-p_n,p_n\), and their sampled nullity functions are \((x-(q-p_n))_+\) and \((x-p_n)_+\).
The groups are torsion-free, so [C1676 (1)](Yin_C_A1676_v1.md#statement) and the additional nonparallel condition of [C1677](Yin_C_A1677_v1.md#statement) hold.
For \(n=2\) both single factor tests on the range spaces have positive threshold whenever \(\max(p_1,p_2)<y<q\), as just shown.
For \(n>2\) use the inductive conclusion at \(q-p_n\) for the first group of terms.
By the polar comparison and monotonicity it gives positive threshold on the first range space for \(y>q-p_n\) as well.
Hence in all cases [C1678 (2)](Yin_C_A1678_v1.md#statement) gives (1).
The spectral estimate follows by integrating a finite negative moment over the low spectral space.

### The square root bound and full retention

For every \(y\), \(m(y,t)\ge qt/(1+t)\) in C1678.
Consequently \(J_q(s)\ge c\sqrt s\) at small \(s\) by \(s=t_q(s)m(q,t_q(s))\).
The lower bound of C1678 (1) gives \(M(s)\ge c'\sqrt s\).
The integral test there diverges at order \(1/2\).

For full retention we check that a finite positive sum of these projections with total trace strictly less than one is bounded below on its support.
Use induction, splitting it into two groups with support projections \(R_1,R_2\) of traces \(a_1,a_2\) as above, here \(a_1+a_2<1\).
The one term assertion is immediate.
On the [coset tree](Yin_C_A1653_v1.md#ordering-by-removal-times) fix a vertex and assign each edge to its endpoint farther from this vertex.
Let \(D_i\) project onto the edges assigned to vertices of type \(i\).
Each type \(i\) coset receives at most one edge, and for \(z_i\in R_i\) of norm one we have \(\|D_i z_i\|\le\sqrt{a_i}\).
Indeed on each such coset the squared value at the assigned coordinate is bounded by the diagonal \(a_i\) times the squared norm there.

The complementary partition and Cauchy-Schwarz therefore give
\[
        |\langle z_1,z_2\rangle|\le
           \sqrt{a_1(1-a_2)}+\sqrt{a_2(1-a_1)}=:\rho<1.
\]
To see the maximum, write \(\|D_i z_i\|=\sin\theta_i\) for angles in \([0,\pi/2]\).
The bound before maximizing is \(\sin(\theta_1+\theta_2)\), and the sum of the two allowed upper angles is strictly less than \(\pi/2\).
The square \(\rho^2\) agrees with the upper endpoint \(r_+\) in the two free projection law recorded in [CK14-U001](../audits/literature/CK14/Yin_U001.md#ck14-u001).
The tree estimate above supplies the needed bound directly.
Thus the addition map from the direct sum of the two ranges is bounded below by \(\sqrt{1-\rho}\).
By polar decomposition \(R_1+R_2\) is bounded below on its support by \(1-\rho\).
The inductive lower bounds on the grouped operators prove the assertion.

If \(q=1\), both groups in the split of \(S\) have total trace strictly below one.
It follows that \(m(1,t)\asymp t\) at zero, and so \(M(s)\asymp\sqrt s\) by the full retention case of C1678 (1).
The trace of the spectral space through \(s\) is at most \(2M(s)\).
For a lower bound take fixed \(L>1\).
Above \(Ls\) the multiplier \(s/(u+s)\) is at most \(2/L\) times \(Ls/(u+Ls)\).
Hence the mass through \(Ls\) is at least \(M(s)-(2/L)M(Ls)\), bounded below by \(c\sqrt s\) for \(L\) large enough and then \(s\) small.
This proves the spectral assertion and \(a(A)=1/2\).

### A short second interval

For \(p_i<y<1\), the complementary identity [C1672](Yin_C_A1672_v1.md#complementary-corners) identifies the open spectral part of the individual range test with the compression of an interval of length \(1-p_i\) to retention \(1-y\).
The [single site bound in C1671](Yin_C_A1671_v1.md#statement) has absolute constants, so the first part of the [negative moment argument in C1672](Yin_C_A1672_v1.md#negative-moments) gives a threshold at least \(c(y-p_i)\) with absolute \(0<c<1\).
Here atoms at one do not change the threshold.

For \(n=2\) take \(y=p_1+p_2/2<q\), with \(p_2\) small compared with the lower bound on \(p_1\).
The two gaps are at least \(p_2/2\), so C1678 (2) gives the lower bound of (2).
For the upper bound take the first factor at \(y=q\).
Its interval length is in the specified compact range and its gap is \(p_2\), so [C1672 (1)](Yin_C_A1672_v1.md#statement) bounds the threshold above by \(C p_2\).
Use the other inequality in C1678 (2).
The comparison is unchanged by any fixed positive rescaling of either factor, proving the uniformity in the weights.

## Current assessment

[Selected decision](#decision-reviewed-free-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:57 |
| status | open |
| reason | The induction, the endpoint estimates and the uniformity as the second interval shrinks await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive threshold of inverse moments at critical sampling for any finite sum of at least two interval projections, divergence at order one half, full retention asymptotics and the short second interval regime. |
| argument | [Argument](#argument) | Pass between the two Gram corners on each factor, induct on the number of summands, estimate the angle below total trace one on a tree and apply the uniform single interval bounds. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Coset tree and placement of the individual operators. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Single interval ranks and full range above the threshold. |
| dependency | [C1669](Yin_C_A1669_v1.md#decision-reviewed-abelian-free-sums) | Nullity of grouped sums of projections. |
| dependency | [C1671](Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) | Uniform tail for interpolation with any gap. |
| dependency | [C1672](Yin_C_A1672_v1.md#decision-reviewed-logarithm-and-moments) | Complementary spectral measures, individual moment estimates and the short gap upper bound. |
| dependency | [C1676](Yin_C_A1676_v1.md#decision-reviewed-common-scale) | Strictness from the explicit curves. |
| dependency | [C1677](Yin_C_A1677_v1.md#decision-reviewed-critical-resolvent) | Nonparallel hypothesis for torsion-free groups. |
| dependency | [C1678](Yin_C_A1678_v1.md#decision-reviewed-critical-moments) | Critical exponent, resolvent comparisons and negative moment integral. |

### Decision reviewed-free-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:00 |
| status | proved |
| reason | I accept the proof after independent inspection of the induction, the endpoint and the short second interval estimate. I added a comparison of the tree constant with the recorded upper endpoint for free projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive threshold of inverse moments at critical sampling for any finite sum of at least two interval projections, divergence at order one half, full retention asymptotics and the short second interval regime. |
| argument | [Argument](#argument) | Pass between the two Gram corners on each factor, induct on the number of summands, estimate the angle below total trace one on a tree and apply the uniform single interval bounds. |
| dependency | [C1653](Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison) | Coset tree and placement of the individual operators. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Single interval ranks and full range above the threshold. |
| dependency | [C1669](Yin_C_A1669_v1.md#decision-reviewed-abelian-free-sums) | Nullity of grouped sums of projections. |
| dependency | [C1671](Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) | Uniform tail for interpolation with any gap. |
| dependency | [C1672](Yin_C_A1672_v1.md#decision-reviewed-logarithm-and-moments) | Complementary spectral measures, individual moment estimates and the short gap upper bound. |
| dependency | [C1676](Yin_C_A1676_v1.md#decision-reviewed-common-scale) | Strictness from the explicit curves. |
| dependency | [C1677](Yin_C_A1677_v1.md#decision-reviewed-critical-resolvent) | Nonparallel hypothesis for torsion-free groups. |
| dependency | [C1678](Yin_C_A1678_v1.md#decision-reviewed-critical-moments) | Critical exponent, resolvent comparisons and negative moment integral. |
| review | [R1639](../audits/reviews/Yin_R_A1639_v1.md#finding) | Both Gram corners, the critical moment threshold, the tree gap, the case of full retention and the uniform threshold for a short second interval. |
