---
author: Yin
---

# Uniform omitted logarithms for arbitrary polynomial matrices in one independent integral matrix

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) beyond the rank comparison of [C2612 v2](Yin_C_A2612_v2.md#statement).
For one variable, the estimate below covers **all** the positive singular values even with arbitrarily long generalized eigenvector chains and no restriction on the rank.
It combines the uniform finite chain estimate of [C2614](Yin_C_A2614_v1.md#statement) with the logarithmic comparison on the remaining quotient.
The separate factors are assumed to satisfy the integral determinant sign.
No determinant assumption is made on their product.

## Statement

Let \(G,H\) be discrete groups satisfying \(D(G)\) and \(D(H)\), where \(D\) means nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) of every integral square group matrix.
Use left convolution and the group traces summed on matrix diagonals.
Let \(X\in M_k(\mathbb ZG)\) and let \(P(t)\) be an \(m\)-by-\(n\) polynomial matrix over \((\mathbb Z[\mathrm i])H\) of degree at most \(d\), where \(k,m,n\ge1,\ d\ge0\).
Use \(t\) as a central variable and evaluate it at \(X\) in the independent tensor factor.
Use the full summed trace on the resulting \(mk\)-by-\(nk\) matrix over the direct product.
Write \(r=\max_{z\in\mathbb C}\operatorname{rk}P(z)\) and \(L_X=\log^+(2\|X\|)\) for the operator norm, with \(\log^+0=0\).
Then
\[
           \boxed{\quad\mathcal P(P(X))\ge -kdr L_X.\quad}              \tag{1}
\]
In particular the bound is independent of the coefficients and support of \(P\) at fixed degree and maximum rank.
It is an explicit uniform bound at fixed input sizes, degree and total absolute coefficient sum of \(X\), since that sum bounds the norm and \(r\le\min(m,n)\).

More precisely, let \(\mu_X\) be the Brown measure of mass \(k\), \(A\) its countable set of atoms, \(m_\lambda=\mu_X(\{\lambda\})\), and \(\nu\) its continuous part.
For the scalar block \(J_j(\lambda)\) with diagonal \(\lambda\) and first superdiagonal one, put
\[
             u_\lambda=\lim_{j\to\infty}
                         \big(jr-\operatorname{rk}P(J_j(\lambda))\big).
\]
The sequence is nondecreasing, and \(\sum_{\lambda\in A}u_\lambda\le dr\).
With the indicated traces one has
\[
 \mathcal P(P(X))\ \ge\
          \int\mathcal P(P(z))\,d\nu(z)
                      -L_X\sum_{\lambda\in A}(k-m_\lambda)u_\lambda,
      \qquad
          \int\mathcal P(P(z))\,d\nu(z)\ge0.                           \tag{2}
\]
In particular the sign holds if the Brown measure is supported at a single point, with no bound on the lengths of its chains.

For \(Y\in M_l(\mathbb ZH)\) let \(B\) be its set of Brown atoms with masses \(n_\lambda\), for the summed trace of mass \(l\).
Then
\[
 \begin{split}
 \mathcal P(X\otimes I_l-I_k\otimes Y)
    \ \ge -\min\left\{
       L_X\sum_{\lambda\in A\cap B}(k-m_\lambda)n_\lambda,\quad
       L_Y\sum_{\lambda\in A\cap B}(l-n_\lambda)m_\lambda
                  \right\}.                                         \tag{3}
 \end{split}
\]
This covers two independent copies even when the groups or the matrices are equal.
For the two-variable substitution of \(z-w\), the scalar rank average from C2612 v2 is strictly below the actual rank exactly when at some common atom at least one of the two operators has a strictly larger second kernel than first.
Here kernels at \(\lambda\) are those of powers of the shift by \(-\lambda I\).
I do not infer a negative logarithm from that gap.

These are restricted conclusions for the Task.
In particular arbitrary products involving several noncommuting matrices from \(G\) are not evaluations of the asserted form in general, and the separate signs cannot be presumed on arbitrary torsion-free groups.

## Argument

### Cost at a finite set of orbits

First take the coefficients of \(P\) in \(\mathbb ZH\).
Use a finite union \(\Omega\subset A\) of orbits of algebraic integers and put
\[
      F(t)=\prod_{\lambda\in\Omega}(t-\lambda),\qquad
      E=\ker F(X)^N,\qquad
      e_\lambda=\dim_G\ker (X-\lambda I)^N,\qquad
      e=\sum_{\lambda\in\Omega}e_\lambda .
\]
The choice of orbits exhausting \(A\) will be justified below.
Use \(N\ge1\), taking \(e_\lambda=0\) by convention outside \(\Omega\) in estimates involving that list.
For the empty product \(E=0\).
The increments of \(jr-\operatorname{rk}P(J_j(\lambda))\) starting from zero are exactly the \(u_{\lambda,j}\) in [C2614 (4)](Yin_C_A2614_v1.md#counting-the-degrees).
They are nonnegative, and summing them over the lengths and the atoms costs at most \(dr\), by the result there on every finite list.
This proves the assertion on \(u_\lambda\).

For each threshold polynomial \(f=f_s\) in [C2614 (3)](Yin_C_A2614_v1.md#statement), write \(v_\lambda\) for the order of its zero at \(\lambda\), zero if it does not vanish there.
Use the reference Jordan sum \(J\) and multiplicities \(p_{\lambda,j}\) of that result.
As \(E\) contains \(\ker f(X)\), the [last restriction estimate of C2614](Yin_C_A2614_v1.md#uniformity-through-every-truncation) gives
\[
             \mathcal P(f(X_E))\ge -(k-e)\deg f\, L_X .
\]
Indeed \(D(G)\) gives the full-domain sign, and \(\log^+\|f(X)\|\le\deg f\, L_X\) since all roots have modulus at most \(\|X\|\).

On \(J_j(\lambda)\) the factor from \(\lambda\) is the shift to power \(v_\lambda\).
The other factors give an upper triangular matrix with constant nonzero diagonal \(\prod_{\alpha\ne\lambda}(\lambda-\alpha)^{v_\alpha}\).
Thus the omitted logarithm of \(f(J_j(\lambda))\) equals
\[
                (j-v_\lambda)_+
                       \sum_{\alpha\ne\lambda}v_\alpha\log|\lambda-\alpha|.
\]
For \(v_\lambda<j\) use the square map from the last \(j-v_\lambda\) input positions to the first \(j-v_\lambda\) outputs.
All other columns and rows are zero.
For \(v_\lambda\ge j\) the matrix vanishes.
Using \(|\lambda-\alpha|\le2\|X\|\) and \(\sum_j j p_{\lambda,j}=e_\lambda\) yields
\[
     \mathcal P(f(J))\le L_X\sum_{\alpha\in\Omega}v_\alpha(e-e_\alpha).
\]
Integration in \(s\) uses \(\int_0^\infty v_\alpha\,ds=\sum_{j\le N}u_{\alpha,j}\le u_\alpha\).
C2614 (3) therefore gives
\[
        \mathcal P(P(X_E))\ge
                          - L_X\sum_{\alpha\in\Omega}(k-e_\alpha)u_\alpha.
                                                                         \tag{4}
\]

### Exhausting the atoms while retaining the other ranks

We detail the passage from a finite primary space to the whole tensor product.
Let \(A\) be the set of atoms of the Brown measure \(\mu_X\) of mass \(k\).
By [C2610 (1)–(3)](Yin_C_A2610_v1.md#statement), \(A\) consists of whole orbits of algebraic integers with equal masses on conjugates, and
\[
           \mu_X(\{\lambda\})=\lim_{j\to\infty}
                                   \dim_G\ker (X-\lambda I)^j .
\]
An atom is an eigenvalue, since injectivity of \(X-\lambda I\) would give injectivity of each power.
Every eigenvalue is an atom by the same equality.

Use increasing finite unions \(\Omega\) of these orbits and positive exponents \(N\) tending to infinity so that \(E=\ker F(X)^N\) for the corresponding monic squarefree products \(F\) increases with
\[
          e=\dim_G E\longrightarrow\mu_X(A).
\]
Indeed the kernel for each finite list splits by the relatively prime factors on affiliated columns, and the dimensions on any fixed finite sublist increase to its mass.
If \(A\) is empty use the empty product.
The Brown measure of \(X_E\) is precisely the sum of the kernel dimensions at these powers as masses at the corresponding points, by the invariant kernel flags as in C2610.
Write \(X'\) for the compression to \(E^\perp\), representing the quotient since \(E\) is invariant.
By [Brown additivity](../audits/literature/HS07/Yin_U002.md#invariant-corners) its measure \(\mu'\) is \(\mu_X-\mu_{X_E}\).
The remaining atomic masses are still constant on each orbit, by [C469](Yin_C_A0469_v1.md#statement) for the ranks of the finite powers.
The continuous part is unchanged.

Put
\[
             a=\operatorname{rk} P(X_E),\qquad
             b=\int\operatorname{rk}P(z)\,d\mu'(z),\qquad
             R=\operatorname{rk}P(X).
\]
By the bounded comparison [C1521 (1)](Yin_C_A1521_v1.md#statement) the quotient block has rank at least \(b\).
Apply it with normalized quotient trace and multiply back by \(k-e\), with the zero quotient omitted.
Since \(P(X)\) is upper triangular between the input and output decompositions at \(E\), \(R\ge a+b\).
Indeed the range contains the image of the first block and its projection onto the second output has dimension the rank of the quotient block.

We claim that \(a+b\to R\).
Set \(W=\operatorname{im} F(X)^N\) on affiliated columns.
Then \(W\) is invariant and \(\dim_G W=k-e\).
The codimension of \(E+W\) is
\[
     \dim_G(E\cap W)=\dim_G\ker F(X)^{2N}-\dim_G\ker F(X)^N
                          \le\mu_X(A)-e .
\]
Indeed applying \(F(X)^N\) to the kernel at \(2N\) gives the intersection with kernel \(E\).
By the universal upper bound of [C1512](Yin_C_A1512_v1.md#statement), the rank on the \(W\) inputs is at most \(r(k-e)\) since \(X|_W\) is in a separate factor.
Images on a sum have dimension at most the sum of dimensions, and the omitted domain costs at most its dimension.
Thus
\[
           R\le a+r(k-e)+n(\mu_X(A)-e).
\]
The continuous part of \(\mu'\) has mass \(k-\mu_X(A)\) and sees the maximum rank \(r\) almost everywhere by C1512.
Hence \(b\ge r(k-\mu_X(A))\), proving the claim.

### Taking the logarithmic limit last

Use the quotient notation of the preceding section.
We have
\[
           \int\mathcal P(P(z))\,d\mu'(z)
                     \ge \int\mathcal P(P(z))\,d\nu(z)\ge0.           \tag{5}
\]
Indeed [C2610 (3)](Yin_C_A2610_v1.md#statement) for integral \(X\) makes the normalized continuous part when present a conjugation-invariant probability satisfying the zero-cost tests of [C2609](Yin_C_A2609_v1.md#statement).
This gives the second inequality by C2609 (2).
For the first, each remaining orbit of algebraic integers has a nonnegative average by [C2611 (2)](Yin_C_A2611_v1.md#statement) with no continuous variables.
All positive parts are uniformly bounded on the support of \(\mu_X\), contained in the norm disk, justifying the countable sum.
These observations include the zero-measure cases.

For a bounded matrix \(Z\) and \(0<t\le1\) write
\[
                      B_t(Z)=\tfrac12\mathrm t\log(I+t^{-2}Z^*Z)
\]
with \(\mathrm t\) the applicable summed or restricted trace.
Triangular compression gives
\[
       B_t(P(X))\ge B_t(P(X_E))+B_t(P(X')) .
\]
This is [C1508 (1)](Yin_C_A1508_v1.md#statement) for the two-block flag, padding the outer rectangular matrix by zeros to a square.
The flag projection is the direct sum of copies of \(P_E\) in the \(G\) factor.
All coefficients from \(H\) commute with it.
On the first block use
\[
        B_t(P(X_E))\ge a\log(1/t)+\mathcal P(P(X_E))
\]
by integrating the scalar inequality on positive singular values only.
On the quotient, [C1521 (1)](Yin_C_A1521_v1.md#statement) gives
\[
 \begin{split}
      B_t(P(X'))&\ge\mathrm t\log^+(|P(X')|/t)\\
       &\ge\int\mathrm t\log^+(|P(z)|/t)\,d\mu'(z)\\
       &\ge b\log(1/t)+\int\mathcal P(P(z))\,d\nu(z)
 \end{split}
\]
by (5), restoring the inherited trace after normalizing the quotient.
No sign hypothesis on the compression is used.

Keep \(t\) fixed and let the lists and exponents exhaust the atoms.
Then \(a+b\to R\), and the sum in (4) converges to the corresponding sum in (2) by domination by \(k u_\lambda\).
We obtain
\[
        B_t(P(X))-R\log(1/t)
          \ge\int\mathcal P(P(z))\,d\nu(z)
                    -L_X\sum_{\lambda\in A}(k-m_\lambda)u_\lambda .
\]
On the positive singular values the adjusted left hand side integrates \(\tfrac12\log(t^2+x^2)\).
The zero singular mass contributes nothing.
Decrease \(t\) to zero by monotone convergence with a fixed upper bound.
This proves (2) even without assuming any logarithmic integrability on the product in advance.
Equation (1) follows.

### Gaussian coefficients and the tensor difference

For Gaussian integer coefficients write \(P=P_1+\mathrm iP_2\) by separating the real and imaginary parts of the coefficients.
As in [C1518](Yin_C_A1518_v1.md#argument) use the real matrix
\[
                      \widehat P=
                      \begin{pmatrix}P_1&-P_2\\P_2&P_1\end{pmatrix}.
\]
It is unitarily equivalent by constant basis changes to the direct sum of \(P\) and its coefficient conjugate.
At real \(X\) the two evaluations have identical singular laws by conjugation in the group basis.
At a scalar \(z\), the second matrix has the singular law of \(P(\bar z)\).
The maximum rank of \(\widehat P\) is \(2r\), since both polynomial matrices attain rank \(r\) simultaneously almost everywhere under Haar probability on the circle by C1512.
The block ranks at \(\lambda\) likewise add those of \(P\) at \(\lambda,\bar\lambda\), since the superdiagonal ones are real.
Hence the limiting weights for \(\widehat P\) are \(u_\lambda+u_{\bar\lambda}\).
By conjugation symmetry of \(\mu_X\) and \(\nu\), the bound on their sum and (1)–(2) divide by two to give exactly the assertions for \(P\).
Monotonicity of the original sequence for \(P\) follows directly from the shift and maximum-rank argument in C2614 (4), which uses no reality assumption for those two steps.

Finally take \(P(t)=tI_l-Y\).
The maximum rank is \(l\), by evaluation outside the norm disk.
The kernel of \(P(J_j(\lambda))\) has dimension \(\dim_H\ker(Y-\lambda I)^j\), since its successive coordinates are obtained from the first by applying \(Y-\lambda I\).
By C2610 its limit is \(n_\lambda\), extended by zero off \(B\).
Use (2) in either order to obtain (3).

For the rank comparison, write \(c_j(X,\lambda)=\dim_G\ker(X-\lambda I)^j-\dim_G\ker(X-\lambda I)^{j-1}\), and likewise for \(Y\).
Their sums over \(j\) are \(m_\lambda,n_\lambda\).
In the product of the summed traces, the scalar kernel average of \(z-w\) is \(\sum_\lambda m_\lambda n_\lambda\), whereas the actual nullity is
\(\sum_\lambda\sum_j c_j(X,\lambda)c_j(Y,\lambda)\) by [C992 (2)](Yin_C_A0992_v1.md#two-independent-tensor-factors).
The former exceeds the latter precisely when some off-diagonal product at a common atom is positive.
Each first increment at a common atom is positive and the increments are nonincreasing by the shift injections.
Thus this occurs precisely under the stated second-kernel condition.

## Current assessment

[Selected decision](#decision-reviewed-full-one-variable)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complete omitted logarithm (1), refined estimate (2), pure point consequence, tensor difference bound (3) and criterion for excess rank over the two scalar coordinates. |
| argument | [Argument](#argument) | Finite primary restriction with the exact reference block logarithm, rank exhaustion via the image, compression at fixed cutoff, scalar components of the quotient, Gaussian realification and tensor kernel comparison. |
| dependency | [C2614](Yin_C_A2614_v1.md#decision-reviewed-finite-chains) | Finite flags, ranks and threshold estimate (3), total-degree bound and restriction to a subspace containing the full kernel. |
| dependency | [C2610](Yin_C_A2610_v1.md#decision-reviewed-brown-trajectories) | Orbit masses, generalized kernel limits, conjugation symmetry and the continuous integral tests under the separate signs. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Power ranks under field embeddings at every finite truncation. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Additive decomposition of the Brown measure on an invariant subspace and its complementary compression. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Comparison of rank and positive logarithms over the quotient Brown measure. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Upper rank bound on the image and almost sure scalar ranks for atomless laws. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Sign on continuous scalar components satisfying the full tests. |
| dependency | [C2611](Yin_C_A2611_v1.md#decision-reviewed-orbit-transfer) | Orbit sign for integral scalar specializations with possible rank drop. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Regularized triangular inequality on a two-block flag. |
| support | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer realification included here. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Tensor difference nullity and the decreasing increments. |
| support | [C2612 v2](Yin_C_A2612_v2.md#decision-reviewed-rank-and-costs) | Comparison with the scalar rank threshold for the two-variable substitution. |

### Decision reviewed-full-one-variable

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:42 |
| status | proved |
| reason | I accept the proof after checking R2596. The upper rank bound on the image leaves at most the unselected atomic mass times the two dimension bounds. With the cutoff fixed this loses no logarithm, so (1) covers all positive singular values in the limit. The universal sign on a single atom and the tensor difference estimates use the sharper weighted sum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Complete omitted logarithm (1), refined estimate (2), pure point consequence, tensor difference bound (3) and criterion for excess rank over the two scalar coordinates. |
| argument | [Argument](#argument) | Finite primary restriction with the exact reference block logarithm, rank exhaustion via the image, compression at fixed cutoff, scalar components of the quotient, Gaussian realification and tensor kernel comparison. |
| dependency | [C2614](Yin_C_A2614_v1.md#decision-reviewed-finite-chains) | Finite flags, ranks and threshold estimate (3), total-degree bound and restriction to a subspace containing the full kernel. |
| dependency | [C2610](Yin_C_A2610_v1.md#decision-reviewed-brown-trajectories) | Orbit masses, generalized kernel limits, conjugation symmetry and the continuous integral tests under the separate signs. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Power ranks under field embeddings at every finite truncation. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Additive decomposition of the Brown measure on an invariant subspace and its complementary compression. |
| dependency | [C1521](Yin_C_A1521_v1.md#decision-reviewed-directional-sections) | Comparison of rank and positive logarithms over the quotient Brown measure. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Upper rank bound on the image and almost sure scalar ranks for atomless laws. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Sign on continuous scalar components satisfying the full tests. |
| dependency | [C2611](Yin_C_A2611_v1.md#decision-reviewed-orbit-transfer) | Orbit sign for integral scalar specializations with possible rank drop. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Regularized triangular inequality on a two-block flag. |
| support | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer realification included here. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Tensor difference nullity and the decreasing increments. |
| support | [C2612 v2](Yin_C_A2612_v2.md#decision-reviewed-rank-and-costs) | Comparison with the scalar rank threshold for the two-variable substitution. |
| review | [R2596](../audits/reviews/Yin_R_A2596_v1.md#finding) | Independent full review of (1)–(5), the two limits, realification and tensor difference rank and determinant assertions, under the separate signs. |
