---
author: Yin
---

# The rate of contraction of the column orbit measures exactly the rank lost in a limit

In the [column operations of C1319](Yin_C_A1319_v1.md#statement), cap the size of the change of variables at **every** step.
The best norm attained under this cap has a direct spectral interpretation up to uniform constant factors.
Over a family of markings its power exponent in the cap is the largest possible loss of rank divided by the complementary dimension.
This distinguishes a failure of a lower bound with continuous ranks from a rank loss, even without the dispersion hypothesis of [C1193](Yin_C_A1193_v1.md#when-the-bound-controls-determinants).

I developed this comparison on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Take a fixed \(m\)-by-\(n\) integral word matrix \(A\), \(n\ge2\), and any nonempty family \(\mathcal G\) of marked groups of the given length.
Use \(A_G,F_G,T_G,d_G(s)\) for the corresponding operators and numbers of [C1319](Yin_C_A1319_v1.md#two-norms-and-a-finite-list).
Write
\[
  f(s)=\sup_{G\in\mathcal G}(-\log d_G(s)),\qquad z(s)=s-f(s)\quad(s\ge0).
\]
Use either operator norm or root mean square, independently denoted by \(\nu_1,\nu_2\).
For \(R\ge0\) put
\[
  M(R)=\inf\left\{\nu_1(F_G U):
        G\in\mathcal G,\quad \nu_2(U_j)\le e^R\text{ for every prefix }U_j\right\}.
\]
Use the finite alphabet of C1319 over \(G*\mathbb F(u,v)\), with \(U\) the whole word.
In the root mean square version one may use just the group coefficients by the independent infimum over \(W\) in C1319 for each endpoint.
One can also cap just the endpoint \(U\) in place of its prefixes in the assertions below.

Let
\[
  D=\sup\big\{\limsup_i\operatorname{rk} A_{G_i}-\operatorname{rk} A_H:
                         G_i\in\mathcal G,\quad G_i\to H\big\}
\]
in the marked group topology, with the summed group trace on projections.
The limit \(H\) need not be a member.
Then \(0\le D<n\), \(z\) is strictly increasing to infinity and
\[
 \begin{split}
       -\log M(z(s))&=f(s)+O_A(1) \qquad(s\to\infty),\\
       \lim_{R\to\infty}\frac{-\log M(R)}{R}&=\frac{D}{n-D}.          \tag{1}
 \end{split}
\]
All additive constants and starting thresholds in the first assertion are independent of \(\mathcal G\).
In particular \(M(R)>0\) at every finite \(R\).
Its limit is positive exactly when \(\inf_G\mathcal P_G(A_G)>-\infty\), with \(G\) in the family.
If it goes to zero with \(D=0\) then the decay is slower than every power of the cap \(e^R\).
If all the ranks in the family and at its limits are integral, any **positive** exponent in (1) is at least \(1/(n-1)\).

## Argument

### Reading the cap

Write \(d_*(s)=\inf_G d_G(s)=e^{-f(s)}\).
At finite \(s\) it is at least \(e^{-s}\).
By [C1319 (1)](Yin_C_A1319_v1.md#infima-and-paths) in root mean square, both norms dominating that norm, we have
\[
                  M(R)^2\ge d_*(s)^2-e^{2(R-s)} .                  \tag{2}
\]
Conversely [C1319 (2)](Yin_C_A1319_v1.md#infima-and-paths) starting at the identity gives
\[
                  M(z(s)+\log 4)\le d_*(s).                         \tag{3}
\]
Indeed \(e^s d_G(s)\ge1\).
First approach \(d_*(s)>0\) with groups and then use arbitrarily small errors, respecting the slack between twice \(e^s d_G(s)\) and four times \(e^s d_*(s)\).
The bound is in operator norm for both quantities, as needed for every choice.

Let \(\mu_G\) be the spectral probability of \(T_G\) in normalized trace.
Fix a common upper bound \(K\ge1\) on the operator norms of \(T_G\), from the coefficient sum of \(A\).
All first moments are at least \(1/n\), since a nonzero integral matrix has squared coefficient norm at least one, and the zero matrix gives \(T_G=I\).
For \(s\ge0\),
\[
 \frac{d}{ds}(s+\log d_G(s))
             =\int \frac{x}{x+e^{-2s}}\,d\mu_G(x)
              \in[c,1],\qquad c=\frac1{n(K+1)} .
\]
This follows by bounded differentiation on compact intervals.
Infima preserve these two slope inequalities, so \(z\) is continuous and \(c(s'-s)\le z(s')-z(s)\le s'-s\) for \(s'\ge s\ge0\).
Also \(f\) is nondecreasing and \(1\)-Lipschitz.
The initial \(z(0)\) lies between zero and \(\tfrac12\log(K+1)\).

In (2) put \(R=z(s)-\log 2\) for large \(s\) to get
\(M(R)\ge\sqrt{3/4}\,e^{-f(s)}\).
Together with (3), shifting the variable \(s\) by bounded amounts using the slope bounds gives the first assertion of (1) and positivity at each finite cap by monotonicity.
The limit as the cap increases is \(e^{\inf_G\mathcal P_G(A_G)/n}\) by (1) of C1319, since each word has only finitely many prefixes.

### Measuring the rank lost

For \(t>0\) put \(b_G(t)=\mathrm t\mathbf1_{(0,t]}(|A_G|)\).
We have
\[
                        D=\lim_{t\downarrow0}\sup_G b_G(t).          \tag{4}
\]
Indeed along a convergent sequence the measures of \(|A_{G_i}|\) including zero converge weakly to the corresponding measure at \(H\).
This follows by moments of the squares and polynomial approximation on a common compact interval as in [C726](Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace).
At a positive continuity point \(t\) of the limit measure, the mass through \(t\) converges, including zero.
The upper limit of \(b_{G_i}(t)\) is therefore at least the loss of rank.
Use continuity points tending to zero.

Conversely take \(t_i\downarrow0\) and groups approaching the suprema at \(t_i\).
Pass to a subsequence with convergent ranks and which converges as marked groups, by deciding each word eventually and using the quotient by the eventually trivial words.
For each fixed positive continuity point of the limit measure the mass through that point bounds the limiting small positive mass at \(t_i\) plus the limiting nullity of the sequence.
Letting that point decrease to zero gives (4).

Finally, uniformly as \(s\to\infty\),
\[
                  f(s)=\frac1n\sup_G\int_0^s b_G(e^{-v})\,dv+O_A(1).
\]
Indeed \(\tfrac12\log(x+e^{-2s})\) differs from \(\log\max(\sqrt x,e^{-s})\) by at most \(\tfrac12\log 2\).
The positive logarithm is bounded and the zero singular values of \(A_G\) contribute at \(x=1\) for \(T_G\).
Bound the supremum of integrals above by the integral of the pointwise supremum and below by \(s\sup_G b_G(e^{-s})\).
Equation (4) gives \(f(s)/s\to D/n\).
The slope bound forces \(D/n\le1-c\).
Now \(z(s)/s\to1-D/n>0\), so the first estimate in (1) gives the second.
The stated alternatives and the integral-rank gap follow, since there are only finitely many possible integer losses at this width.

## Current assessment

[Selected decision](#decision-reviewed-contraction-rate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:22 |
| status | open |
| reason | The cap comparison, including the two norms and the rank-loss exponent, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both formulas (1), the starting range and uniformity, endpoints, prefixes and consequences. |
| argument | [Argument](#argument) | Equations (2)–(4), correction on the kernel, both slopes and both rank comparisons. |
| dependency | [C1319](Yin_C_A1319_v1.md#infima-and-paths) | Equations (1)–(2) for the normalized norms, finite word and prefix estimates. |
| dependency | [C726](Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace) | Moment comparison and weak convergence, here with bounded support. |

### Decision reviewed-contraction-rate

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:26 |
| status | proved |
| reason | R1273 verifies the cap bounds on all combinations of norms, the two expressions for the largest rank loss and the uniform threshold. I accept the contraction rate with these hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both formulas (1), the starting range and uniformity, endpoints, prefixes and consequences. |
| argument | [Argument](#argument) | Equations (2)–(4), correction on the kernel, both slopes and both rank comparisons. |
| dependency | [C1319](Yin_C_A1319_v1.md#infima-and-paths) | Equations (1)–(2) for the normalized norms, finite word and prefix estimates. |
| dependency | [C726](Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace) | Moment comparison and weak convergence, here with bounded support. |
| review | [R1273](../audits/reviews/Yin_R_A1273_v1.md#finding) | Complete independent review including direct verification of the finite-word comparisons used from C1319. |
