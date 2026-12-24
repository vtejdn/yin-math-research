---
author: Yin
---
# A cubic nullity bound for independent restrictions on a torsion-free group

For a scalar projection the quadratic term in the expected kernel dimension under sparse independent sampling counts the columns parallel to the root.
On a torsion-free group it vanishes, and the cubic remainder is uniform at fixed positive trace.
The estimate also bounds the chance of losing almost the entire projected root vector to the span of the sample.

I obtained the estimates for Yin on 24 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The loss estimate applies even when the tested column is outside that span.

## Statement

Use the projection \(P\), trace \(p>0\), independent sites \(D_x\), functions \(f_P,h_P\) and loss \(\Delta_x\) of [C1657](Yin_C_A1657_v1.md#statement) and [its argument](Yin_C_A1657_v1.md#a-differential-inequality).
In particular \(\Delta_x\) is the squared projection norm of \(P\delta_o\) onto the closed span from other selected sites.
Write
\[
  a_g=|P_{go}|^2/p,\qquad J=\{g:a_g=p\},\qquad
  k=|J|,\qquad \rho=\sup_{g\notin J}a_g
\]
with empty supremum zero.
Then \(J\) is a finite subgroup, \(\rho<p\), and for \(\rho<b<\epsilon<p\) and \(0\le x\le1/2\),
\[
 \begin{split}
       1-(1-x)^{k-1} &\le h_P(x)\le\mathbb P(\Delta_x>\epsilon)\\
               &\le 1-(1-x)^{k-1}+C x^2,\\
       C&=\frac{(1-p)^2}{b(b-\rho)}
                          +\frac{2(1-p)}{p(\epsilon-b)^2}.           \tag{1}
 \end{split}
\]
Consequently
\[
                f_P(x)=\tfrac12(k-1)x^2+O(x^3)\qquad(x\downarrow0).
                                                                    \tag{2}
\]
If \(H\) is torsion-free, put \(N=\lceil 2/p\rceil\).
Then \(k=1\) and \(\rho\le p(1-1/(2N^2))\).
Thus the choices \(b=p(1-1/(4N^2))\), \(\epsilon=p(1-1/(8N^2))\) give
\[
                 0\le f_P(x)\le C x^3/3\qquad(0\le x\le1/2),         \tag{3}
\]
where one may replace \(\rho\) by its upper bound in \(C\).
All constants can then be chosen uniformly for \(p\) in any compact subinterval of \((0,1]\).

### Consequence on two factors

In [C1660](Yin_C_A1660_v1.md#statement), suppose \(p_1+p_2<1\).
If the factor of smaller support trace is torsion-free, choosing either one in a tie, then
\[
                            q_*\ge q_0+\eta(p_1,p_2)                \tag{4}
\]
for a strictly positive quantity depending only on the traces.
In particular the bound from the two finite averaging projections admits a uniform strict improvement at the same fixed traces on torsion-free groups.

## Argument

### Parallel columns

With \(v_g=P\delta_g\) the quantity \(a_g/p\) is the squared absolute inner product of the normalized \(v_g,v_o\).
Thus \(J\) is the stabilizer of the root line under right translation, and \(\sum_g a_g=1\) gives finiteness and \(\rho<p\).
A selected parallel column forces \(\Delta_x=p\), giving the first inequality in (1).

The distance between the rank one projections onto the two lines, measured in Hilbert–Schmidt norm divided by \(\sqrt2\), is \(\sqrt{1-a_g/p}\) by expansion of the squared norm.
Translation and the triangle inequality give
\[
                  1-a_{g^j}/p\le j^2(1-a_g/p)\qquad(j\ge1).
\]
If \(g\) has infinite order and \(1-a_g/p\le1/(2N^2)\), then all powers from zero through \(N\) contribute at least \(p/2\) each to \(\sum_g a_g\), impossible since \((N+1)p/2>1\).
This gives the torsion-free bound.

### Replacing a projection by a scaled compression

Put \(Q\) equal to the projection onto the closure of the range of \(P D_x\) and \(L=p^{-1}P D_x P\).
In the stationary algebra \(QL=L\) and
\[
  \mathrm t(L)=x,\qquad
  \mathrm t(L^2)=x+\frac{1-p}{p}x^2,\qquad
  \mathrm t((Q-L)^2)=\frac{1-p}{p}x^2-f_P(x).                      \tag{5}
\]
Indeed cyclicity gives \(p^2\mathrm t(L^2)=\mathrm t(D_x P D_x P)=xp^2+x^2(p-p^2)\) by independence at distinct sites.
The third formula uses \(\mathrm t(Q)=x-f_P(x)\).

Condition on the root being omitted, leaving all other bits unchanged.
Then \(Q_{oo}=\Delta_x\) and \(L_{oo}=\sum_{g\ne o}a_gD_x(g)\).
The conditional probability that their difference in absolute value exceeds \(\epsilon-b\) is at most
\[
             \frac{(1-p)x^2}{p(1-x)(\epsilon-b)^2}
\]
by (5) and the diagonal bound by the squared column norm.
When no other site of \(J\) is selected, \(L_{oo}=Z:=\sum_{g\notin J}a_gD_x(g)\).
We have
\[
        Z^2-\rho Z\le
           \sum_{g\ne h,\ g,h\notin J}a_g a_hD_x(g)D_x(h).
\]
On \(Z>b\) the nonnegative sum on the right is at least \(b(b-\rho)\).
Its expectation is at most \(x^2(1-p)^2\).
Together with the probability of a selected parallel column these bounds give (1).

The [supporting slope identity](Yin_C_A1657_v1.md#marginal-probabilities) identifies \(h_P(x)\) with \(f_P'(x)\) almost everywhere.
Integrating (1) gives (2) and (3), including uniformity by the choices of \(N,b,\epsilon\).

### Improved retention

Take \(p_1\le p_2\) as in the [scalar comparison in C1660](Yin_C_A1660_v1.md#comparing-the-extremal-functions).
The exact maximum in [C1659](Yin_C_A1659_v1.md#statement) tests \(f_1(qv)-f_2^*(v)\).
The subtracted term is at least \(\Phi_{1-p_2}(v)\), which has strictly positive second derivative at zero and vanishes there with first derivative zero.
By (3) the first term is at most \(C v^3/3\) for \(0\le v\le1/2\), uniformly for \(0\le q\le1\).
Thus the difference is strictly negative on some \(0<v\le d\), with \(d>0\) depending only on the traces.
On the compact interval \([d,1]\) the difference at \(q_0\) is bounded above by the strictly negative function \(\Phi_{p_1}(q_0 v)-\Phi_{1-p_2}(v)\) of C1660.
Take \(\eta\) equal to half the minimum of \(1-q_0\) and the minimum of the negative of that function there.
The Lipschitz bound in C1657 keeps the difference negative up to \(q=q_0+\eta\).
It vanishes at \(v=0\), proving (4).

## Current assessment

[Selected decision](#decision-reviewed-cubic-nullity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:53 |
| status | open |
| reason | The probability estimate, constants and uniform strict improvement await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse loss, the quadratic coefficient determined by parallel columns, the uniform cubic bound on torsion-free groups and a strict improvement of the retention interval. |
| argument | [Argument](#argument) | Compare the range projection with a scaled compression in trace square norm, bound the two-site contribution, apply the translation estimate to powers and use the exact nullity formula. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Loss, supporting probabilities and scalar extremal curves. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Exact maximum for the free sum. |
| dependency | [C1660](Yin_C_A1660_v1.md#decision-initial) | Strict comparison at the universal threshold away from zero. |

### Decision reviewed-cubic-nullity

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:55 |
| status | proved |
| reason | I accept the proof after independent inspection of the loss bound, the uniform control of nonparallel translates and the strict improvement of the retention interval. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse loss, the quadratic coefficient determined by parallel columns, the uniform cubic bound on torsion-free groups and a strict improvement of the retention interval. |
| argument | [Argument](#argument) | Compare the range projection with a scaled compression in trace square norm, bound the two-site contribution, apply the translation estimate to powers and use the exact nullity formula. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Loss, supporting probabilities and scalar extremal curves. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Exact maximum for the free sum. |
| dependency | [C1660](Yin_C_A1660_v1.md#decision-reviewed-retention-threshold) | Strict comparison at the universal threshold away from zero. |
| review | [R1621](../audits/reviews/Yin_R_A1621_v1.md#finding) | Full independent check including the sparse coefficient and the compact comparison in the application. |
