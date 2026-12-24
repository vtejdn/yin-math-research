---
author: Yin
---
# The exact logarithmic cost of replacing a point by a tensor variable

A scalar potential bound for a single operator determines the best universal cost of substituting it into matrix polynomials over an independent coefficient algebra.
The coefficients need not commute.
The estimate covers the largest singular values up to the rank at the chosen point.
It reaches the omitted-zero determinant when the rank there is maximal.

I obtained the comparison on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses a companion matrix and the joint scalar substitution of [C1511](Yin_C_A1511_v1.md#statement).

## Statement

Let \((M,\tau)\), \((N,\sigma)\) be von Neumann algebras with faithful normal tracial states, and use the tensor product with product trace.
Use traces summed over matrix diagonals and inherited on corners.
Write \(L\) for the corresponding logarithmic ring of affiliated operators with integrable positive logarithm of the absolute value.
For a square matrix \(B\) write \(\ell(B)\) for its full logarithm, counting the kernel.
For any rectangular matrix \(B\) over \(L\) let \(J_B(h)\) be the integral of the logarithm over the largest \(h\) units of singular mass, with a proportional cut at a tied value.
Thus \(J_B(0)=0\), \(J_B(h)=-\infty\) beyond the rank within the input trace, and \(J_B(\operatorname{rk}B)=\mathcal P(B)\) is the omitted-zero integral.

Let \(T\in L\) in the second factor and \(w\in\mathbb C\).
Set
\[
 c_w(T)=\sup_{\lambda\in\mathbb C}
                      -\ell(I-\lambda(T-wI))
        =\sup_{b\ne w}\big(\log|b-w|-\ell(T-bI)\big)\vee 0 .         \tag{1}
\]
Suppose \(c_w(T)<\infty\).
For a polynomial \(P(z)\) of degree at most \(d\) with rectangular matrix coefficients over \(L\) in the first factor, let \(h=\operatorname{rk}P(w)\).
Then
\[
                J_{P(T)}(h)\ge \mathcal P(P(w))-d h\, c_w(T).         \tag{2}
\]
If \(h\) is the maximum scalar rank and \(\mathcal P(P(w))>-\infty\), then \(P(T)\) has rank \(h\), so the left side in (2) is its omitted-zero integral.
The constant \(c_w(T)\) is optimal over all these tests, even using only scalar affine polynomials of value one at \(w\).
If it is infinite, no finite constant works.

### Companion formula

For a square polynomial \(B(z)\) on a corner of trace \(h>0\), of degree at most \(d\ge1\) and with \(\ell(B(w))>-\infty\), form the companion \(C\) in the argument below.
Its Brown measure \(\beta\) with inherited trace has mass \(dh\).
For any \(T\) in the logarithmic ring of the independent factor, without assuming (1) finite,
\[
 \begin{split}
 \ell(B(T))&=\ell(B(w))+
          \iint\log|1-(z-w)\lambda|\,d\mu_T(z)\,d\beta(\lambda)\\
            &=\int\ell(B(z))\,d\mu_T(z).                            \tag{3}
 \end{split}
\]
Here \(\mu_T\) is Brown probability, and either equality permits negative infinity.

## Argument

### Factoring at one regular point

Equation (1) follows by factoring out \(-\lambda\) when \(\lambda\ne0\) and using the value zero for the logarithm at \(\lambda=0\).
For (3) write
\[
       B(w)^{-1}B(w+v)=I+\sum_{j=1}^d A_j v^j.
\]
The inverse belongs to the corner logarithmic ring by [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Take \(C\) with first block row \((-A_1,\ldots,-A_d)\), identity blocks on the subdiagonal and all other entries zero.
In \(I-Cv\), elimination of the lower right unit triangular block leaves \(I+\sum_j A_j v^j\) in the first position.
This holds both for scalar \(v\) and for \(v=T-wI\) repeated on the diagonal, since it commutes with the coefficients.
The elimination, including the inverse of the finite unit triangular block, is over the logarithmic ring.
Thus
\[
                   \ell(B(T))=\ell(B(w))+\ell(I-C(T-wI)).
\]
For \(d=1\) this is the direct factorization.
Under the normalized trace on the companion corner the pair \(C,T\) has product joint Brown law since the coordinate projections are in separate tensor positions by [C1510](Yin_C_A1510_v1.md#statement) and uniqueness of the single-operator projections.
Apply [C1511 (3)](Yin_C_A1511_v1.md#statement) to the scalar polynomial \(1-\lambda(z-w)\) and restore the factor \(dh\) for the inherited trace.
Its positive logarithm is integrable by the two marginal bounds, so one may integrate first in either variable.
Using the same factorization for scalar \(z-w\) gives (3).
Integration first in \(z\) and the definition of \(c_w(T)\) give
\[
                        \ell(B(T))\ge \ell(B(w))-dh\,c_w(T)          \tag{4}
\]
when the cost is finite.

### Compression to the tested rank

If \(h=0\) or \(\mathcal P(P(w))=-\infty\), (2) is immediate.
If \(d=0\), the two evaluations coincide.
Otherwise let \(P(w)=V|P(w)|\) be its polar decomposition and \(e=V^*V\).
Take
\[
                            B(z)=V^*P(z)e
\]
on \(e\) with trace \(h\).
Then \(\ell_e(B(w))=\mathcal P(P(w))\).
For a left or right contraction, multiplication cannot increase the upper singular tails at positive thresholds.
Indeed split at the threshold before multiplying, obtaining a low part with norm at most that threshold and a remainder of rank at most the initial tail mass.
The tail comparison of [C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm) gives the claim, also for rectangular maps by padding with zeros.
Thus the decreasing singular values on the first \(h\) units for \(P(T)\) dominate those for its compression.
This convention agrees with [C524](Yin_C_A0524_v1.md#statement), extended by the same spectral calculus to affiliated matrices.
Consequently \(J_{P(T)}(h)\ge\ell_e(B(T))\), and (4) proves (2).

If the right side is finite then the rank is at least \(h\).
The universal rank upper bound of [C1512](Yin_C_A1512_v1.md#translation-and-scalar-interpolation) applies without any diffuseness condition on \(T\), giving equality for a point of maximal rank.
When \(h=0\) is maximal, the polynomial is identically zero by scalar interpolation.
Finally the polynomials \(1-\lambda(z-w)\) with \(\lambda\ne0\) have full rank at \(w\).
Equation (2) for these polynomials bounds their full logarithms from below, forcing every nonnegative admissible constant to be at least (1).
The same test rules out any finite constant when the supremum is infinite.

## Current assessment

[Selected decision](#decision-reviewed-tensor-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:22 |
| status | open |
| reason | The companion formula and the extension to singular rectangular inputs await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal universal cost of a nonnormal tensor substitution, the companion identity and comparison through any tested rank. |
| argument | [Argument](#argument) | Linearize the polynomial at a regular point and integrate on the product Brown law, then compress a rectangular polynomial using its polar isometry at the chosen point. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint probability on tensor copies. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Brown law after a scalar polynomial in two commuting logarithmic operators. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-initial) | Universal upper bound for evaluation rank. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Rank and norm comparisons for singular laws. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse criterion and multiplicativity. |
| support | [C524](Yin_C_A0524_v1.md#statement) | Initial integral and omitted-zero convention. |

### Decision reviewed-tensor-cost

| Field | Value |
| --- | --- |
| date | 2026-12-24T00:25 |
| status | proved |
| reason | I accept the proof. The companion sees the scalar cost through the product Brown law and the polar compression retains precisely the tested singular mass. C1512 supplies the separately checked upper bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal universal cost of a nonnormal tensor substitution, the companion identity and comparison through any tested rank. |
| argument | [Argument](#argument) | Linearize the polynomial at a regular point and integrate on the product Brown law, then compress a rectangular polynomial using its polar isometry at the chosen point. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint probability on tensor copies. |
| dependency | [C1511](Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Brown law after a scalar polynomial in two commuting logarithmic operators. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Universal upper bound for evaluation rank. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Rank and norm comparisons for singular laws. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverse criterion and multiplicativity. |
| support | [C524](Yin_C_A0524_v1.md#statement) | Initial integral and omitted-zero convention. |
| review | [R1472](../audits/reviews/Yin_R_A1472_v1.md#finding) | Independent review of the full statement, both integrals, compression, optimality and use of the rank bound. |
