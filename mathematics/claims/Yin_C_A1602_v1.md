---
author: Yin
---
# Fixed spectral quantiles controlling the displacements of the kernel equations

The estimate of [C1600](Yin_C_A1600_v1.md#an-estimate-uniform-over-actions) involves a small spectral mass bound that depends on a Gram matrix of the kernel.
Here we replace it by fixed quantiles of finite group-ring matrices on direct powers of the group.
The proof gives a common lower bound across arbitrary scalar combinations of the projected rows on every independent sublist.
For locally indicable groups the constants in the affine and full group algebra inequalities are polynomial in the coefficient height.

I developed this result for Yin on 24 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).

## Statement

### Tests on direct powers

Use \(A,P,s,n,r_e,T,E,D,L,\Delta_T\) as in [C1600](Yin_C_A1600_v1.md#statement), in particular \(s\ge1\) nonzero terms, \(n\ge1\) input coordinates, \(P\) the kernel projection, \(E\) the squared norm of the differentiated system on \(P\), \(D\) the largest displacement in a circuit and \(L\) the signed coefficient matrix.
Write \(b_X(t)\) for the trace of the spectral projection of \(|X|\) on \((0,t)\), summing traces on matrix diagonals.
Use the regular rank, meaning the trace of the range projection.
For a nonempty sublist \(J=(e_1,\ldots,e_k)\) in one row, put \(l_e=u_g e_j^*\) for \(e=(i,g,j)\), so \(r_e=l_e P\).
Over \(G^k\) form the matrices
\[
  D_k=\operatorname{stack}_{a=1}^k
     (I_n^{\otimes(a-1)}\otimes A\otimes I_n^{\otimes(k-a)}),\qquad
  W_J=\sum_{\rho\in S_k}\operatorname{sgn}(\rho)\,
              l_{e_{\rho(1)}}\otimes\cdots\otimes l_{e_{\rho(k)}},
 \qquad
  Z_J=\binom{D_k}{W_J}.
\]
Tensor factors use the separate coordinates of the direct power.
Let \(a_J=\operatorname{rk} Z_J-\operatorname{rk} D_k\).
Then \(a_J>0\) exactly on the independent sublists of the vectors \(r_e\).
These are finite tests with no new scalar parameters.

Fix \(0<d\le1\) with all positive \(a_J\ge d\).
Put
\[
                   p=\frac{d}{2s n^{s-1}} .
\]
Choose \(u,t\in(0,1]\) such that
\[
       b_{Z_J}(u)\le d/4\quad(a_J>0),\qquad b_A(t)\le p/(2s),
       \qquad \theta=\frac{u}{2s!\,s^s}.                             \tag{1}
\]
For every independent \(J\) and every unit vector \((\lambda_e)_{e\in J}\) of complex coefficients,
\[
       \tau\left(\mathbf1_{(\theta,\infty)}
               \left(\left|\sum_{e\in J}\lambda_e r_e\right|\right)\right)
                              \ge p.                                \tag{2}
\]
For all the affine actions and point assignments of C1600,
\[
      cD\le\sqrt E\le s\|A\|_1 D,\qquad
                  c=\frac{t\theta^2p}{2s}.                          \tag{3}
\]
In particular \(L\ge c^2\Delta_T/\max(1,|T|)\) in the full group algebra.

### Consequences

If the negative logarithmic integrals omitting zero for \(A\) and the indicated \(Z_J\) are at most \(M\ge0\), one may take
\[
              u=\exp(-1-4M/d),\qquad t=\exp(-1-2sM/p).
\]
Thus at fixed \(s,n,d\) the constant is at least \(\exp[-C(1+M)]\) with computable \(C\).
For locally indicable \(G\) and Gaussian integer coefficients one can take \(c=(2+\|A\|_1)^{-C'}\) in (3) with \(C'\) a computable positive integer depending only on \(m,n,s\), where \(m\) counts the output rows.

For integral matrices over torsion-free groups, a uniform lower bound in [A0006](../tasks/Yin_T_A0006_v2.md#contract) implies a uniform positive \(c\) at fixed size and bounded coefficient sum.
More precisely, if such matrices have actions and points with \(D>0\) and \(\sqrt E/D\to0\), then at least one of the following holds.

* Some torsion-free group has a nonintegral rank of an integral matrix.
* Along a subsequence one fixed integral word matrix, among the indicated tests including \(A\), has a positive amount of nonzero singular mass converging to zero on torsion-free groups.

The first alternative implies individual divergence by [C1114](Yin_C_A1114_v1.md#statement).
In the second alternative the negative logarithmic integrals are unbounded, and complex rank continuity fails by [C1398](Yin_C_A1398_v1.md#continuous-nullity-and-uniform-mass).
This implication uses the fixed quantiles, even when the individual logarithmic integrals are infinite.

## Argument

### Alternating tensors

The kernel projection of \(D_k\) is \(P^{\otimes k}\) since the separate kernel projections commute.
Write \(Y=W_J P^{\otimes k}\).
Then \(a_J=\operatorname{rk}Y\), by restricting the extra equation to the old kernel.
The squared Hilbert norm of \(Y\) is \(k!\det[\langle r_e,r_f\rangle]_{e,f\in J}\), by the tensor trace and the determinant expansion.
This proves the assertion on dependence.

For independent \(J\), complete the given coefficients to the first row of a scalar unitary.
After changing the list \(r_e\) by this unitary, let the rows be \(X_1,\ldots,X_k\), with \(X_1=\sum_{e\in J}\lambda_e r_e\).
The alternating tensor is multiplied by a unimodular determinant, and each row has operator norm at most \(\sqrt k\).
Take \(F=\mathbf1_{[0,\theta]}(|X_1|)\).
If (2) fails, \(F^{\otimes k}\) has codimension less than \(k n^{k-1}p\le d/2\) by expanding the trace of the tensor product.
Yet
\[
                  \|Y F^{\otimes k}\|
                     \le k! k^{(k-1)/2}\theta\le u/2                 \tag{4}
\]
since every summand has one factor \(X_1 F\).

The right support of \(Y\) is the complement of \(\ker Z_J\) within \(\ker D_k\), of trace \(a_J\ge d\).
Its intersection with \(F^{\otimes k}\) has trace greater than \(d/2\).
On that intersection \(Z_J\) has norm at most \(u/2\) by (4).
Since it is orthogonal to the kernel, it must meet the spectral subspace \(|Z_J|\ge u\) nontrivially by (1), a contradiction.
This proves (2).
It also gives the lower bound \(\theta\sqrt p\) for the least singular value of the map from scalar coefficients to Hilbert vectors on every such sublist.

### Keeping the norm after the low spectrum is removed

Suppose \(D>0\).
Use the normalized relation \(C\) and its centered output point in [C1600](Yin_C_A1600_v1.md#testing-a-circuit).
Every coefficient in this relation has modulus at least \(\theta\sqrt p\) by the singular value bound just proved and the argument there.
The matrix \(X=\delta(C)P\) takes values in the complex span of the at most \(s\) displacement vectors tensored with \(\ell^2(G)\).
Choose an orthonormal basis of this span, of dimension \(l\le s\), starting with the normalized displacement at the end of length \(D\).
In these coordinates \(X\) is a bounded \(l\)-by-\(n\) matrix over \(M_G\).
Its first row combines an independent sublist, since the displacement at the centered end vanishes.
The Euclidean norm of its coefficients in the list is at least \(\theta\sqrt p D\).
By (2) and the quadratic form comparison of \(X^*X\) with the square of this row in absolute value, the projection
\[
             F_0=\mathbf1_{(\lambda^2,\infty)}(XX^*),\qquad
             \lambda=\theta^2\sqrt p D
\]
has trace at least \(p\).
Here one can intersect the right spectral subspace of the row above \(\lambda\) with that of \(|X|\) at most \(\lambda\), obtaining zero, and then use polar decomposition.

In [C1600 (5)](Yin_C_A1600_v1.md#a-differentiated-relation), \(R\) is a scalar projection of trace at most \(b_A(t)\).
Compress its twisted left action to the \(l\) coordinates just chosen, obtaining a positive contraction \(K\) in \(M_l(M_G)\).
Indeed the action commutes with right translations, and each diagonal entry has trace \(\tau(R)\) by the intertwiner there evaluated at the identity.
Thus \(\tau(K)\le s b_A(t)\le p/2\).
Using that the uncompressed action is a projection gives
\[
 \begin{split}
   (s/t)^2 E &\ge\|(1-R)\cdot\delta(C)P\|_2^2
       =\tau((1-K)XX^*)\\
       &\ge\lambda^2\tau((1-K)F_0)
        \ge\lambda^2(p-\tau(K))\ge\lambda^2p/2 .
 \end{split}
\]
This proves (3), with room in the constant.
The order comparison follows as in [C1600](Yin_C_A1600_v1.md#the-signed-sum).

### Applying the quantiles

A negative logarithmic integral bounded by \(M\) gives \(b_X(e^{-v})\le M/v\) for \(v>0\).
This gives (1) at the displayed choices.
For locally indicable groups, finite powers are locally indicable by projecting a nontrivial finitely generated subgroup to a nontrivial coordinate.
Take \(d=1\) by [C1436](Yin_C_A1436_v1.md#statement) with trivial kernel.
The sizes and numbers of terms of the tests are bounded in terms of \(m,n,s\), and their coefficient sums grow at most linearly in \(1+\|A\|_1\) with computable constants.
By [C1590 (4)](Yin_C_A1590_v1.md#exact-gaps-and-uniform-transfer) with trivial kernel their negative logarithmic integrals are at most \(C_0\log(2+\|A\|_1)\) with computable \(C_0\).
In that formula use separate marked letters for the group labels and Gaussian integer coefficients as parameters.
The remaining trivial-group tests are bounded by the product of nonzero singular values, at least one by a nonzero maximal minor when the rank is positive, and the polynomial norm bound.
This yields the stated exponent.

For torsion-free groups finite powers remain torsion-free.
In the absence of the first alternative take \(d=1\).
At bounded integral coefficient sum and size only finitely many formal patterns are needed by naming the individual labels.
If (3) admits no uniform lower constant on a sequence, some fixed test has positive spectral mass at least a fixed constant in intervals \((0,\epsilon_i)\) with \(\epsilon_i\downarrow0\) along a subsequence, by applying (1) with \(t=u\).
One can restrict to the subgroup generated by the marked elements without changing the trace distribution, by decomposition into right cosets.
The positive logarithmic parts are uniformly bounded by size and operator norm.
For rectangular matrices adjoining zero rows or columns to obtain square matrices preserves both integrals omitting zero.
This proves the last implications.

## Current assessment

[Selected decision](#decision-reviewed-circuit-quantiles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:15 |
| status | open |
| reason | The tensor test and the finite compression estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantile tests on direct powers, a lower bound uniform over scalar combinations on independent sublists, polynomial constants for locally indicable groups and implications for torsion-free groups. |
| argument | [Argument](#argument) | Alternating tensors test small positive singular mass and a finite compression of the twisted low spectral projection preserves a lower bound in the differentiated equation. |
| dependency | [C1600](Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) | Circuit estimate, twisted projection and full group algebra comparison. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks for locally indicable groups. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Computable logarithmic comparison over the trivial kernel. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Individual divergence from failure of complex strong Atiyah. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Uniform small spectral mass from continuity of integral ranks. |

### Decision reviewed-circuit-quantiles

| Field | Value |
| --- | --- |
| date | 2026-12-24T07:21 |
| status | proved |
| reason | I accept the proof. A fixed spectral mass survives on every normalized row combination and a finite compression bounds the loss in the twisted output, giving polynomial dependence on height for locally indicable groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Quantile tests on direct powers, a lower bound uniform over scalar combinations on independent sublists, polynomial constants for locally indicable groups and implications for torsion-free groups. |
| argument | [Argument](#argument) | Alternating tensors test small positive singular mass and a finite compression of the twisted low spectral projection preserves a lower bound in the differentiated equation. |
| dependency | [C1600](Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) | Circuit estimate, twisted projection and full group algebra comparison. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks for locally indicable groups. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Computable logarithmic comparison over the trivial kernel. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Individual divergence from failure of complex strong Atiyah. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | Uniform small spectral mass from continuity of integral ranks. |
| review | [R1562](../audits/reviews/Yin_R_A1562_v1.md#finding) | Independent inspection of the alternating tensors, the finite compression, the constants and all applications. |
