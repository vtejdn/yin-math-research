---
author: Yin
---

# A variational principle and a common compression for free linear combinations

Fix bounded operators in a finite tracial algebra.
We compute the entire singular distribution of a centered free linear combination by a minimization in the coefficient algebra.
Maximizing the logarithm over mixtures produces two positive contractions controlling all the operators at once.
The zero regularization limit gives a capacity even when the determinant vanishes.

## Statement

### Singular law and saddle point

Let \((\mathcal M,\tau)\), \((\mathcal N,\sigma)\) be von Neumann algebras with faithful normal tracial states.
Let \(c_1,\ldots,c_d\) be standard free circular elements in \(\mathcal N\), with \(\sigma(c_i^*c_j)=\delta_{ij}\).
Use \(\phi=\tau\otimes\sigma\), \(E={\rm id}\otimes\sigma\).
Fix \(a_1,\ldots,a_d\in\mathcal M\), \(d\ge1\).
For a probability vector \(\lambda\) on this list put
\[
  D_\lambda=\sum_i\sqrt{\lambda_i}\,a_i\otimes c_i,\qquad
  \eta_\lambda(V)=\sum_i\lambda_i a_i V a_i^*,\qquad
  \eta_\lambda^*(U)=\sum_i\lambda_i a_i^* U a_i .
\]
The following assertions hold unchanged for a standard free semicircular family in place of the circular family.

Write \(\mathcal D\) for the positive boundedly invertible elements of \(\mathcal M\).
For \(U,V\in\mathcal D\) let
\[
    h(U,V)=\tau(U-I-\log U)+\tau(V-I-\log V),\qquad
    b_i(U,V)=\tau(Ua_iVa_i^*).
\]
For \(t>0\) one has
\[
 \begin{split}
  F_\lambda(t)&=\phi\log(I+tD_\lambda^*D_\lambda)\\
       &=\min_{U,V\in\mathcal D}
              \left(h(U,V)+t\sum_i\lambda_i b_i(U,V)\right),\\
  \max_\lambda F_\lambda(t)
       &=\min_{U,V\in\mathcal D}
              \left(h(U,V)+t\max_i b_i(U,V)\right).                 \tag{1}
 \end{split}
\]
The first minimum is attained uniquely at
\[
        X=E((I+t D_\lambda D_\lambda^*)^{-1}),\qquad
        Y=E((I+t D_\lambda^*D_\lambda)^{-1}).
\]
These are the unique solutions in \(\mathcal D^2\) of
\[
            X^{-1}=I+t\eta_\lambda(Y),\qquad
            Y^{-1}=I+t\eta_\lambda^*(X).                           \tag{2}
\]
For **every** maximizing \(\lambda\) the same pair attains the second minimum uniquely and
\[
        t b_i(X,Y)\le\delta,\qquad
        \delta=\tau(I-X)=\tau(I-Y)=t F_\lambda'(t)                 \tag{3}
\]
for all \(i\), with equality for each \(i\) of positive weight.
In particular there is one projection \(p\in\mathcal M\) satisfying
\[
       \tau(I-p)\le4\delta,\qquad
       \max_i\|p a_i p\|_2^2\le4\delta/t.                          \tag{4}
\]

### Determinants

For a bounded element \(T\) write \(\Delta(T)=\exp(\operatorname{tr}\log|T|)\) using its ambient state, with \(\log0=-\infty\).
Here zeros are included, unlike the omitted-zero potential.
With \(\mathrm e=\exp(1)\),
\[
 \begin{split}
  \mathrm e\,\Delta(D_\lambda)^2
    &=\inf_{V\in\mathcal D}\frac{\Delta(\eta_\lambda(V))}{\Delta(V)}
      =\inf_{U,V\in\mathcal D}
              \frac{\sum_i\lambda_i b_i(U,V)}{\Delta(U)\Delta(V)},\\
  \max_\lambda \mathrm e\,\Delta(D_\lambda)^2
    &=\inf_{U,V\in\mathcal D}
              \frac{\max_i b_i(U,V)}{\Delta(U)\Delta(V)}.           \tag{5}
 \end{split}
\]
Even with all determinants positive, all three infima in (5) can simultaneously fail to be attained, for one list and one strictly positive weight vector.
For finite complex matrices with normalized trace the first equality agrees with [MS24, Theorem 1.2](../audits/literature/MS24/Yin_U003.md#exact-statement) after taking the root of the capacity of order equal to the matrix size.

If each \(a_i\) is boundedly invertible with \(\Delta(a_i)=1\), the two rightmost infima in (5) are at least one.
For any \(t>0\) the value \(F_\lambda(t)\) is at least the value for identity coefficients.
Equality at a single \(t>0\) holds exactly when every positive-weight coefficient is unitary.

Under the same determinant hypothesis suppose the list includes the identity and all weights are positive.
Then any one of the three infima in (5) **being one and attained** is equivalent to simultaneous similarity of the list to unitaries by a boundedly invertible element in \(\mathcal M\).

## Argument

### The two resolvents

Fix \(\lambda\) and drop its subscripts.
Use the scalar noncrossing pairings of [NS06 for circulars](../audits/literature/NS06/Yin_U003.md#inspected-passages) and [for semicirculars](../audits/literature/NS06/Yin_U004.md#inspected-mathematical-input).
Every pair in a noncrossing pairing of an alternating word joins opposite parities, since the intervening length is even.
In either case a pair contributes one for equal indices and zero otherwise.
The coefficients keep their order in the first tensor factor.
Writing \(L_n=E((DD^*)^n)\), \(R_n=E((D^*D)^n)\) and pairing the first letter with the letter at \(2k+2\) gives
\[
        L_n=\sum_{k=0}^{n-1}\eta(R_k)L_{n-1-k},\qquad
        R_n=\sum_{k=0}^{n-1}\eta^*(L_k)R_{n-1-k},\qquad L_0=R_0=I .
\]
Indeed the intervening word in the first recursion starts with an adjoint, and the two matched coefficients give the two outside multipliers of \(\eta\).
This also proves equality of the singular laws by boundedness and polynomial approximation.
It uses only the alternating words, as in the [finite matrix comparison](../audits/literature/MS24/Yin_U002.md#covariance-and-hermitization).

Summing at \((-t)^n\) for small positive \(t\) gives \(X=I-t\eta(Y)X\) and \(Y=I-t\eta^*(X)Y\).
Resolvents are norm real analytic on the positive ray, so these identities persist there by scalar testing.
The contractions \(X,Y\) are bounded below by \(I/(1+t\|D\|^2)\).
This proves (2) for the displayed pair.

### The unique minimum

In the open positive cone the derivative of \(\tau\log U\) in direction \(B=B^*\) is \(\tau(U^{-1}B)\) by [C832](Yin_C_A0832_v1.md#relative-logarithms).
Consequently (2) says exactly that the first objective in (1) is stationary.
All trace pairings used to detect stationarity are faithful on self-adjoint elements.

Join any two pairs by paths
\[
             U_s=U^{1/2}\exp(sH)U^{1/2},\qquad
             V_s=V^{1/2}\exp(sK)V^{1/2}
\]
where \(H,K\) are the logarithms of the respective second endpoints conjugated by the inverse square roots of the first endpoints.
Along these paths the traced logarithms are affine by the derivative formula and cyclicity.
The sum of the two linear traces has strictly positive second derivative unless both directions are zero, by positivity of \(H^2\exp(sH)\), \(K^2\exp(sK)\) and faithfulness.
For \(B=U^{1/2}a_i V^{1/2}\) one has
\[
       b_i(U_s,V_s)
             =\langle B,\exp(s(L_H+R_K)) B\rangle_2 ,
\]
using left and right multiplication on \(L^2(\mathcal M)\).
The two multiplications commute and are self-adjoint, so the second derivative is nonnegative.
Thus a stationary point is the unique global minimum and there cannot be a second solution of (2).

Differentiate the attained value in \(t\).
The terms from the varying \(X,Y\) vanish by stationarity.
The derivative left over is
\[
       \tau(X\eta(Y))
             =t^{-1}\tau(I-X)=t^{-1}\tau(I-Y)=F'(t).
\]
Here (2) and the adjoint trace pairing give the middle equalities and differentiation under the bounded spectral integral gives the last.
At zero both functions tend to zero.
This proves the first equality of values.
These values determine the singular law, for instance by the Taylor series at zero and boundedness.

### Maximization and one projection

The attained value is concave in the weights as an infimum of affine functions, and continuous even on the boundary by the original operator formula.
Take a maximizer \(\lambda\).
Perturb it toward the \(i\)-th vertex by a fraction \(s>0\).
The difference quotient is bounded above by the affine slope at \((X,Y)\) and below by the slope evaluated at the perturbed minimizing pair.
The latter pair converges in norm to \((X,Y)\) by the two resolvent formulas.
Hence the right derivative is \(t b_i(X,Y)-\delta\), and is nonpositive.
Its weighted sum is zero, proving the equality assertion in (3).
At this pair the maximum term agrees with the weighted average.
At every pair the maximum dominates that average, whose minimizer is unique.
This proves the second minimum and its uniqueness.

Take \(p=1_{[1/2,1]}(X)\wedge1_{[1/2,1]}(Y)\).
The complement trace is at most \(4\delta\) by the union bound on the two small spectral projections.
Since \(X,Y\ge p/2\), positivity in each variable gives \(b_i(X,Y)\ge\|p a_i p\|_2^2/4\).
This proves (4).

### Removing the regularization

By monotone convergence from above \(F_\lambda(t)-\log t\) decreases to \(2\log\Delta(D_\lambda)\) as \(t\to\infty\).
In the minimum use \(U/\sqrt t,V/\sqrt t\).
After subtraction the value becomes the infimum of
\[
       -2-\tau\log U-\tau\log V+\sum_i\lambda_i b_i(U,V)
                         +t^{-1/2}\tau(U+V).                       \tag{6}
\]
Take the infimum over \(t>0\) and over the two variables in either order.
For every bounded \(B\ge0\),
\[
       \inf_{U\in\mathcal D}\{\tau(UB)-\tau\log U\}
                           =1+\tau\log B .
\]
For \(B\) invertible use stationarity at \(B^{-1}\) and convexity along the paths above.
For arbitrary \(B\) use the additional infimum over \(B+\epsilon I\), \(\epsilon>0\), and monotone convergence.
This gives the first ratio in (5).
Alternatively, for each fixed pair in (6) after removing the last term, optimize over multiplying \(U\) by a positive scalar.
If \(b=\sum_i\lambda_i b_i(U,V)>0\) this gives \(-1+\log b-\tau\log U-\tau\log V\), and if \(b=0\) it gives \(-\infty\).
This gives the second ratio.

On the compact simplex, maximum commutes with the decreasing limit of the continuous functions \(F_\lambda(n)-\log n\).
For any finite level strictly below the limit of maxima the closed superlevel sets are nested and nonempty.
Their intersection proves the assertion, including attainment by upper semicontinuity, with the identically minus infinite case immediate.
Use the second minimum of (1) and the same rescaling argument with \(\max_i b_i\).
This proves (5) completely.
For \(a_1(x)=\exp(-1/x)\) in \(L^\infty(0,1)\) with Lebesgue trace, \(d=1\), the first ratio vanishes and each two-variable ratio is strictly positive.
Here \(D\) is injective since \(\Delta(c_1)=\exp(-1/2)\) by (5) for the identity coefficient (the first ratio is then one), and \(a_1\) is injective.
This also exhibits determinant zero without a kernel.

### The equality test

For positive invertible \(W\) one has \(\tau W\ge\Delta(W)\), with equality only at scalars by strict concavity of the scalar logarithm on its spectral law.
For a bounded unit \(a\), meaning invertible in \(\mathcal M\), one has \(\tau\log(a V a^*)=2\log\Delta(a)+\tau\log V\).
Indeed the two sides have equal derivatives along the line from \(I\) to \(V\), and agree at \(I\) by polar decomposition.
Applying this twice to \(U^{1/2}a_i V a_i^*U^{1/2}\) proves \(b_i(U,V)\ge\Delta(U)\Delta(V)\) under the determinant hypothesis.
This gives the two lower bounds in (5).
In the first minimum of (1) replace \(U,V\) by the scalars \(\Delta(U),\Delta(V)\) and all \(a_i\) by the identity.
Each linear trace and the weighted mixed term can only decrease.
The scalar minimum for identity coefficients is the unrestricted minimum because (2) has a scalar solution \(X=Y=xI\), \(x+t x^2=1\), \(x>0\).
For equality at the original minimizing pair the two linear trace inequalities force scalar \(U,V\).
Equality for each positive-weight coefficient then forces \(a_i a_i^*=I\).
Conversely those unitaries give the scalar solution and the same value.

### Zero regularization and simultaneous similarity

Suppose first the one-variable infimum is one and attained at \(V\).
Then \(U=\eta_\lambda(V)^{-1}\) exists in \(\mathcal D\) since the list includes the identity with positive weight.
This pair gives one in the two-variable weighted ratio.
Attainment at one for the maximum ratio also gives one for the weighted ratio by the lower bound.
For such a pair in the weighted ratio every trace inequality for \(b_i\) is an equality.
Consequently
\[
            U^{1/2}a_i V a_i^* U^{1/2}
                          =\Delta(U)\Delta(V) I
\]
for every \(i\).
The identity coefficient gives \(V=\Delta(U)\Delta(V)U^{-1}\), hence \(a_i V a_i^*=V\) for all \(i\).
Conjugation by \(V^{-1/2}\) makes the list unitary.
Conversely a common boundedly invertible conjugator \(S\) gives these equations with \(V=(S^*S)^{-1}\).
This \(V\) and \(U=V^{-1}\) give one in every ratio.

Use the normalized trace on \(M_2(\mathbb C)\), take \(a_1=I\), \(a_2=I+e_{12}\) and equal weights.
The determinants are one.
No similarity to a unitary is possible since the powers of \(a_2\) are unbounded.
But \(V=\operatorname{diag}(r,1)\), \(U=V^{-1}\) give \(b_1=1\), \(b_2=1+1/(2r)\), with denominator one.
Let \(r\to\infty\).
All three infima equal one by (5) and the lower bounds, so none is attained.
This example covers the one-variable case left undecided by the zero-determinant example in [the first version](Yin_C_A0874_v1.md#removing-the-regularization).

## Current assessment

[Selected decision](#decision-reviewed-free-mixtures)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:01 |
| status | open |
| reason | Check the full formula and the attainment assertion for each infimum, including common bounded similarity and the unipotent example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive scales, simultaneous compression, zero determinants, unitary equality and attainment at one for centered circular or semicircular sums. |
| argument | [Argument](#argument) | Alternating pairings, convexity on positive paths, boundary derivatives on the simplex, decreasing limits, scalar rescaling and simultaneous equality. |
| dependency | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Trace derivative for bounded positive invertibles. |
| dependency | [NS06 U003](../audits/literature/NS06/Yin_U003.md#inspected-passages) | Standard circular cumulants and free mixed pairings. |
| dependency | [NS06 U004](../audits/literature/NS06/Yin_U004.md#inspected-mathematical-input) | Standard free semicircular pairings with scalar insertions. |
| support | [MS24 U002](../audits/literature/MS24/Yin_U002.md#covariance-and-hermitization) | Finite-dimensional comparison for the alternating words. |
| support | [MS24 U003](../audits/literature/MS24/Yin_U003.md#exact-statement) | Comparison with the first determinant identity in finite dimensions. |

### Decision reviewed-free-mixtures

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:04 |
| status | proved |
| reason | The two orientations of the conditional resolvent give the strictly convex minimization along positive paths. The maximizing weights control every term even at the boundary. The unipotent example and the identity coefficient settle all three attainment questions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive scales, simultaneous compression, zero determinants, unitary equality and attainment at one for centered circular or semicircular sums. |
| argument | [Argument](#argument) | Alternating pairings, convexity on positive paths, boundary derivatives on the simplex, decreasing limits, scalar rescaling and simultaneous equality. |
| dependency | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Trace derivative for bounded positive invertibles. |
| dependency | [NS06 U003](../audits/literature/NS06/Yin_U003.md#inspected-passages) | Standard circular cumulants and free mixed pairings. |
| dependency | [NS06 U004](../audits/literature/NS06/Yin_U004.md#inspected-mathematical-input) | Standard free semicircular pairings with scalar insertions. |
| support | [MS24 U002](../audits/literature/MS24/Yin_U002.md#covariance-and-hermitization) | Finite-dimensional comparison for the alternating words. |
| support | [MS24 U003](../audits/literature/MS24/Yin_U003.md#exact-statement) | Comparison with the first determinant identity in finite dimensions. |
| support | [R830](../audits/reviews/Yin_R_A0830_v1.md#finding) | The first proof supplied nonattainment only for the two-variable infima. The common bounded similarity criterion in v2 also settles the one-variable case. |
| review | [R831](../audits/reviews/Yin_R_A0831_v1.md#finding) | Independent full check of v2 including the single-variable case, simultaneous similarity, both examples and the finite-matrix normalization. |
