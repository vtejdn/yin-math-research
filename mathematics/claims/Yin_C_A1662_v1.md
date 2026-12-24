---
author: Yin
---
# An integrable inverse on every strictly subcritical Bernoulli restriction of a free sum

On the entire open interval of retention probabilities below the nullity threshold, the compressed operator has finite inverse trace.
In fact the diagonal of the inverse has moments of every order.
When one free factor is torsion-free this diagonal has a stretched exponential tail.
Even a sum with divergent logarithm can have these properties for every retention probability below one.

I developed this argument on 24 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It continues the [branch estimate of C1656](Yin_C_A1656_v1.md#statement) using the exact nullity threshold and a separate treatment of parallel columns.

## Statement

Take \(K=B_1+B_2\) as in [C1658](Yin_C_A1658_v1.md#statement), with support projections \(R_i\) on the factors of positive traces \(p_i\).
Use the exact threshold \(q_*\) of [C1660](Yin_C_A1660_v1.md#statement).
Let \(Y\) be independent sites of probability \(0<q<q_*\), \(A=YKY|_Y\), and at a selected \(g\) put
\[
             V_g=\lim_{s\downarrow0}\langle(A+sI_Y)^{-1}
                                               \delta_g,\delta_g\rangle.
\]
Then
\[
           \mathbb E[V_g^\gamma\mid g\in Y]<\infty\qquad(\gamma>0),
             \qquad \mathrm t_Y(A^{-1})<\infty .                    \tag{1}
\]
For \(i=1,2\) let \(k_i\) be the number of columns of \(R_i\) parallel to its root column, including the root.
If \(k_i=1\) for at least one factor, in particular if at least one factor is torsion-free, then there are \(c,C,\nu>0\) such that
\[
               \mathbb P(V_g>t\mid g\in Y)\le C e^{-c t^\nu}
                                               \qquad(t\ge1).       \tag{2}
\]
These estimates allow constants depending on the operators and \(q\).
They imply
\[
                        \mathrm t_Y\mathbf1_{[0,s]}(A)=o(s)
                                                   \quad(s\downarrow0).
\]
The higher moments in (1) concern the scalar diagonal.

In particular for \(p_1+p_2\ge1\) these conclusions hold for every \(0<q<1\).
This includes (2) for the [smooth injective examples of C1654](Yin_C_A1654_v1.md#half-circles-and-injectivity), which have infinite negative logarithmic integral before restriction.

## Argument

### Linear contribution from parallel columns

Put \(m_i=k_i-1\).
We first show
\[
                            q^2 m_1m_2<1.                            \tag{3}
\]
Suppose both \(m_i>0\), since otherwise this is immediate.
By [C1661 (2)](Yin_C_A1661_v1.md#statement), \(f_i(x)=m_i x^2/2+O(x^3)\) at zero in the notation of [C1659](Yin_C_A1659_v1.md#statement).
It follows that \(f_2^*(v)=v^2/(2m_2)+O(v^3)\) as \(v\downarrow0\).
Indeed \(f_2(x)\ge c_0 x^2\) on the unit interval for some \(c_0>0\), by the expansion and monotonicity.
Thus a maximizing \(x\) is at most \(v/c_0\).
The quadratic maximum gives the upper estimate there up to \(O(v^3)\), and \(x=v/m_2\) gives the lower estimate.
Apply the variational formula of C1659 at any \(q'\) strictly between \(q\) and \(q_*\).
Then \(f_1(q'v)-f_2^*(v)\le0\), so comparison of the quadratic terms gives (3).

For the probabilities at small scales write
\[
                 F_i(a)=\mathbb P(U_{g,i}(0)<a)\qquad(a>0)
\]
using the branch energies of C1658.
By C1660 both tend to zero at zero.
We prove that for every \(b>1\) there are \(L>b\), \(C_1<\infty\) such that, for both \(i\) with \(j=3-i\) and all sufficiently small \(a>0\),
\[
                F_i(a)\le q m_i F_j(ba)+C_1 F_j(La)^2.              \tag{4}
\]

### Controlling the remaining columns

Fix \(i\) and on its factor use a spectral projection
\[
                        P'=\mathbf1_{[\beta,1]}(B_i)
\]
for a sufficiently small \(\beta>0\), so \(B_i\ge\beta P'\).
We can take \(P'\) of positive trace \(p'\) with precisely the same columns parallel to the root as for \(R_i\).
Every parallelism persists by projection.
For other columns there is a uniform strict gap of the absolute entries in the root column of \(R_i\) below \(p_i\) by [C1661](Yin_C_A1661_v1.md#statement).
As \(\beta\) decreases, the root column of \(P'\) approaches that of \(R_i\) in norm, hence uniformly in its entries, and \(p'\to p_i\).
This proves the assertion.

On the coset of \(g\) call another selected edge \(h\) cheap if \(U_{h,j}(0)<La\).
These choices are independent of one another with common probability \(x=qF_j(La)\), by [the branch splitting in C1658](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors).
We distinguish the \(m_i\) other sites whose columns are parallel to that at \(g\).
The probability that at least two of these sites are cheap is at most \(\binom{m_i}{2}x^2\).
The probability that a parallel site is selected with cost below \(ba\) is at most \(q m_i F_j(ba)\).

Use the loss of \(P'\delta_g\) to the span from all cheap sites except the parallel ones.
By [C1661 (1)](Yin_C_A1661_v1.md#statement), except on an event of probability \(O(x^2)\), this loss is at most some fixed \(\epsilon<p'\).
Indeed the event that the loss from all cheap sites exceeds \(\epsilon\) contains the event of any cheap parallel column, and the difference has probability \(O(x^2)\).
Conditioning on no cheap parallel column leaves the nonparallel sample unchanged and has probability tending to one.
Here \(L\) will be fixed independently of \(a\).

Outside the stated exceptional events let \(w\) be the coefficient on the only cheap parallel column, multiplied by its phase relative to the entering column, or zero if none.
This coefficient costs at least \(ba|w|^2\).
After allowing all cheap nonparallel columns for free, the coset norm for \(P'\) is still at least \(\sqrt{d}|1+w|\) with \(d=p'-\epsilon>0\), before adding any expensive columns.
If the remaining coefficients have norm \(z\), they reduce this norm by at most \(z\) and cost at least \(La z^2\).
Thus the cost in [C1658 (4)](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors) at zero shift is at least
\[
 \begin{split}
        ba|w|^2+\beta(\sqrt d|1+w|-z)_+^2+La z^2
                      &\ge a(b|w|^2+\kappa |1+w|^2),\\
           \kappa&=\frac{\beta d L}{\beta+La}.
 \end{split}
\]
Choose \(L>b\) large enough for \(dL>b/(b-1)\) on both sides.
For sufficiently small \(a\), \(\kappa\ge b/(b-1)\).
The minimum over \(w\) of the last parenthesis is \(b\kappa/(b+\kappa)\ge1\).
This proves (4).

### Iterating the tail inequality

Since \(F_j\le1\), (4) also gives \(F_i(a)\le C_2 F_j(La)\) for small \(a\).
Substituting the full bound for the linear term in (4) and this simpler bound for the squared term gives
\[
               F_i(a)\le \theta F_i(b^2 a)+C_3 F_i(L^2 a)^2,
                      \qquad \theta=q^2m_1m_2<1.                   \tag{5}
\]
Fix any exponent \(d_0>0\) and choose \(b>1\) close enough to one that \(\theta b^{2d_0}<1\).
With \(L,C_3\) now fixed, choose \(\eta>0\) with \(\theta b^{2d_0}+\eta L^{2d_0}<1\).
For \(a\le a_0\) sufficiently small we have \(C_3 F_i(L^2 a)\le\eta\).
Dividing (5) by \(a^{d_0}\) therefore bounds \(F_i(a)/a^{d_0}\) by the larger of the two ratios at \(b^2 a,L^2 a\).
Iterating until the argument is at least \(a_0\) yields \(F_i(a)\le (a/a_0)^{d_0}\) for \(a\le a_0\).

If \(\theta=0\), take one fixed \(b>1\), increase \(C_3\) to at least one and choose \(a_0\) small with \(C_3 F_i(a_0)\le1/2\).
Then \(C_3 F_i(a_0 L^{-2n})\le2^{-2^n}\) by (5).
By monotonicity this gives \(F_i(a)\le C_4\exp(-c_4 a^{-\nu})\) for small \(a>0\), with \(\nu=\log 2/(2\log L)>0\).
The torsion-free case has \(k_i=1\) on the indicated side by C1661.

Given \(g\in Y\), [C1658 (5)](Yin_C_A1658_v1.md#zero-energy-and-zero-cost-competitors) gives \(V_g^{-1}=U_{g,1}(0)+U_{g,2}(0)\) and the two energies are independent of selection at \(g\).
In particular \(\mathbb P(V_g>t\mid g\in Y)\le F_i(1/t)\).
This proves (2), and integrating the polynomial estimate with \(d_0>\gamma\) gives the first assertion in (1).
The restricted trace of the inverse is \(q\) times the conditional first moment by monotone convergence.
Injectivity and integrability of the inverse give \(\mathrm t_Y\mathbf1_{[0,s]}(A)/s\le\mathrm t_Y(A^{-1}\mathbf1_{(0,s]}(A))\to0\).
The last applications follow from \(q_*=1\) in C1660 for \(p_1+p_2\ge1\) and the support traces \(1/2,1/2\) in C1654.

## Current assessment

[Selected decision](#decision-reviewed-subcritical-inverse)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:55 |
| status | open |
| reason | The truncation, parallel column costs, iteration and trace conclusion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite inverse trace, all moments of the inverse diagonal below the exact threshold and stretched exponential tails in the absence of parallel translates on one side. |
| argument | [Argument](#argument) | Identify the coefficient from parallel columns, retain that class at a fixed spectral cutoff, estimate the cheaper competitors and iterate the linear and quadratic contributions. |
| dependency | [C1654](Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Application to injective kernels with divergent logarithm. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch infima, independence on a coset and the inverse diagonal relation. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Exact variational formula for sampled nullity. |
| dependency | [C1660](Yin_C_A1660_v1.md#decision-reviewed-retention-threshold) | Threshold and vanishing of the branch probabilities. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Almost full loss estimate and the quadratic coefficient for parallel columns. |

### Decision reviewed-subcritical-inverse

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:59 |
| status | proved |
| reason | I accept the proof after independent inspection of the coefficient at the origin, the cutoff projection, the separate parallel contribution and the iteration at all exponents. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite inverse trace, all moments of the inverse diagonal below the exact threshold and stretched exponential tails in the absence of parallel translates on one side. |
| argument | [Argument](#argument) | Identify the coefficient from parallel columns, retain that class at a fixed spectral cutoff, estimate the cheaper competitors and iterate the linear and quadratic contributions. |
| dependency | [C1654](Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Application to injective kernels with divergent logarithm. |
| dependency | [C1658](Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) | Branch infima, independence on a coset and the inverse diagonal relation. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Exact variational formula for sampled nullity. |
| dependency | [C1660](Yin_C_A1660_v1.md#decision-reviewed-retention-threshold) | Threshold and vanishing of the branch probabilities. |
| dependency | [C1661](Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) | Almost full loss estimate and the quadratic coefficient for parallel columns. |
| review | [R1622](../audits/reviews/Yin_R_A1622_v1.md#finding) | Full independent check including the cheaper coefficient sets, the stretched exponential diagonal estimate and the example with divergent logarithm. |
