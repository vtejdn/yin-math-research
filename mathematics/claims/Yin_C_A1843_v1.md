---
author: Yin
---

# Recovering the drift distribution at small scales from logarithmic singular tails

The distribution of absolute drift divided by variance, weighted by variance, determines each regularly varying logarithmic singular tail for the actions of C1842.
Conversely a regularly varying spectral tail forces the same scaling of the weighted distribution, with an explicit constant.
The converse includes the inverse square exponent even if the limiting coefficient is zero.

I obtained the equivalence on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [the small variance error estimate in C1842](Yin_C_A1842_v1.md#statement).
For the regular variation estimates compare [Kevei, Theorems 11–12 and Section 7](../audits/literature/Kev19/readme.md#yin), as in [C1220](Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass).
Here the inverse step uses ratios of the kernels at positive integer multiples of the scale.

## Statement

Take [the setting of C1842](Yin_C_A1842_v1.md#statement), including the probability trace and the normalization by the largest coefficient modulus \(b\).
Put
\[
  F(t)=\tau\mathbf1_{[0,b e^{-t}]}(|X|),\qquad
  N(t)=\nu([0,1/t]),\qquad
  \nu(A)=\mathbb E[V\mathbf1_{\{V>0,\ |\mu|/V\in A\}}] .
\]
Call an eventually positive function \(R\) regularly varying with exponent \(-a\) at infinity when \(R(ct)/R(t)\to c^{-a}\) for all \(c>0\).
For any real \(\beta\ge0\), the following are equivalent.

* \(N\) is regularly varying with exponent \(-\beta\).
* \(F\) is regularly varying with exponent \(-2-\beta\).

In either case
\[
  t^2 F(t)\sim (1+\beta)A_\beta N(t),\qquad
  A_0=\tfrac12,\qquad
  A_\beta=\frac{\beta\,\Gamma(\beta+1)\zeta(\beta+1)}
                       {2^{\beta+1}}\quad(\beta>0),                 \tag{1}
\]
where \(\Gamma\) denotes the gamma integral and \(\zeta\) the sum of reciprocal powers.
The conclusion holds also with an open upper endpoint or with any fixed positive threshold multiplier in place of \(b\).

## Argument

### Passing to the interval gain

For any decreasing regularly varying function \(R\) of exponent \(-a\), convergence in its definition is uniform for \(c\) in compact positive intervals by monotonicity and a finite mesh.
For \(\eta>0\) the ratios for multiplying the argument by two lie between \(2^{-a-\eta}\) and \(2^{-a+\eta}\) above a fixed threshold.
Iteration and monotonicity give
\[
     \frac{R(ct)}{R(t)}\le C_\eta\max(c^{-a-\eta},c^{-a+\eta})
\]
when both arguments are above that threshold.
They also give \(1/R(t)=O_\eta(t^{a+\eta})\) when \(a\ge0\).
These are the elementary forms of the uniform convergence and Potter bounds used below.

Let \(D(t)=D_t(f)\) and use the comparisons in [C1840](Yin_C_A1840_v1.md#two-scales-of-interval-gain) with the same ordering and normalization, and \(F_Y^0,M,J\) there.
Regular variation of \(F(t)\) at the stated exponent is equivalent to that of \(F_Y^0(t)\), with ratio tending to one.
Indeed either one bounds the other between translates with shifts \(O(\sqrt t)\) up to \(O(e^{-c\sqrt t})\) by the product bounds, applied also at \(t+2\sqrt t\).
If \(F_Y^0\) is regularly varying as above then
\[
           M(t)=\int_t^\infty F_Y^0(u)\,du
                         \sim t F_Y^0(t)/(1+\beta)
\]
by scaling to \([1,\infty)\) and using the ratio bound with \(\eta<1\).
Conversely if \(M\) has exponent \(-1-\beta\), the same asymptotic follows by bounding \(F_Y^0(t)\) between its averages on intervals of length \(\epsilon t\) ending or beginning at \(t\), and letting \(\epsilon\downarrow0\).
Indeed the two ratios to \(M(t)/t\) then tend to the derivative in magnitude \(1+\beta\) of \(c^{-1-\beta}\) at one.
These are the tail forms of Karamata integration and monotone density.

By C1840 (4), \(M\) and \(D\) bound one another above by a backward shift of size \(O(\sqrt t)\) and an exponentially small error, through \(J\).
Taking forward shifts as well gives equivalence of regular variation with exponent \(-1-\beta\), with ratio tending to one.
Thus the spectral assertion is equivalent to regular variation of \(R(t)=tD(t)\) with exponent \(-\beta\), and in that case
\[
                       t^2F(t)\sim (1+\beta)R(t).                    \tag{2}
\]
The ratio and reciprocal bounds above apply to \(R\) as well, by applying them to decreasing \(D\) and multiplying by the argument.

### The error after rescaling

First suppose either \(N\) or \(R\) has exponent \(-\beta\) in the sense of the statement, and denote that function by \(B\).
Then \(N(t)\le C B(t)\) for all sufficiently large \(t\), by C1842 (3) and the polynomial lower bound on \(B\) if \(B=R\).
Hence uniformly in \(w\ge1\) and sufficiently large \(t\),
\[
                N(t/w)\le C_\eta w^{\beta+\eta}B(t).
\]
Use the ratio bound when \(t/w\) is large and finiteness of \(\nu\) and the reciprocal bound otherwise.
By summing over \(tz\le1\) and the dyadic ranges \(2^i<tz\le2^{i+1}\) this gives \(U_j(t)=O(B(t))\) for \(j>\beta+\eta\) in the notation of C1842.
Apply C1842 (2) with arbitrarily small \(\epsilon\) and arbitrarily large decay order to get
\[
             R(t)-Q(t)=o(B(t)),\qquad
             Q(t)=\int\Phi(tz)\,d\nu(z),\quad
             \Phi(w)=w/(e^{2w}-1),\quad\Phi(0)=1/2 .                  \tag{3}
\]

If \(B=N\), the measures \(d\nu\) pushed to \(w=tz\) and divided by \(N(t)\) have cumulative masses tending to \(w^\beta\) at each \(w>0\).
Thus they converge against compactly supported continuous tests on \([0,\infty)\) by step approximation, to the measure \(m_\beta\) of density \(\beta w^{\beta-1}\) when \(\beta>0\), or the point mass at zero when \(\beta=0\).
The dyadic bound and exponential decay allow the test \(\Phi\) as well.
Then
\[
              Q(t)/N(t)\longrightarrow \int\Phi(w)\,dm_\beta(w)
                              =A_\beta .
\]
For \(\beta>0\) expand \(\Phi(w)=w\sum_{n\ge1}e^{-2nw}\) and integrate termwise to obtain the constant of (1).
Together with (2)–(3) this proves the forward implication.

### Inverting the kernel ratios

Suppose \(B=R\), so \(Q(t)\sim R(t)\).
Take the probability laws \(\rho_t\) of
\[
             y=e^{-2tz}\in[0,1]\quad\text{under}\quad
                         \Phi(tz)d\nu(z)/Q(t).
\]
The candidate limit \(\rho\) is the law of \(e^{-2w}\) under \(\Phi(w)dm_\beta(w)/A_\beta\).
For \(n\ge1\) set
\[
 B_n(y)=y^{n-1}\frac{1-y}{1-y^n},\qquad B_n(1)=1/n .
\]
These continuous functions are normalized ratios since for \(y=e^{-2w}\) one has \(n B_n(y)=\Phi(nw)/\Phi(w)\).
Consequently
\[
      \int B_n\,d\rho_t=\frac{Q(nt)}{n Q(t)}
                \longrightarrow n^{-1-\beta}=\int B_n\,d\rho
\]
by scaling of \(m_\beta\).
At \(\beta=0\) the limit for \(n=2\) is the unique maximum value of \(y/(1+y)\), attained only at one.
This forces concentration at one, as desired.

For \(\beta>0\), \(Q(t)\to0\) by the ratio bound, so \(\nu\) has no atom at zero and neither \(\rho_t\) nor \(\rho\) has one at \(y=1\).
Write \(e_n(y)=y^{n-1}(1-y)\).
On \(y<1\) the geometric series gives
\[
                        B_n(y)=\sum_{l\ge1}e_{nl}(y).
\]
For \(L\ge2\) keep only indices \(l\) not divisible by any prime up to \(L\).
This restricted sum is a finite linear combination of \(B_{nd}\) by inclusion and exclusion over those primes, with \(d\) a product of distinct ones, including the empty product.
Its integral therefore converges to the corresponding integral under \(\rho\).
The restricted sum exceeds \(e_n\) by at most \(\sum_{l>L} B_{nl}\).
For large \(t\), the integrals of these bounding terms are at most \(C(nl)^{-1-\beta/2}\) under both laws, by the ratio bound for \(Q\).
Thus the integrals of each \(e_n\) converge as \(L\) may be taken arbitrarily large.
Since \(e_n=y^{n-1}-y^n\) and both laws have mass one, all ordinary moments converge.
This gives convergence for every continuous test on \([0,1]\) by uniform polynomial approximation.

Finally for any \(a>0\),
\[
    \frac{N(t/a)}{Q(t)}
          =\int_{[e^{-2a},1]} \frac{d\rho_t(y)}{\Phi(-\tfrac12\log y)}
             \longrightarrow \frac{a^\beta}{A_\beta}.
\]
Indeed the reciprocal is continuous and bounded there, and the limiting law has no atom at \(e^{-2a}\), allowing continuous cutoffs on either side.
This proves regular variation of \(N\) and (1).
Any change of the upper endpoint convention or fixed multiplier in \(F\) sandwiches one tail between constant argument shifts of the other, so regular variation of either implies equivalence and regular variation of the other.

## Current assessment

[Selected decision](#decision-reviewed-tail-inversion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T02:59 |
| status | open |
| reason | The inverse recovery, constants and endpoint case await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between regular variation of the spectral tail and of the weighted small drift distribution, including index zero. |
| argument | [Argument](#argument) | Neighboring scales, integration of the kernel and recovery of ordinary moments from its integer ratios. |
| dependency | [C1842](Yin_C_A1842_v1.md#decision-initial) | Weighted ratio distribution and error bounds (2)–(3). |
| dependency | [C1840](Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) | Product, integral and gain comparisons in (4) and the associated argument. |
| support | [Kev19](../audits/literature/Kev19/readme.md#yin) | Potter bounds, Karamata integration and monotone density, with the needed forms proved locally. |
| support | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Earlier tail estimates and recovery by monotonicity. |

### Decision reviewed-tail-inversion

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:02 |
| status | proved |
| reason | I accept the proof. The scaled gain error is negligible in both directions. The integer kernel ratios recover ordinary moments by finite prime exclusions, with concentration at the endpoint in the zero exponent case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence between regular variation of the spectral tail and of the weighted small drift distribution, including index zero. |
| argument | [Argument](#argument) | Neighboring scales, integration of the kernel and recovery of ordinary moments from its integer ratios. |
| dependency | [C1842](Yin_C_A1842_v1.md#decision-reviewed-weighted-criterion) | Weighted ratio distribution and error bounds (2)–(3). |
| dependency | [C1840](Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) | Product, integral and gain comparisons in (4) and the associated argument. |
| support | [Kev19](../audits/literature/Kev19/readme.md#yin) | Potter bounds, Karamata integration and monotone density, with the needed forms proved locally. |
| support | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Earlier tail estimates and recovery by monotonicity. |
| review | [R1806](../audits/reviews/Yin_R_A1806_v1.md#finding) | Independent inspection of both implications, the constants and all endpoint conventions. |
