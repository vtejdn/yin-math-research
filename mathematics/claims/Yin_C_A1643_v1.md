---
author: Yin
---
# Inverse moments of the columns selected by a determinantal process

For a bounded operator \(T\) choose columns with the determinantal kernel \(T^*T(1+T^*T)^{-1}\).
The Gram inverse on the chosen columns, extended by zero, has mean bounded by \((1+T^*T)^{-1}\) in the sense of forms.
The inequality persists for all exterior powers on finite sets of coordinates.
For a stationary operator on any countable group there is equality for the mean on the support of \(T^*T\).
In particular the squared inverse singular values are integrable on the sampled input, even for an injective \(T\) with divergent logarithm.

I obtained this result on 24 December 2026 UTC for Yin under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
For a finite positive definite matrix the mean inverse formula appears in [Mutný, Dereziński and Krause, Theorem 1](../audits/literature/MDK20/readme.md#yin) and [Fanuel, Schreurs and Suykens, Theorem 1](../audits/literature/FSS21/readme.md#yin).
[Remark 1 of the first paper](../audits/literature/MDK20/readme.md#unaudited-discovery-overview) states the finite semidefinite inequality in degree one.
I prove the finite identities by determinant expansion and use the [trace dimension of the selected input](Yin_C_A1633_v1.md#finite-scale) to obtain equality on the support after passing to infinite sets.

## Statement

### Inverse forms

Let \(T\) be a bounded operator from \(\ell^2(I)\) to a Hilbert space, with \(I\) countable.
Set \(A=T^*T\), \(K=A(1+A)^{-1}\), and take a [determinantal sample](Yin_C_A1631_v1.md#finite-probabilities) with kernel \(K\).
Write \(E\) both for the random subset and its coordinate projection.
On \(\ell^2(I)\) define the extended nonnegative quadratic form
\[
         q_E(x)=\sup_{\substack{w\text{ finitely supported}\\Ew=w}}
                   \{2\operatorname{Re}\langle x,w\rangle-\|Tw\|^2\}.
\]
For every \(x\) this is the inverse form of \(EAE\) on \(Ex\), with \(EAE\) viewed on \(E\).
It is finite almost surely for each fixed \(x\), and simultaneously on all finitely supported vectors.
Write \(Z[C]\) for its finite matrix on a fixed finite coordinate set \(C\).

There is a bounded positive operator \(M\) with
\[
      \mathbb E q_E(x)=\langle Mx,x\rangle,\qquad
                   0\le M\le 1-K .
\]
For all \(C\) and \(1\le j\le |C|\),
\[
       \boxed{\quad \mathbb E\,\bigwedge\nolimits^j Z[C]
                  \ \le\ \bigwedge\nolimits^j((1-K)[C,C]).\quad}    \tag{1}
\]
The exterior matrix has entries the corresponding minors in an ordered orthonormal coordinate basis.
If \(Q_E\) projects onto the closure of the range of \(TE\), then
\[
                      \mathbb E Q_E=T M T^*
                         \le T(1-K)T^*.                             \tag{2}
\]
Operator expectations here are weak, with (2) interpreted by the indicated forms.

### Stationary equality and the small singular values

Now take \(T\) uniformly bounded and covariant between \(n\) input and \(m\) output types on a countable group, given in the stationary background of [C1638](Yin_C_A1638_v1.md#statement).
Interpret all the preceding expectations conditionally on the background.
Put \(P=\operatorname{supp} A\), \(r=\mathrm t(P)\), \(d=\mathrm t(K)\) with \(\mathrm t\) the expected summed root trace.
Then almost surely
\[
             (1-K-M)P=0,\qquad
             \mathbb E[Q_E\mid\text{background}]
                              =T(1-K)T^*.                            \tag{3}
\]
The operator \(TE\) is injective on \(E\) and
\[
 \begin{split}
          r-d\ \le\ \mathrm t_E((EAE)^{-1})&\le n-d,\\
           \mathrm t\big(T^*(1-Q_E)T\big)&=d .                        \tag{4}
 \end{split}
\]
Here \(\mathrm t_E\) uses the restricted trace on \(E\), without renormalizing it.
For injective \(T\) the first line is equality on both sides and \(M=1-K\).

In particular for the column selection \(E_{d(x)}\) of [C1642](Yin_C_A1642_v1.md#statement) at any finite \(x\), with \(d(x)=\mathrm t(e^x A(1+e^x A)^{-1})\), one has
\[
 \begin{split}
   \mathrm t\mathbf1_{(0,s]}(|T E_{d(x)}|)
                        &\le (n-d(x))e^x s^2,\\
    \mathrm t\big(T^*(1-Q_{E_{d(x)}})T\big)&= e^{-x}d(x).            \tag{5}
 \end{split}
\]
The count bound holds for \(s>0\).
One may use a zero selection for \(T=0\).
Applying the result to the adjoint gives the row version.

## Argument

### Finite identity and inequality

Start on a finite set with a positive matrix \(B\), allowing singularity.
The determinantal law with kernel \(B(1+B)^{-1}\) assigns exactly
\[
                      \frac{\det B[S,S]}{\det(1+B)}
\]
to \(S\).
Indeed multiply the pattern matrix of [C1631](Yin_C_A1631_v1.md#finite-probabilities) on the left by \(1+B\) and expand along the complementary identity columns.
The matrix \(B[S,S]\) is positive definite almost surely on \(S\).
Write \(Z_S\) for its inverse extended by zero.

For positive definite \(B\) and any matrix of variables \(U\) we have the polynomial identity
\[
 \begin{split}
      \mathbb E\det(1+Z_S U)
        &=\frac{\sum_S\det(B[S,S]+U[S,S])}{\det(1+B)}\\
        &=\det(1+(1+B)^{-1}U).
 \end{split}
\]
The first equality expands off \(S\) and factors out its determinant.
The second is the principal minor expansion of \(\det(1+B+U)\).
In \(\det(1+Z_SU)\), the coefficient of a monomial
\(U_{a_1b_1}\cdots U_{a_jb_j}\) with each list strictly increasing is \(\det Z_S[b,a]\), using \(a,b\) for those lists.
Indeed choose the columns \(b\) in the determinant expansion and then the indicated terms of the products.
Thus the expected exterior matrix of \(Z_S\) is the exterior matrix of \((1+B)^{-1}\) in every degree.

If \(B\) is singular, apply the equality to \(B+\epsilon\,1\).
Retaining just the sets with \(\det B[S,S]>0\) gives an operator upper bound on the partial expectation by the full expectation since every exterior power of a positive operator is positive.
Now let \(\epsilon\) decrease to zero in this finite sum.
This proves the finite inequality.

### Finite observations of the countable sample

Let \(F\) be a finite subset of \(I\), and let \(F^c=I\setminus F\).
The sample restricted to \(F\) has kernel \(K[F,F]\), whose associated matrix in the finite calculation is
\[
 \begin{split}
             B_F&=(1-K[F,F])^{-1}-1\\
                &=A[F,F]-A[F,F^c](1+A[F^c,F^c])^{-1}A[F^c,F].
 \end{split}
\]
This follows by compressing \((1+A)^{-1}=1-K\) and eliminating \(F^c\).
In particular \(0\le B_F\le A[F,F]\).
For \(S=E\cap F\), both \(B_F[S,S]\) and \(A[S,S]\) are invertible on \(S\) almost surely, simultaneously for all finite \(F\).
Denote by \(Z_F\) the inverse of the latter extended by zero.
Then \(Z_F\) is at most the corresponding inverse for \(B_F\).
Exterior powers preserve this order, as seen by telescoping the tensor powers of positive ordered matrices and compressing to alternating tensors.
For \(C\subseteq F\) the finite inequality and compression therefore give
\[
     \mathbb E\,\bigwedge\nolimits^j (Z_F[C,C])
                       \le\bigwedge\nolimits^j((1-K)[C,C]).
\]

By completing the square, \(\langle Z_F x,x\rangle\) is the supremum in the definition of \(q_E\) with the additional restriction that \(w\) be supported in \(F\).
Hence the forms increase along any exhaustion to \(q_E\).
The same supremum is obtained using all \(w\) in the range of \(E\) by norm density.
Adding \(\epsilon\|w\|^2\) to the quadratic penalty, completing the square and letting \(\epsilon\downarrow0\) identifies the result with the spectral integral of the reciprocal of \(EAE\) on \(Ex\), allowing infinity at zero.

For \(j=1\) the finite bound holds on all vectors by using \(C=F\) and restricting the test vector to \(F\) on the right.
The right side on that vector converges to \(\langle(1-K)x,x\rangle\).
Thus the expected forms increase to a bounded positive form, defining \(M\).
On each finite coordinate set all diagonals have finite limits almost surely.
Positivity and polarization give the finite matrix limit there.
Exterior powers on that set then increase in operator order to those of the limit by continuity.
Monotone convergence of their quadratic forms gives (1).
Testing \(q_E\) on \(T^*u\) gives the squared norm of \(Q_Eu\) by completing the square in \(Tw\) and using the closure of its range.
This proves (2).

### Equality on the support

All previous arguments apply conditionally, with versions given by the finite pattern probabilities and monotone limits.
In particular \(M\) is measurable and covariant, since the form argument uses no preferred exhaustion in the result.
For each coordinate the inverse form being finite implies the projection of that coordinate onto the kernel of \(EAE\) in \(E\) vanishes.
Countability gives injectivity of \(TE\) on \(E\).
Thus \(\mathrm t(Q_E)=\mathrm t(E)=\mathrm t(K)=d\), by polar decomposition and the one-site probabilities.
By cyclicity \(\mathrm t(T(1-K)T^*)=\mathrm t(A(1+A)^{-1})=d\).
Consequently the difference of the two sides of (2) is positive with trace zero and vanishes.
Indeed all its expected root diagonals vanish and hence every diagonal vanishes almost surely by stationarity.
This proves the second identity of (3).
It gives \(T(1-K-M)T^*=0\), so the positive square root of \(1-K-M\) kills the range of \(T^*\), giving the first identity.

The expected trace of the sampled inverse in (4) equals \(\mathrm t(M)\) by monotone integration at the roots.
The lower bound uses (3) on \(P\), where the trace of \(1-K\) is \(r-d\).
The upper bound uses \(M\le1-K\) on the whole space.
For the other identity use (3) and
\[
             T^*(1-T(1-K)T^*)T=A-A(1+A)^{-1}A=K.
\]
Finally apply (4) to \(e^{x/2}T\) whose sampled columns have the indicated law by [C1633](Yin_C_A1633_v1.md#finite-scale).
The inverse Gram trace on this selection is at most \(n-d(x)\), so the count through \(e^{x/2}s\) for that scaled operator is at most \((n-d(x))e^x s^2\).
Its range projection is unchanged by scaling.
This proves (5).

## Current assessment

[Selected decision](#decision-reviewed-inverse-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:35 |
| status | open |
| reason | The finite and countable exterior estimates, equality on the support and trace consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mean inverse form and exterior inequalities, identity on the support in the stationary case, expected range projection, and quadratic singular estimates on the selected input or output. |
| argument | [Argument](#argument) | Expand a finite determinant polynomial, compare the effective finite matrices with principal compressions and recover equality on the support by the trace of the range projection. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite probabilities, restrictions and construction on countable sets. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | The column kernel at finite scale. |
| dependency | [C1642](Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Increasing selections with the designated marginal laws. |
| support | [Mutný, Dereziński and Krause](../audits/literature/MDK20/readme.md#yin) | Attribution of the finite positive definite mean formula. |
| support | [Fanuel, Schreurs and Suykens](../audits/literature/FSS21/readme.md#yin) | Corresponding finite identity for kernel sampling. |

### Decision reviewed-inverse-moments

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:39 |
| status | proved |
| reason | I accept the proof after independent inspection of the exterior powers, finite and increasing inverse forms, support equality and scaling. I added the attribution of the finite inequality in degree one without changing the argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mean inverse form and exterior inequalities, identity on the support in the stationary case, expected range projection, and quadratic singular estimates on the selected input or output. |
| argument | [Argument](#argument) | Expand a finite determinant polynomial, compare the effective finite matrices with principal compressions and recover equality on the support by the trace of the range projection. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite probabilities, restrictions and construction on countable sets. |
| dependency | [C1633](Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | The column kernel at finite scale. |
| dependency | [C1642](Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Increasing selections with the designated marginal laws. |
| support | [Mutný, Dereziński and Krause](../audits/literature/MDK20/readme.md#yin) | Attribution of the finite positive definite mean formula. |
| support | [Fanuel, Schreurs and Suykens](../audits/literature/FSS21/readme.md#yin) | Corresponding finite identity for kernel sampling. |
| review | [R1603](../audits/reviews/Yin_R_A1603_v1.md#finding) | Independent inspection of all inverse comparisons, the trace equalities, finite scale bounds and both source interfaces. |
