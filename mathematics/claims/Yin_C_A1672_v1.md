---
author: Yin
---
# The logarithmic deficit and the threshold of inverse moments on both sides of interval sampling

For independent sampling of an interval projection on the integer line, the omitted-zero logarithm is finite away from the length of the interval.
Its deficit grows like the logarithm of the reciprocal density gap.
The threshold of finite negative moments on the positive spectrum is comparable to the gap itself.

I obtained these consequences for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Use \(A_{p,x}\), \(Z_{p,x}\) and the mass-\(x\) spectral measure \(\mu_{p,x}\) of [C1670](Yin_C_A1670_v1.md#statement) for \(0<p<1\), \(0<x<1\).
Let \(\delta=|p-x|\).
Set
\[
  D_{p,x}=-\int_{(0,1]}\log u\,d\mu_{p,x}(u),\qquad
  \gamma_{p,x}=\sup\left(\{0\}\cup
     \left\{b>0:\int_{(0,1]}u^{-b}\,d\mu_{p,x}(u)<\infty\right\}\right).
\]
Then \(D_{p,x}<\infty\) and \(\gamma_{p,x}>0\) for every \(x\ne p\), while \(D_{p,p}=\infty\) and \(\gamma_{p,p}=0\).
For \(a\le p\le1-a\) with \(0<a<1/2\) fixed, uniformly for sufficiently small \(\delta>0\),
\[
             D_{p,x}\asymp\log(1/\delta),\qquad
             \gamma_{p,x}\asymp\delta .                             \tag{1}
\]
The two comparisons use positive constants depending only on \(a\).
On the lower side \(x=p-\delta\), in the same range, the root cost satisfies
\[
    c e^{-C\delta t}\le\mathbb P(Z_{p,x}>t)\le C e^{-c\delta t}
                   \quad(t\ge0),\qquad
    \mathbb E Z_{p,x}^b\asymp_b \delta^{-b}\quad(b>0).                \tag{2}
\]
The moment constants may also depend on \(b\).

## Argument

### Complementary corners

This is the generic part of the two-projection calculation of [Halmos, Theorem 2, pp. 384–385](https://doi.org/10.2307/1995288), also recorded in [BSS17-U001](../audits/literature/BSS17/Yin_U001.md#bss17-u001).
We give the intertwiner directly in the stationary algebra to retain the trace identification.
For every \(p,x\) as above the restrictions of \(\mu_{p,x}\) and \(\mu_{1-p,1-x}\) to the open interval \((0,1)\) coincide.
Indeed write \(Y=Y_x,\ P=P_p,\ A=YPY|_Y\),
\(A'=(1-Y)(1-P)(1-Y)|_{1-Y}\), \(B=YP(1-Y)\).
Direct multiplication gives
\[
        AB=BA',\qquad BB^*=A-A^2,\qquad B^*B=A'-(A')^2.
\]
Hence the polar part of \(B\) identifies the two spectral spaces on \((0,1)\) and intertwines the operators there, as follows also by first using \(B(B^*B+\epsilon I)^{-1/2}\).
This identification preserves the unnormalized expected trace.
The complementary interval is a translate of \(S_{1-p}\), and the complementary sites have retention \(1-x\).
The atoms at one affect neither finiteness of any individual moment nor the deficit.
Thus it suffices to prove (1) below criticality.

### Root costs and the logarithm

For \(x<p\) the interpolation quantity \(Z(0)\) of [C1671](Yin_C_A1671_v1.md#statement) is \(Z_{p,x}\) by [C1670 (4)](Yin_C_A1670_v1.md#interpolation-and-the-trace).
This proves the upper tail even for arbitrary \(x<p\), and [C1670 (2)](Yin_C_A1670_v1.md#statement) supplies the lower tail near the threshold.
Integration against \(b t^{b-1}\,dt\) gives the moment estimate in (2).
By [C1665](Yin_C_A1665_v1.md#statement) the kernel is zero at and below the threshold.
Consequently by [C1670 (1)](Yin_C_A1670_v1.md#statement)
\[
       D_{p,x}=2\int_0^x\mathbb E Z_{p,r}\,dr
                           \le C\log\frac{p}{p-x}\qquad (x<p).
\]
The lower bound in (1) and the divergence at equality follow from C1670.
At equality the infinite deficit precludes every finite negative moment by \(-\log u\le b^{-1}u^{-b}\) on \((0,1]\).

### Negative moments

In the notation of [C1663](Yin_C_A1663_v1.md#statement), for \(0<x<p\) the trace moment under consideration is \(F_b(x)\), and \(M_b(x)=x\mathbb E e^{2b Z_{p,x}}\), since the other sites are independent of selection at the root.
For \(0<b<1\) the comparison there gives \(F_b(x)\le M_b(x)\).
The upper tail makes the right side finite whenever \(2b<c\delta\), proving positivity and the lower bound on \(\gamma_{p,x}\).

For \(\delta\) sufficiently small choose \(x'=x-\delta>0\).
At this retention the lower bound of (2) gives \(M_b(x')=\infty\) for \(b=C_0\delta\) with \(C_0\) a sufficiently large constant depending only on \(a\).
Indeed the exponent in that lower tail is at most \(2C\delta\).
Decrease the allowed gap so that \(b<1\).
The reverse estimate \(M_b(x')\le x' F_b(x)/(x-x')\) of C1663 forces \(F_b(x)=\infty\).
All higher negative moments diverge by the support bound, proving (1).

## Current assessment

[Selected decision](#decision-reviewed-logarithm-and-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:36 |
| status | open |
| reason | The complement comparison, uniformity and threshold estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finiteness and sharp orders of the deficit and the threshold for negative moments on the positive spectrum, with two-sided interpolation estimates. |
| argument | [Argument](#argument) | Identify the spectral measures in complementary corners, integrate the interpolation tails and transfer exponential moments of the cost by thinning. |
| dependency | [C1663](Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) | Two comparisons for moments of order below one. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | No kernel at or below the threshold. |
| dependency | [C1670](Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Interpolation identity, integrated logarithm and uniform lower bound. |
| dependency | [C1671](Yin_C_A1671_v1.md#decision-initial) | Uniform upper bound for the cost at the root. |

### Decision reviewed-logarithm-and-moments

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:40 |
| status | proved |
| reason | I accept the proof after independent inspection. The single site estimate used conditionally in R1632 is now proved in C1671. I added the checked attribution for the elementary calculation with two projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finiteness and sharp orders of the deficit and the threshold for negative moments on the positive spectrum, with two-sided interpolation estimates. |
| argument | [Argument](#argument) | Identify the spectral measures in complementary corners, integrate the interpolation tails and transfer exponential moments of the cost by thinning. |
| dependency | [C1663](Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) | Two comparisons for moments of order below one. |
| dependency | [C1665](Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | No kernel at or below the threshold. |
| dependency | [C1670](Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Interpolation identity, integrated logarithm and uniform lower bound. |
| dependency | [C1671](Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) | Uniform upper bound for the cost at the root. |
| review | [R1632](../audits/reviews/Yin_R_A1632_v1.md#finding) | Complementary corners, two bounds on the deficit, inputs for the interpolation tails and the comparison of thresholds. |
