---
author: Yin
---

# Stabilization of the constant term and the first map between kernels

The truncated nullities of a perturbed pencil can stabilize before the general singular tail estimate becomes effective.
The logarithmic constant stabilizes at the same place.
This gives a direct formula with only the first derivative when the order is exactly the excess nullity.

## Statement

### Adjacent orders

For any norm holomorphic tracial matrix curve \(L\) at zero use the notation of [C886](Yin_C_A0886_v1.md#a-finite-construction) for its divided matrices \(B_j\), projections \(p_j\), products \(G_j\) and columns \(C_{\alpha,\lambda}\).
Use \(d_j=b_j-b_{j-1}=\mathrm t(p_{j-1})\) and
\[
           c_j=P(C_{j+1/2,1})=P(B_j(0))+P(G_j p_j)
                                                  \qquad(j\ge0).
\]
Here \(P\) omits zero and the second term is zero for a zero projection.
In particular \(c_0=P(L(0))\).
For \(j\ge1\),
\[
 \begin{split}
      \lim_{\lambda\to\infty}
              (P(C_{j,\lambda})-d_j\log\lambda)&=c_{j-1},\\
      \lim_{\lambda\downarrow0}
              (P(C_{j,\lambda})-d_{j+1}\log\lambda)&=c_j .          \tag{1}
 \end{split}
\]
If \(d_j=d_{j+1}\) then for every \(\lambda>0\)
\[
                     P(C_{j,\lambda})-d_j\log\lambda
                                          =c_{j-1}=c_j.              \tag{2}
\]
All statements include values \(-\infty\).

With \(B=L(0)\), \(P_0=\pi_{\ker B}\), \(Q_0=\pi_{\ker B^*}\), \(D=Q_0 L'(0)P_0\),
\[
                   d_2=\nu(B)-\operatorname{rk}D,\qquad
                   c_1=P(B)+P(D).                                   \tag{3}
\]

### The free perturbations

For either analytic model in [C888](Yin_C_A0888_v1.md#a-finite-order-calculation), if \(d_{k+1}=\beta\) then
\[
              \lim_{z\to0}\big(P(L(z))-J\log|z|\big)=c_k .          \tag{4}
\]
For an affine pencil \(A\) of free rank \(R\) one may take \(k=R\) by [C889](Yin_C_A0889_v1.md#the-order-and-its-first-step).
The residual can thus be calculated from coefficients through that order.
If \(J=\nu(B)-\beta\), the limit is \(P(B)+P(D)\) even in the presence of a kernel jump.
In real Brownian time use \(J\log t/2\) in (4), with derivative in the analytic parameter \(z\) in (3).
In particular no estimate on positive time can make this residual finite when \(P(B)=-\infty\) in the first-order case.

## Argument

### Projecting to two orthogonal output summands

Fix \(j\ge1\).
Abbreviate \(T=B_j(0)\), \(G=G_j\), \(p=p_{j-1}\), \(q=p_j\).
Then
\[
       T(I-p)=B_{j-1}(0),\qquad G=Gp,\qquad Tq=0 .
\]
The product \(G\) is injective on \(p\), and also on \(q\), by the successive injectivity in C886.
The matrix \(T\) is injective on \(I-p\) by the first identity.

The column \(\binom T{\lambda G}\) is injective.
For its full logarithm, precomposition by \(I-e+t e\) on an input projection \(e\), \(t>0\), adds \(\mathrm t(e)\log t\).
Indeed factor the column by its polar isometry on the input, then use [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on its modulus and the multiplier, multiplying the normalized log by the input trace.
The identity holds even if the determinant vanishes.

For the first line of (1) precompose by \(I-p+\lambda^{-1}p\).
The column becomes
\[
               \binom{T(I-p)+\lambda^{-1}T p}{G}.
\]
It converges in norm to an injective column of logarithm \(c_{j-1}\) because the two blocks at the limit have complementary input supports and orthogonal outputs.
The upper limit of the logarithms is at most that value by the decreasing regularizations.
For a lower bound project the top output onto the closed range of \(T(I-p)\), keeping the bottom in the closed range of \(G\).
The new column has two diagonal blocks \(T(I-p)\) and \(G p\) with the other nonzero block allowed from \(p\) into the top range.
It is injective.
Compose on the output with the adjoints of the two diagonal polar isometries, identifying these two ranges isometrically with \(I-p\) and \(p\).
Its modulus is unchanged and the resulting square operator is upper triangular.
By the [bounded invariant-corner identity of HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) its logarithm is
\(P(B_{j-1}(0))+P(G_{j-1}p)=c_{j-1}\).
We used \(G=G_{j-1}p\).
Projection of output cannot increase the full logarithm, by comparison of the input moduli or their [singular quantiles](Yin_C_A0886_v1.md#singular-quantiles-at-a-lower-cutoff).
This proves the first limit, with zero corners interpreted by omission.

For the second line of (1) precompose by \(I-q+\lambda^{-1}q\).
The new column is
\[
                        \binom{T}{G q+\lambda G(I-q)} .
\]
The norm limit as \(\lambda\downarrow0\) is the corresponding injective column of logarithm \(c_j\).
Project the bottom output onto the closed range of \(G q\) and keep the top in the closed range of \(T\).
The two diagonal polar isometries now have initial projections \(I-q,q\) and the matrix after identification is lower triangular.
The same reasoning gives \(c_j\) as both lower bound and upper limit.

If \(\mathrm t(p)=\mathrm t(q)\), the closed range of \(T(I-p)\) is the entire closed range of \(T\), by inclusion and equality of traces.
Likewise \(G q\) and \(G\) have the same closed range.
Thus both output projections used above leave the respective columns unchanged at every \(\lambda\), proving (2).
No subtraction of two infinite logarithms occurs.

### At the first scale

A truncated solution through order one has its initial vector in \(P_0\).
On affiliated columns the equation for the next vector is solvable precisely when the initial vector lies in the kernel of \(D\) inside \(P_0\).
Indeed the range of \(B\) on affiliated columns is the full summand of \(I-Q_0\) by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
The kernel of the projection of the two-step solution module to its initial coordinate has dimension \(\nu(B)\), so \(b_2=2\nu(B)-\operatorname{rk}D\).
This gives the first identity of (3).

For fixed \(\lambda>0\) compare \(F_{\lambda h}(L(h))\) and \(F_{\lambda h}(B)\) along the positive ray.
Their difference tends to
\(\tfrac12\mathrm t\log(I+\lambda^{-2}D^*D)\) by [C832, (1)](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale).
The norm error \(O(h^2)\) in the first order approximation costs \(O(h)\) by the scalar regularized derivative bound in C886.
Subtracting the common term \(\nu(B)\log h\) **before** taking the two limits therefore gives
\[
       P(C_{1,\lambda})=P(B)+\nu(B)\log\lambda+
                        \tfrac12\mathrm t\log(I+\lambda^{-2}D^*D).
\]
If \(P(B)=-\infty\), the finite difference for fixed \(\lambda\) forces the same value on the left.
Subtract \(d_2\log\lambda\) and let \(\lambda\downarrow0\).
On the positive singular values of \(D\) the last term together with
\(\operatorname{rk}(D)\log\lambda\) integrates \(\frac12\log(s^2+\lambda^2)\), tending to \(P(D)\).
Apply (1) to obtain the second identity of (3).

### Passage to the final order

By [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) the residual in (4) is \(c_N\) for the order \(N\) there.
All \(d_j\) form a nonincreasing sequence eventually equal to \(\beta\).
Thus if \(d_{k+1}=\beta\), (2) identifies \(c_k\) and \(c_N\) by finitely many steps in either direction.
The affine assertion uses exactly the flag bound of C889.
When \(J=\nu(B)-\beta\), the sum of the nonnegative excesses beyond the first is zero.
Thus \(d_2=\beta\), and (3) applies.
The time substitution uses the single-time law of [C887](Yin_C_A0887_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-stable-constant)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:09 |
| status | open |
| reason | Check the two limits across an integer, the extended-real plateau identity and the precise order used in the residual. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General holomorphic curves, transitions between scales, first compressed derivative and stabilization for the two free perturbations. |
| argument | [Argument](#argument) | Two projected triangular columns, comparison of full logarithms and the normal limit at the first scale. |
| dependency | [C886](Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Ordered divisions, injectivity, single-scale constant and logarithmic semicontinuity by regularization. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Right multiplication of a bounded full column by a bounded unit. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Inherited trace version including zero determinants. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Truncated solutions projected to their first coordinate. |
| dependency | [C832](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) | Finite difference at the first scale with no assumed finite logarithm. |
| dependency | [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Residual at a sufficiently large half-integer and stabilization. |
| dependency | [C889](Yin_C_A0889_v1.md#the-order-and-its-first-step) | Affine stabilization by the free rank. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Substitution of Brownian time. |

### Decision reviewed-stable-constant

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:13 |
| status | proved |
| reason | After scaling the input, projections onto the two diagonal ranges give triangular lower bounds. They are exact when the two adjacent increments agree. The finite normal variation at order one then gives the first-order residual without cancelling divergent terms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | General holomorphic curves, transitions between scales, first compressed derivative and stabilization for the two free perturbations. |
| argument | [Argument](#argument) | Two projected triangular columns, comparison of full logarithms and the normal limit at the first scale. |
| dependency | [C886](Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Ordered divisions, injectivity, single-scale constant and logarithmic semicontinuity by regularization. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Right multiplication of a bounded full column by a bounded unit. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Inherited trace version including zero determinants. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Truncated solutions projected to their first coordinate. |
| dependency | [C832](Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) | Finite difference at the first scale with no assumed finite logarithm. |
| dependency | [C888](Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Residual at a sufficiently large half-integer and stabilization. |
| dependency | [C889](Yin_C_A0889_v1.md#the-order-and-its-first-step) | Affine stabilization by the free rank. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Substitution of Brownian time. |
| review | [R847](../audits/reviews/Yin_R_A0847_v1.md#finding) | Independent check of both triangular columns, all extended-real limits, the two-step kernel calculation and passage from stabilization to the order in C888. |
