---
author: Yin
---

# Two ways to recover the operator of harmonic inner products

The energy of a cocycle family is a matrix of affiliated operators.
Taking the input corner in the rectangular experiment recovers this matrix at a single positive scale.
Ordinary random walk averages give it as a limit and identify the inner term through the finite-time increments.
The two recoveries preserve the relative positions of all columns.

## Statement

### A single positive scale

Use the notation of [C918](Yin_C_A0918_v1.md#the-limit-equation) with the same \(l,k\), \(c=k/l\), \(A_n\), \(W=B^*PB\) and \(x_t\).
The input partial trace is
\(\mathcal F_n=\operatorname{tr}_{kN_n}\otimes{\rm id}_{M_d(M)}\), where the trace on the first factor is normalized.
For each fixed \(t>0\),
\[
 \begin{split}
            \mathcal F_n((I+t A_n^* A_n)^{-1})&\longrightarrow
                      Y_t=(I_d+t x_t W)^{-1}\quad\text{in }L^2,\\
            x_t&=I-c\,\mathcal Z_d(I_d-Y_t),\\
            W&=(t x_t)^{-1}(Y_t^{-1}-I_d).                         \tag{1}
 \end{split}
\]
The two inversions in the last line are in the affiliated algebra, with \(x_t\) central acting on every diagonal.
Thus the input average at one scale determines the **operator** \(W\).

### The increments of ordinary walk energy

For \(p_n=p^{*n}\), \(p_0=\delta_e\), use the original row \(b\) and the representation \(u\) of [C916 v2](Yin_C_A0916_v2.md#a-family-of-cocycles).
Set
\[
  D_n=\sum_g p_n(g)b(g)^*b(g),\qquad
  A=\sum_s p(s)u_s,\qquad e_0=1_{\{1\}}(A).
\]
Here \(A\) is the self-adjoint walk operator, a contraction.
Let \(L=(\sqrt{p(s)}(u_s-I))_{s\in S}\) be the column of inner cocycles and let \(T=L^\dagger B\), so \(e_0 T=0\).
With \(R=(2(I-A))^{1/2}T\) one has the exact identities
\[
  D_n=n W+2T^*(I-A^n)T,\qquad
  D_{n+1}-D_n=W+R^* A^n R\qquad(n\ge0).                             \tag{2}
\]
Consequently
\[
 \frac{D_n}{n}\longrightarrow W,\qquad
 \frac1N\sum_{n=1}^N(D_n-n W)\longrightarrow 2T^*T
                        \quad\text{in measure}.                    \tag{3}
\]
The first approximation decreases in operator order along successive doublings of the time, and along all positive integers if \(A\ge0\).
If \(1_{\{-1\}}(A)=0\), the second convergence holds without the average.
The initial support of \(D_n\) need not tend to that of \(W\).

### A spectral measure for the increments

Write \(K\) for the weighted cocycle projection of [C916](Yin_C_A0916_v2.md#harmonic-coordinates), \(P\) for its harmonic projection and \(L=V|L|\) in polar form.
In the corner with identity \(K\), put
\[
                     J=P+V A V^* .
\]
This self-adjoint contraction has spectral projection \(P\) at \(1\), and
\[
                  D_{n+1}-D_n=B^* J^n B
\]
where \(J^0=K\).
Let \(C=D_1=B^* B\), and write \(B=U_B C^{1/2}\) in polar form.
The entire sequence \(D_n\) is equivalent to \(C\) and the following bounded positive operator-valued measure on \([-1,1]\):
\[
      \nu(E)=U_B^* 1_E(J) U_B,\qquad
      \nu([-1,1])=s(C),\qquad C^{1/2}\nu(\{1\})C^{1/2}=W.           \tag{4}
\]
Use the spectral calculus in the \(K\) corner.
In particular the row of all columns with weighted matrix \(B=K\) gives \(D_1=K\) and \(D_2-D_1=J\).
These two ordinary averages recover the harmonic projection by spectral calculus at one.

## Argument

### Taking the other partial trace

For bounded \(H\) and the cocycle \(aH\), the input moment series of [C918](Yin_C_A0918_v1.md#bounded-harmonic-columns) is \(R=I_d+z L W R\), using \(L\) there for the output series.
Thus the input resolvent in the circular model has limit \((I_d+t x_t W)^{-1}\) after expectation on the circular algebra and averaging the \(k\) input blocks.
The equality near zero extends to all \(t>0\) by the same uniform spectral bound and norm analyticity on the positive ray.

For the finite matrices before the cutoff, expand the input moment of order \(r\).
There are at most \((lk|S|^n)^{2r}\) products in this order as well, each with the same bound on the product of the coefficient norms as for the output moment.
The partial trace over the \(k\) blocks is norm contractive on the remaining \(d\)-by-\(d\) operator matrix.
The joint moment error of the coefficient matrices applies to all words of lengths up to \(2n\), including those starting with an adjoint.
Thus the error for each fixed input moment, with values in \(M_d(M)\), is at most \(\|H\|^{2r}/n\) for \(n\ge r\), as in [C917](Yin_C_A0917_v1.md#word-sums-at-increasing-sizes).
Use the compact bound in the circular model and one higher moment estimate of any required order in the finite models to pass to the resolvent by [the polynomial approximation of C918](Yin_C_A0918_v1.md#the-same-limit-for-finite-matrix-inputs).
Here the scalar probability trace is the one after \(\mathcal F_n\) followed by the normalized matrix trace and \(\tau\).
Changing to the summed trace on the fixed \(d\)-by-\(d\) algebra only multiplies its squared \(L^2\) norm by \(d\).

The cutoff, the discarded inner term and the truncation of \(H\) are the same differences of rectangular matrices as in [C918](Yin_C_A0918_v1.md#arbitrary-affiliated-columns).
Applying the resolvent difference bounds to their adjoints only changes the denominator for ranks from \(lN_n\) to \(kN_n d\).
The fixed ratio of these sizes preserves all bounds tending to zero.
The limiting input resolvents for the clipped \(H_j\) converge in \(L^2\) by bounded calculus in the commuting family of \(W\) and the central solutions \(x_{t,j}\).
For the square self-adjoint version the roles of the two off-diagonal entries are interchanged on the input side, and the same estimates apply to each.
This proves the first line of (1).
The second follows from [C918 (1)](Yin_C_A0918_v1.md#the-limit-equation).
Since \(x_t\) has full support and \(Y_t\) is the inverse of an affiliated unit, the last identity follows by inversion.

### Exact cancellation on the walk

The invariant vectors of the walk operator \(A\) at \(1\) are exactly those fixed by all \(u_s\), by the sum of squares of the differences.
Also \(L^*L=2(I-A)\) by symmetry.
It follows that \(V^*V=I-e_0\) and \(T=L^\dagger B\) has left support under \(I-e_0\).
The inner part of the weighted matrix is \(LT\).
Thus the harmonic part has values \(a(g)H\), and \(a(g)\) has expectation zero under each \(p_n\) by summing the mean-zero increments.
The relation \(a(g)^*u_g=-a(g^{-1})^*\) and symmetry of the walk give
\[
                      \sum_g p_n(g)a(g)^*(u_g-I)=0.
\]
Both cross terms vanish after inserting \(b(g)=a(g)H+(u_g-I)T\).
The expectation of \(a(g)^*a(g)\) is \(n q\) by [C916 (7)](Yin_C_A0916_v2.md#two-covariance-operators) with identity input.
For the inner part, \(\sum_g p_n(g)u_g=A^n\) and \(A\) is self-adjoint.
This proves (2) by expansion and subtraction, using finite sums in the affiliated ring.

The positive error in \(D_n/n\) is at most \(4 T^*T/n\) and goes to zero in measure, also directly by multiplying the fixed affiliated factors around the norm null family \((I-A^n)/n\).
The scalar identity \(I-A^{2n}=(I-A^n)(I+A^n)\le 2(I-A^n)\) gives the doubling assertion.
If \(A\ge0\), use \((I-A^n)/n=(I-A)(\sum_{j=0}^{n-1} A^j)/n\), a decreasing sequence by scalar calculus.
Multiplication on the two sides by \(T^*,T\) preserves the order since a positive difference remains a square.
The Cesàro means of \(A^n\) converge to \(e_0\) in \(L^2\) by bounded spectral calculus.
The powers themselves have this limit when there is no atom at \(-1\).
This gives the remaining assertion of (3) by continuity of multiplication in measure and \(e_0 T=0\).
For an example in which the supports fail to converge to the limiting support take \(G=\mathbb Z\) with the symmetric nearest neighbor walk, the regular generator \(u_1\) and \(b(g)=u_g-I\).
Here \(W=0\) but \(I-A^n\) has full support for \(n>0\), since \(A\) has Fourier symbol \(\cos\theta\) under circle Haar measure by [the group Fourier representation](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface).

### The spectral measure

The final projection of \(V\) is \(K-P\).
We have \(V^*B=|L|T=R\), since \(V^*\) kills the harmonic part.
In the \(K-P\) corner \(V A V^*\) is the transport by \(V\) of the restriction of \(A\) to \(I-e_0\), hence has no atom at one there.
The \(P\) corner of \(J\) is the identity.
Thus (2) gives the formula with \(J^n\), including \(n=0\) since \(V V^*=K-P\).
For every \(n\ge0\),
\[
        \int t^n\,d\nu(t)
               =(C^{1/2})^\dagger (D_{n+1}-D_n)(C^{1/2})^\dagger .
\]
Indeed \(B(C^{1/2})^\dagger=U_B\), so these apparently unbounded products give bounded elements.
Polynomials are uniformly dense on \([-1,1]\) and the normal functionals separate the operator values, so the moments determine (4).
Conversely insert \(C^{1/2}\) on both sides of each bounded moment and telescope from \(D_0=0\).
Since \(1_{\{1\}}(J)=P\), the formula for \(W\) follows as well.

## Current assessment

[Selected decision](#decision-reviewed-input-energy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:44 |
| status | open |
| reason | Verify the operator recovery at a fixed scale as well as an exact finite-time formula for ordinary averages and their spectral measure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affiliated cocycle rows, input partial traces at a single scale, arbitrary symmetric finite generating walks, the full sequence of increments and the universal weighted cocycle projection. |
| argument | [Argument](#argument) | Input pairing recursion, bounded matrix averages and rank changes, harmonic cancellation, monotone and Cesàro limits, and compression by the polar partial isometry on the first generator matrix. |
| dependency | [C918](Yin_C_A0918_v1.md#argument) | Input moment series, transfer and clipping estimates, the central equation and full support. |
| dependency | [C917](Yin_C_A0917_v1.md#argument) | Exact path construction, sizes and uniform approximation of mixed words in both orders. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#argument) | Harmonic quotient, weighted normalization, both covariance maps and vanishing of the first moments. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inversion on the support in the affiliated ring. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Group Fourier convention for the infinite cyclic example. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Convergence after multiplication by fixed affiliated operators. |

### Decision reviewed-input-energy

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:50 |
| status | proved |
| reason | The other partial trace keeps all input coordinates. In ordinary walk averages, symmetry cancels both cross terms and the weighted inner column transports the walk operator onto its exact complement in the cocycle space. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affiliated cocycle rows, input partial traces at a single scale, arbitrary symmetric finite generating walks, the full sequence of increments and the universal weighted cocycle projection. |
| argument | [Argument](#argument) | Input pairing recursion, bounded matrix averages and rank changes, harmonic cancellation, monotone and Cesàro limits, and compression by the polar partial isometry on the first generator matrix. |
| dependency | [C918](Yin_C_A0918_v1.md#argument) | Input moment series, transfer and clipping estimates, the central equation and full support. |
| dependency | [C917](Yin_C_A0917_v1.md#argument) | Exact path construction, sizes and uniform approximation of mixed words in both orders. |
| dependency | [C916 v2](Yin_C_A0916_v2.md#argument) | Harmonic quotient, weighted normalization, both covariance maps and vanishing of the first moments. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inversion on the support in the affiliated ring. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Group Fourier convention for the infinite cyclic example. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Convergence after multiplication by fixed affiliated operators. |
| review | [R877](../audits/reviews/Yin_R_A0877_v1.md#finding) | Full independent check of the conditional matrix limit, trace conventions, both cancellations, order and limits, inverse on the support and operator-valued measure. |
