---
author: Yin
---
# Substitution from a finite set of logarithmic tests

A potential bound against finitely many scalar points allows different orders of vanishing at those points.
The scalar bound uses a zero contribution when the two arguments coincide.
The corresponding polynomial bound uses lower triangular sections to remove the exact multiplicity at each point before averaging.

I obtained the comparison on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It is designed for the degree-six case of [C1495](Yin_C_A1495_v1.md#the-two-permutations), where a scalar coefficient may approach cancellation.

## Statement

Let \(\log^\# t=\log t\) for \(t>0\) and \(\log^\#0=0\).
Let \(T\) be an affiliated operator with integrable positive logarithm in a von Neumann algebra with a faithful normal tracial state.
Use the full logarithm \(\ell\), including the kernel.
Assume that for a nonempty finite set \(S\subset\mathbb C\), weights \(\theta_a>0\) of sum one and \(c\ge0\),
\[
             \ell(T-bI)\ge\sum_{a\in S}\theta_a\log^\#|b-a|-c
                              \qquad(b\in\mathbb C).                 \tag{1}
\]
In particular the Brown measure of \(T\) has no atoms.

Let \(B(z)\) be a polynomial of degree at most \(d\ge1\) with bounded coefficients in a von Neumann algebra with a faithful normal finite trace of mass \(h>0\).
Use \(T\) in an independent tensor factor.
Assume \(B\) has maximum scalar rank \(h\).
For \(a\in S\) use the length \(n\) lower triangular Toeplitz section \(W_n^a(B)\) with block entries the coefficients of \(B(a+z)\) at row index minus column index, zero outside the degree interval.
For each \(a\) choose a finite real lower bound \(l_a\) justified by either test
\[
           \ell(B(a))\ge l_a
        \qquad\text{or}\qquad
           \limsup_n \mathcal P(W_n^a(B))/n\ge l_a .                 \tag{2}
\]
Here \(\mathcal P\) omits all zero singular values and matrix traces are summed.
Then
\[
                         \ell(B(T))\ge
                            \sum_{a\in S}\theta_a l_a-dhc .          \tag{3}
\]

There is a rectangular version.
Let \(P(z)\) be a bounded-coefficient matrix polynomial of degree at most \(d\) with maximum scalar rank \(\rho>0\).
Take a bounded matrix \(A\) of the same size and rank \(\rho\), allowing a trace-preserving enlargement independent of \(T\), such that \(B(z)=A^*P(z)A^*\) has maximum rank \(\rho\).
For example take \(A=P(u)\) at an independent Haar coordinate as in [C1515](Yin_C_A1515_v1.md#choosing-the-square-corner).
Use the section test in (2) for \(B\).
Then \(\mathcal P(A)>-\infty\), and
\[
     \operatorname{rk}P(T)=\rho,\qquad
     \mathcal P(P(T))\ge\sum_{a\in S}\theta_a l_a-d\rho c-2\mathcal P(A).
                                                                       \tag{4}
\]

## Argument

Condition (1) gives a finite Brown potential at every point by the [Brown formula](../audits/literature/HS07/Yin_U002.md#hs07-u002), proving the atom assertion.
In the square case choose \(w\) with \(\ell(B(w))>-\infty\).
This follows from any direct test or, when using a section test, by [C1514 (1)](Yin_C_A1514_v1.md#statement) for \(B(a+z)\) and its finite circular mean at radius one.
Use [C1513 (3)](Yin_C_A1513_v1.md#companion-formula) with companion Brown measure \(\beta\) of mass \(dh\).

For each \(a\in S\) put
\[
  \phi_a(\lambda)=
  \begin{cases}
     \log|1-(a-w)\lambda|,&1-(a-w)\lambda\ne0,\\
     \log|\lambda|,&1-(a-w)\lambda=0 .
  \end{cases}
\]
Then
\[
                   \ell(B(w))+\int\phi_a\,d\beta\ge l_a .            \tag{5}
\]
For a direct test the exceptional point has zero mass because the full logarithm at \(a\) is finite.
For a section test consider
\[
       f_a(s)=\int_{\mathbb T}\ell(B(a+su))\,du
             =\ell(B(w))+
                \int\log\max\{|1-(a-w)\lambda|,s|\lambda|\}\,d\beta .
\]
This follows by the companion formula and circular averaging, with \(du\) Haar probability and the positive part integrable.
At fixed \(s>0\) the maximum is at least \(s/(s+|a-w|)\).
The limit \(f_a(s)/\log s\) as \(s\downarrow0\) equals the mass of the exceptional point, counted as zero if \(a=w\).
Indeed slopes from radius one in the variable \(\log s\) are between zero and one and tend pointwise to the exceptional indicator.
By C1514 this is precisely the coefficient of \(\log s\) removed in its finite limit.
After subtracting it, the exceptional term contributes \(\log|\lambda|\) there, and the remaining integrand decreases to the ordinary logarithm in \(\phi_a\).
The resulting limit is at least \(l_a\), proving (5).

For \(\lambda\ne0\) let \(b=w+1/\lambda\).
By (1),
\[
 \int\log|1-(z-w)\lambda|\,d\mu_T(z)
          =\log|\lambda|+\ell(T-bI)
          \ge \sum_{a\in S}\theta_a\phi_a(\lambda)-c .
\]
Indeed \(\phi_a(\lambda)=\log|\lambda|+\log^\#|b-a|\), including at coincidence.
The inequality holds as well at \(\lambda=0\) since all \(\phi_a(0)=0\).
Integrate against \(\beta\), then use the companion formula and (5) to obtain (3).

For the rectangular assertion take \(A=V|A|\) and work on the initial support of \(A\).
Exactly as in [C1515](Yin_C_A1515_v1.md#choosing-the-square-corner), the square \(D(z)=B(z)V\) has full generic rank in that corner of trace \(\rho\) and its shifted sections have the same positive singular values in law as those of \(B\).
Apply (3) there.
Since \(\ell(D(T))=2\mathcal P(A)+\ell(V^*P(T)V^*V)\) with the full logarithms taken in the corner, finiteness forces both terms to be finite.
The rank upper bound of [C1512](Yin_C_A1512_v1.md#translation-and-scalar-interpolation) gives equality of the tested rank with the actual rank.
The singular comparison under compression then gives (4).

## Current assessment

[Selected decision](#decision-reviewed-weighted-centers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:31 |
| status | open |
| reason | The point convention at a zero, the simultaneous companion calculation and the section test await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted finite-point potential comparison and transfer through direct evaluations or singular triangular sections at those points. |
| argument | [Argument](#argument) | Evaluate the companion kernel after removal of the exact mass at each center, average the resulting bounds and apply the rectangular compression. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximality for evaluation ranks. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Companion identity and singular comparison for compression. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Reduced integral at each center and the limiting multiplicity. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Square test on the support and choice of an independent Haar evaluation. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and absence of atoms. |
| support | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Motivation for retaining the finite set of exceptional points. |

### Decision reviewed-weighted-centers

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:34 |
| status | proved |
| reason | I accept the proof. A common companion separates each exact root from the remaining measure. This justifies the weighted bound with the zero convention, including the square corner of a rectangular test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted finite-point potential comparison and transfer through direct evaluations or singular triangular sections at those points. |
| argument | [Argument](#argument) | Evaluate the companion kernel after removal of the exact mass at each center, average the resulting bounds and apply the rectangular compression. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximality for evaluation ranks. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Companion identity and singular comparison for compression. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Reduced integral at each center and the limiting multiplicity. |
| dependency | [C1515](Yin_C_A1515_v1.md#decision-reviewed-square-test) | Square test on the support and choice of an independent Haar evaluation. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and absence of atoms. |
| support | [C1495](Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Motivation for retaining the finite set of exceptional points. |
| review | [R1475](../audits/reviews/Yin_R_A1475_v1.md#finding) | Independent inspection of both tests, exceptional masses, the two integrations and the rectangular reduction. |
