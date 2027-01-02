---
author: Yin
---

# Sharp rates for monotone polynomial approximation with the logarithm omitted at zero

For Yin on A0006 v2 along S49, I asked on 2 January 2027 UTC how fast an estimate from the first \(N\) Gram moments can improve away from zero while assigning exactly zero to the kernel.
C466 gives monotone rational polynomials and C1755 gives sharp bounds under a power law.
Here one sequence works for every power law at once and admits a precise criterion for faster rates.
No kernel dimension or regularity of the spectral measure enters the construction.

## Statement

### A criterion for the error profile

Let \(\Omega:[1,\infty)\to[0,\infty)\) be finite and nondecreasing, extended by zero below one.
The condition
\[
                        \int_1^\infty\frac{\Omega(y)}{y^2}\,dy<\infty    \tag{1}
\]
is necessary and sufficient for the following approximation property.
For every integer \(M\ge1\) write
\[
                 F_M(0)=0,\qquad F_M(t)=-\log(Mt)\quad(0<t\le1).
\]
There are rational polynomials \(P_N\) of degree at most \(N\) with \(P_N(0)=0\), nondecreasing pointwise in \(N\) to \(F_M\) on \([0,1]\), such that for \(N\ge C\sqrt M\)
\[
      0\le F_M(t)-P_N(t)
          \le C\big(1+\log^+(1/(Mt))\big)
                          \exp(-\Omega(cN\sqrt t))\quad(0<t\le1).        \tag{2}
\]
Here \(c,C>0\) may be fixed in terms of the profile alone.
The polynomials can be chosen with a positive common denominator per polynomial and with this denominator and all absolute numerators bounded by \(\exp(C(N+\log M))\).
Given a computable sequence of integer upper bounds \(m_j\ge\Omega(2^{j+1})\) with \(\sum_{j\ge0}2^{-j}m_j\) bounded by a supplied number, one can compute all coefficients and constants.
This additional effective input is not required for existence.

Necessity already holds at \(M=1\) along any unbounded sequence of degrees, without monotonicity or the coefficient bounds, even allowing complex polynomials with the absolute error estimate in (2) and the given value at zero.
It is the simultaneous control over all positive \(t\) that is at issue here.

For example, one can use
\[
                \Omega(y)\ \asymp\
             \frac{y}{\log(e+y)\,[\log\log(e^e+y)]^\beta}
                      \qquad(y\to\infty)
\]
for every \(\beta>1\), but no such rate for \(\beta\le1\).
In particular exponential decay in \(N\sqrt t\) is impossible in (2).

### Matrix inputs

Let \(A\) be a square matrix of order \(k\) over an integral group ring, with \(\|A\|^2\le M\) for the operator norm.
Use left convolution and summed regular trace \(\mathrm t\).
Then
\[
            \tfrac12\mathrm t P_N(A^*A/M)\ \uparrow\
                                   -\mathcal P(A)                    \tag{3}
\]
with zero omitted, including divergence to infinity.
Each expression uses only the first \(N\) Gram moments and is rational.
The same approximants for a fixed \(M\) and a single effective profile in the example with \(\beta=2\) give the following conclusion for every \(\alpha>0\).
If \(b_A(v\sqrt M)\le Bv^\alpha\) for \(0<v\le1\), where \(b_A(u)\) counts \((0,u]\) for \(|A|\) with summed trace, the gap in (3) is at most
\[
                  C_\alpha B N^{-\alpha}(1+\log N)
                                         \quad(N\ge C\sqrt M).        \tag{4}
\]
This is the order for unknown kernel in C1755.
The necessity of (1) concerns polynomial approximation on a full interval and gives no impossibility claim for a restricted group class.

## Argument

### Nested kernels

Under (1) choose \(m_j=\lceil\Omega(2^{j+1})\rceil\), or use the supplied integer bounds.
Then \(S=\sum_{j\ge0}2^{-j}m_j<\infty\), by bounding the integral on each \([2^{j+1},2^{j+2}]\) from below.
Also \(\Omega(y)\le S y\) for \(y\ge1\), by choosing \(2^j\le y\le2^{j+1}\).
Fix an integer \(B_0\ge 4(1+S)\).
For \(N\ge B_0\) let \(n=2^h\) be the largest power of two at most \(N/B_0\).

Use the polynomial of C1755 and C2240
\[
       D_m(t)=\left(\frac{\sin(m\theta)}{m\sin\theta}\right)^2,
                           \qquad t=\sin^2\theta,\quad 0\le\theta\le\pi/2.
\]
At zero its value is one.
It has degree \(m-1\) and on the positive interval is between zero and \(\min(1,1/(m^2t))\).
For dyadic \(m\) the identity
\[
             D_{2m}=D_m(1-m^2t D_m)
\]
gives integer coefficients starting at \(D_1=1\), and \(D_{2m}\le D_m\).
Set
\[
             K_N(t)=D_n(t)\prod_{j=0}^{h-1}D_{2^{h-j}}(t)^{m_j}.
\]
It decreases weakly at every point with increasing \(N\), equals one at zero and has degree at most \(n(1+S)\le N/4\).
For \(y=n\sqrt t\ge2\) take the index \(j\) such that \(2^{j+1}\le y<2^{j+2}\).
Then \(0\le j<h\), the corresponding powered factor is at most \(4^{-m_j}\), and \(m_j\ge\Omega(y/2)\).
Thus
\[
                         K_N(t)\le y^{-2} e^{-\Omega(y/2)} .           \tag{5}
\]

### Assigning the omitted value

Take \(P_N(t)=-Mt\) before \(N\ge8 B_0\sqrt M\).
This is a lower bound since \(x-\log x\ge1\) for \(x>0\).
For \(N\) from this threshold on set
\[
  \begin{split}
        Q_N(t)&=\int_t^1(1-K_N(v))\,\frac{dv}{v},\\
        P_N(t)&=-Mt+(1-K_N(t))(Q_N(t)-u_N+Mt),
  \end{split}                                                         \tag{6}
\]
where \(u_N\) are nonincreasing rationals with
\(0\le u_N-\log M\le2^{-N}\).
For example approximate \(\log M\) by a dyadic number with denominator \(2^{N+4}\) to within \(2^{-N-3}\) using the series in C466, then add \(2^{-N-1}\).
The resulting error intervals are disjoint in decreasing order.

The integral is a polynomial of degree at most that of \(K_N\), since \(K_N(0)=1\).
It increases weakly, and C2240 with \(D_n\) and shift zero gives
\[
                  Q_N(t)\ge -\log(t+e/n^2).
\]
Indeed \(K_N\le D_n\) and this is the negative of the upper polynomial comparison there.
Thus the second factor in (6) after \(1-K_N\) is at least
\[
        Mt-\log(Mt+eM/n^2)-2^{-N}\ge 1-eM/n^2-2^{-N}>0
\]
since \(n>N/(2B_0)\).
Both factors increase weakly, so the polynomials are nondecreasing from the first stage, vanish at zero and have the claimed degree.

For \(t>0\) the nonnegative gap is
\[
      \int_t^1 K_N(v)\,\frac{dv}{v}
              +(u_N-\log M)+K_N(t)(Q_N(t)-u_N+Mt).
\]
When \(y\ge2\), the integral is at most \(y^{-2}\exp(-\Omega(y/2))\) by (5), using \(1/(n^2v)\) as the prefactor under the integral.
The parenthesis is at most \(\log^+(1/(Mt))+Mt\), with \(Mt\le y^2\).
Use \(c=1/(4B_0)\).
Then \(cN\sqrt t\le y/2\) and \(\Omega(cN\sqrt t)\le N/4\), so the dyadic error is also admissible in (2).
For \(y<2\), \(Mt\le4\), the profile vanishes at \(cN\sqrt t\), and the gap is at most \(Mt-\log(Mt)\).
This proves (2).
Even if \(\Omega\) stays bounded, the bounds with \(y^{-2}\) and \(2^{-N}\) give convergence at each fixed \(t>0\) for fixed \(M\).

For the coefficient estimates use the sum of absolute coefficients.
For \(D_m\) at dyadic sizes its norm \(b_m\ge1\) satisfies \(b_{2m}\le 2m^2 b_m^2\) by the displayed recursion.
Dividing its logarithm by \(2m\) and summing over dyadic \(m\) gives \(\log b_m=O(m)\).
Consequently the norm of \(K_N\) is at most \(\exp(O(N))\) by the same degree budget.
Integration in (6) costs at most twice the norm of \(1-K_N\) and a common denominator dividing the least common multiple of \(1,\ldots,N\).
For a power of two \(2d\) the ratio of this common multiple through \(2d\) to the one through \(d\) divides \(\binom{2d}{d}\).
Indeed each new prime power in \((d,2d]\) contributes one prime factor to the ratio and at least one to the binomial coefficient by counting multiples in the factorials.
There is at most one new power per prime.
Iterating from the next dyadic size above \(N\) bounds the common multiple by \(\exp(O(N))\).
The remaining multiplication by \(1-K_N\), the term \(Mt\) and the dyadic denominator have the asserted total cost.

### Necessity on the full interval

Assume the absolute estimate at \(M=1\) along the given degrees, taking \(N\ge2\).
Introduce the polynomial of degree at most \(2N\)
\[
       B_N(z)=z^N\left(1-\frac{P_N((2-z-z^{-1})/4)}{2\log N}\right).
\]
It has \(B_N(1)=1\).
We show that its norm \(H_N\) on the unit circle is uniformly bounded.
For \(|z|\le1\) it is bounded by \(H_N\), and for \(|z|\ge1\) by \(H_N|z|^{2N}\), by the maximum principle applied also to the reversed polynomial.
Taking the linear coefficient on a circle of radius \(1/(2N)\) about any point of the closed unit disk gives \(|B_N'|\le 2eNH_N\) throughout that disk.
For \(\delta=1/(8e)\) and \(\delta/N\le|\theta|\le\pi\), the input \(t=\sin^2(\theta/2)\) is at least \(\delta^2/(\pi N)^2\).
The error estimate then bounds \(|B_N(e^{i\theta})|\) by a fixed constant since \(\log(1/t)=O(1+\log N)\).
If a maximum is on the excluded arc, the derivative estimate changes its value by at most \(H_N/4\) on going to the nearest endpoint.
This proves \(H_N\le H\) for one finite \(H\ge1\).

Take \(r_N=1-\eta/N\) with \(0<\eta<1/(4eH)\), so \(|B_N(r_N)|\ge1/2\).
The polynomial circle mean inequality gives
\[
  \int_{-\pi}^{\pi} \log\frac{H}{|B_N(e^{i\theta})|}
       \frac{1-r_N^2}{|1-r_N e^{i\theta}|^2}\,\frac{d\theta}{2\pi}
                          \le\log(2H).
\]
Indeed apply the polynomial mean formula of C1793 to
\((1+r_N z)^{2N}B_N((z+r_N)/(1+r_N z))\), whose logarithmic mean is at least the logarithm of its absolute constant term.
The added factor has zero logarithmic mean.
The angular change of measure is exactly the one in C3076 (4).

The integrand is nonnegative.
On substituting \(\theta=y/N\), \(0<y\le\pi N\), the density including the factor \(1/N\) is at least a positive constant times \(1/(1+y^2)\), since the denominator is at most \((\eta^2+y^2)/N^2\).
For each fixed \(y>0\) we have
\[
       \frac{-\log\sin^2(y/(2N))}{2\log N}\longrightarrow1,\qquad
       N\sin(y/(2N))\ge y/\pi
\]
for all sufficiently large \(N\) in the inequality.
It follows that \(\limsup_N |B_N(e^{iy/N})|\le C\exp(-\Omega(cy/\pi))\), enlarging \(C\) if necessary.
Extend the nonnegative integrands by zero beyond \(\pi N\) and apply the integral inequality for lower limits.
The integral of \((\Omega(cy/\pi)-C')_+/(1+y^2)\) is finite for a fixed \(C'\).
This is (1).
The example follows by the integral test at infinity, taking an eventually increasing representative of the indicated order.

### Integration and an effective profile

For an explicit example at \(\beta=2\), let
\[
       a_j=\left\lceil
            \frac{2^j}{(j+1)\lceil\log_2(j+2)\rceil^2}
                            \right\rceil,\qquad
       \Omega(y)=\max_{0\le j\le\lfloor\log_2 y\rfloor}a_j
                                    \quad(y\ge1).
\]
The maximum has the indicated order since on the last half of the index interval the denominators are comparable, and the earlier numerators are at most the square root of the largest dyadic numerator.
Use \(m_j=\max_{0\le i\le j+1} a_i\).
Replacing that maximum by the sum shows \(S\le4\sum_i 2^{-i}a_i\).
The ceiling costs at most two in the last sum.
Grouping \(2^l\le i+1<2^{l+1}\) for \(l\ge1\) bounds the remaining tail by \(\sum_{l\ge1}l^{-2}\le2\), so \(S\le20\) including \(i=0\).

For (3) use the spectral measure of \(|A|/\sqrt M\), with argument \(t=v^2\) in the polynomials.
The factor \(1/2\) exactly accounts for the square, and \(P_N(0)=0\) omits the kernel at every stage.
The lower bound \(-Mt\) permits monotone integration.
Every Gram moment is an integer before rescaling by \(M\).
For (4), below \(v=1/N\) split at \(2^{-j}/N\) for \(j\ge0\).
On \(2^{-j-1}/N<v\le2^{-j}/N\) the gap is at most \(C(1+\log N+j)\) and the mass at most \(BN^{-\alpha}2^{-j\alpha}\).
Above \(1/N\) take the intervals \(2^j/N<v\le2^{j+1}/N\) through one.
There the bound is \(C(1+\log N)\exp(-\Omega(c2^j))\) and the mass at most \(B N^{-\alpha}2^{(j+1)\alpha}\).
The second sum converges for every fixed \(\alpha>0\) since the chosen \(\Omega(y)\) grows faster than every constant times \(\log y\).
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-profile)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:22 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary and sufficient profiles for monotone polynomial estimates on the full interval, coefficient cost and a common sequence at all power laws. |
| argument | [Argument](#argument) | Nested dyadic kernels, an integrated polynomial corrected at zero, a circle mean argument at reciprocal degree and dyadic integration. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational upper bounds for the scalar logarithm and the earlier monotone construction. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial kernels and integration, power-law comparison and the scope of its sharpness. |
| dependency | [C2240](Yin_C_A2240_v1.md#decision-reviewed-logarithm-shifts) | The shifted upper estimate from integrating a single kernel at shift zero. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Polynomial circle mean inequality by factorization. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Attribution for the polynomial Jensen formula in the normalization of C1793. |
| dependency | [C3076](Yin_C_A3076_v1.md#decision-reviewed-opposite-corrections) | Angular change of density in (4). |
| support | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | Comparison with the summable scale construction for smooth functions. |
| support | [C3078](Yin_C_A3078_v1.md#decision-reviewed-finite-observations) | Motivation for monotonicity at zero with no rank input. |

### Decision reviewed-profile

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:28 |
| status | proved |
| reason | The dyadic factors remain ordered while resolving all positive scales. A circle mean estimate at distance reciprocal to the degree forces the same integrability condition even along a subsequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessary and sufficient profiles for monotone polynomial estimates on the full interval, coefficient cost and a common sequence at all power laws. |
| argument | [Argument](#argument) | Nested dyadic kernels, an integrated polynomial corrected at zero, a circle mean argument at reciprocal degree and dyadic integration. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational upper bounds for the scalar logarithm and the earlier monotone construction. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial kernels and integration, power-law comparison and the scope of its sharpness. |
| dependency | [C2240](Yin_C_A2240_v1.md#decision-reviewed-logarithm-shifts) | The shifted upper estimate from integrating a single kernel at shift zero. |
| dependency | [C1793](Yin_C_A1793_v1.md#decision-reviewed-winding) | Polynomial circle mean inequality by factorization. |
| support | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Attribution for the polynomial Jensen formula in the normalization of C1793. |
| dependency | [C3076](Yin_C_A3076_v1.md#decision-reviewed-opposite-corrections) | Angular change of density in (4). |
| support | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | Comparison with the summable scale construction for smooth functions. |
| support | [C3078](Yin_C_A3078_v1.md#decision-reviewed-finite-observations) | Motivation for monotonicity at zero with no rank input. |
| review | [R3074](../audits/reviews/Yin_R_A3074_v1.md#finding) | Independent check of both directions, coefficient cost, effectivity and the spectral estimates for all power laws. |
