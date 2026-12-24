---
author: Yin
---
# A two-sided spectral estimate through critical sampling of an interval

At critical independent sampling of a frequency interval the spectral mass below \(e^{-T}\) is of order \(1/T\).
Off the critical density the same prefactor is multiplied by an exponential whose rate is comparable to the gap in density.
The estimate is uniform through the change from injectivity to a positive atom at zero.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
They concern the stationary random compression on the integer line.
They give a quantitative obstruction to controlling the logarithm by rank alone in this setting.

## Statement

Take the Fourier interval projection of length \(p\) on \(\mathbb Z\), compressed to sites selected independently with probability \(x\).
Use the spectral measure \(\mu_{p,x}\) of total mass \(x\) in [C1672](Yin_C_A1672_v1.md#statement).
Put
\[
           \delta=|p-x|,\qquad
           B_{p,x}(T)=\mu_{p,x}((0,e^{-T}]).
\]
For each \(0<a<1/2\) there are \(c,C>0\) such that for every \(a\le p,x\le1-a\) and \(T\ge1\),
\[
           \boxed{\quad \frac{c}{T}e^{-C\delta T}
                \le B_{p,x}(T)\le\frac{C}{T}e^{-c\delta T}.\quad}     \tag{1}
\]
The atom at zero has mass \((x-p)_+\).
In particular, at \(x=p\) the trace integral of \(|\log u|^\gamma\) on \((0,1]\) is finite precisely for \(0<\gamma<1\) among positive orders.
As \(\delta\downarrow0\) through positive gaps the integral has order \(\delta^{1-\gamma}\) for \(\gamma>1\), has order \(\log(1/\delta)\) for \(\gamma=1\) and stays bounded for \(0<\gamma<1\).
Constants here may also depend on \(\gamma\).

## Argument

By [C1665](Yin_C_A1665_v1.md#statement) the atom has the stated mass.
By the [complementary corner identity in C1672](Yin_C_A1672_v1.md#complementary-corners) it suffices to prove (1) for \(x\le p\), where there is no atom at zero.
Use the notation of [C1670](Yin_C_A1670_v1.md#statement), writing
\[
 H_{p,x}(T)= L_{p,x}(e^{-T})
          =\int_0^x\mathbb E Z_{p,r}(e^{-T})\,dr
          =\int h_T(u)\,d\mu_{p,x}(u),\qquad
 h_T(u)=\tfrac12\log\frac{1+e^{-T}}{u+e^{-T}}.
\]
We write \(H_{p,x}(\infty)=L_{p,x}(0)\).
The integrands in both representations increase with \(T\).
In the estimates below constants can change at successive occurrences and depend only on \(a\).

### Upper bound by enlargement

If \(0<\eta<1-p\), then
\[
           H_{p,x}(2T)\le H_{p+\eta,x}(2T)+2T\eta
                          \quad(T\ge1).                             \tag{2}
\]
Indeed the compression increases by an operator of rank at most \(\eta\) in the expected trace, since the extra interval projection has that trace.
At each spectral cutoff the dimension below the cutoff can decrease by at most \(\eta\), by intersecting the original low spectral space with the kernel of the difference and comparing quadratic forms.
Integrate this count inequality for the decreasing function \(h_{2T}\) with values in \([0,2T]\).

For large \(T\) take \(\eta=T^{-1}e^{-\epsilon\delta T}\) with \(\epsilon\) from [C1673](Yin_C_A1673_v1.md#statement).
For \(0\le r\le x\), the lower bound on \(\eta\) there holds since \(p-r\ge\delta\).
Integrating its expectation estimate gives
\[
 H_{p+\eta,x}(\infty)-H_{p,x}(T)
           \le C\int_0^x T e^{-c(p+\eta-r)T}\,dr
           \le C' e^{-c\delta T}.
\]
Thus (2) yields \(H_{p,x}(2T)-H_{p,x}(T)\le C e^{-c\delta T}\).
For \(0\le u\le e^{-2T}\) we have \(h_{2T}(u)-h_T(u)\ge T/4\) for large \(T\), by bounding \(u+e^{-2T}\le2e^{-2T}\) and \(u+e^{-T}\ge e^{-T}\).
This gives the upper bound in (1) after rescaling, with the trivial mass bound on a bounded range of \(T\).

### Lower bound near the threshold

Take \(T\) large, \(\eta=1/T\), and restrict temporarily to \(0\le\delta\le\delta_1\) for a sufficiently small fixed \(\delta_1\).
At \(r\in[x-1/T,x]\) set \(d=p+\eta-r\), so that
\[
                      \delta+1/T\le d\le\delta+2/T.
\]
Use the [lower cost bound of C1670](Yin_C_A1670_v1.md#statement) for length \(p+\eta\) in \([a/2,1-a/2]\), reducing \(\delta_1\) and increasing the starting \(T\) if necessary.
It gives \(\mathbb P(Z_{p+\eta,r}>2T)\ge c_0 e^{-C_0 d T}\).
By the first estimate in [C1673](Yin_C_A1673_v1.md#statement) at scale \(KT\), for a sufficiently large fixed \(K>2\),
\[
 \mathbb P\big(Z_{p+\eta,r}>Z_{p,r}(e^{-KT})+e^{-KT/4}\big)
       \le C e^{-c K d T}\le\tfrac12 c_0 e^{-C_0 d T}.
\]
Here \(dT\ge1\) and the permitted minimum enlargement is at most \(1/(KT)\).
Since \(Z_{p,r}(e^{-T})\le\tfrac12\log(1+e^T)\le T\), the difference between the two regularized costs at \(KT\) and \(T\) is at least \(T/2\) on the first event outside the exception.
Elsewhere the difference is nonnegative.
Integrating on this interval of \(r\) gives
\[
              H_{p,x}(KT)-H_{p,x}(T)
                       \ge c_2 e^{-C_0\delta T}.                    \tag{3}
\]

For \(u>e^{-T/2}\) the difference \(h_{KT}(u)-h_T(u)\) is at most \(\tfrac12\log(1+e^{-T}/u)\le e^{-T/2}\).
Everywhere it is at most \(KT\).
Since there is no atom at zero, (3) implies
\[
                KT B_{p,x}(T/2)+e^{-T/2}\ge c_2 e^{-C_0\delta T}.
\]
Decrease \(\delta_1\) so \(C_0\delta_1\le1/4\).
The second term on the left is absorbed for large \(T\), proving the lower estimate after rescaling.

### A bound for the rest of the range

The probability that the sites from zero through \(N\) are all selected is \(x^{N+1}\).
On this event take as unit vector the normalized coefficients of \((1-z)^N\).
Their original norm is at least \(2^N/\sqrt{N+1}\) by evaluation at \(-1\).
The Rayleigh quotient of the compression on this vector is at most
\[
              (N+1)\sin^{2N}(\pi(1-a)/2)
\]
by evaluating the polynomial on the frequency interval.
Choose \(N=\lceil C_a T\rceil\) with \(C_a\) large enough for this to be at most \(e^{-T}/2\) for all \(T\ge1\).
Consequently the low spectral projection through \(e^{-T}\) has quadratic form at least \(1/2\) on this unit vector, and the sum of its diagonal entries over these sites is at least \(1/2\).
Use the zero extension of that projection and take expectations.
Stationarity and injectivity give
\[
               B_{p,x}(T)\ge\frac{x^{N+1}}{2(N+1)}
                              \ge c T^{-1}e^{-C T}.
\]
This covers all \(\delta\ge\delta_1\) by adjusting \(C\) in (1), and also the remaining bounded range of \(T\) for every gap.

Finally integrate \(B_{p,x}(T)\) against \(\gamma T^{\gamma-1}\,dT\).
The part below one is bounded by the mass, and on the rest (1) gives the assertions by integration of \(T^{\gamma-2}e^{-b\delta T}\) for fixed \(b>0\), splitting at \(1/\delta\) when the gap is positive.

## Current assessment

[Selected decision](#decision-reviewed-interval-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:42 |
| status | open |
| reason | The uniformity at the critical density, the spectral cutoff estimates and the lower bound in the full parameter range await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform two-sided small spectral mass estimates through the threshold on compact parameter ranges, the zero atom and the orders of logarithmic moments. |
| argument | [Argument](#argument) | Compare two regularization scales, bound the effect of enlargement by its rank, transfer a large interpolation cost on the last retention interval and use a fully retained block away from the threshold. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Atom at zero and injectivity at and below the threshold. |
| dependency | [C1670](Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Two formulas for the regularized trace and lower bound on the interpolation cost tail. |
| dependency | [C1672](Yin_C_A1672_v1.md#decision-reviewed-logarithm-and-moments) | Equality of the spectral measures on the open interval under complementation. |
| dependency | [C1673](Yin_C_A1673_v1.md#decision-reviewed-interpolation-correction) | Comparison in probability and in expectation of exact and regularized costs. |

### Decision reviewed-interval-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:45 |
| status | proved |
| reason | I accept the proof after independent inspection of the two regularization scales, the complementary corners, both uniform bounds and the logarithmic moments including the critical endpoint. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform two-sided small spectral mass estimates through the threshold on compact parameter ranges, the zero atom and the orders of logarithmic moments. |
| argument | [Argument](#argument) | Compare two regularization scales, bound the effect of enlargement by its rank, transfer a large interpolation cost on the last retention interval and use a fully retained block away from the threshold. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Atom at zero and injectivity at and below the threshold. |
| dependency | [C1670](Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Two formulas for the regularized trace and lower bound on the interpolation cost tail. |
| dependency | [C1672](Yin_C_A1672_v1.md#decision-reviewed-logarithm-and-moments) | Equality of the spectral measures on the open interval under complementation. |
| dependency | [C1673](Yin_C_A1673_v1.md#decision-reviewed-interpolation-correction) | Comparison in probability and in expectation of exact and regularized costs. |
| review | [R1634](../audits/reviews/Yin_R_A1634_v1.md#finding) | Full proof of the spectral bounds and their moment consequences throughout the stated parameter ranges. |
