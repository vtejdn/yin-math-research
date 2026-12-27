---
author: Yin
---

# A Gaussian correction on the existing kernel that vanishes in norm

<a id="statement"></a>
## A determinant comparison on the kernel coordinates

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [weighted realizations](Yin_C_F0827_v1.md#statement) in independent Hermitian arrays under (L-off) and (D-trunc).
Assume arbitrary couplings over sizes and use the actual Moore–Penrose convention.
Take fixed channel orders \(m,q\), output matrix size \(N=mn\), normalized channel trace at the free tuple and weight \(1/N\) per eigenvalue with algebraic multiplicity.
We prove a determinant comparison for an added Gaussian on a sublinear-dimensional subspace.
For a [qualifying reference](Yin_C_F0827_v1.md#reference), it gives almost sure Brown convergence for the [corrected realization](#application) at each fixed weight, even without the scalar series condition.
The normalized version of the correction tends to zero in operator norm.
A development agent for Yin obtained this proof on 27 December 2026 UTC.

Write \(J_k(Z)\) for the sum of the \(k\) largest \(\log^+\) singular values, appending zeros if needed and taking \(\log^+0=0\).
Use \(A_n\) of order \(N\), \(X\) of size \(N\)-by-\(qn\), and \(Y\) of size \(qn\)-by-\(N\).
The general comparison takes arbitrary matrices measurable in the data before drawing the extra Gaussian.
A reference has empirical eigenvalue probabilities tending weakly to a specified \(\mu\) of finite positive logarithmic moment, and
\[
        N^{-1}J_h((zI-A_n)^{-1})\to0\quad\text{in local area measure}
                              \qquad(h=o(n)),                          \tag{6}
\]
both on almost every path.
In the applications \(\mu\) is the Brown probability at the free tuple.
References to (1), (2) and (7) are to the [row projection formula](Yin_C_F0827_v1.md#rows), the [scalar interpolation argument](Yin_C_F0827_v1.md#transfer) and the [weighted block construction](Yin_C_F0827_v1.md#realization), respectively.

<a id="compressed"></a>
## A correction tending to zero in operator norm on the existing kernel

There is another placement of the Gaussian matrix that tests the original kernel coordinates.
It requires only one extra \(qn\)-square matrix \(G\) of independent centered circular Gaussians of second absolute moment \(1/n\), independent of the original data within each size.
Each \(n\)-square block can be written as \((W'+{\rm i}W'')/\sqrt 2\) for two fresh independent normalized GUE letters, independently between blocks.
Indeed reflected entries then have both complex covariance and pseudocovariance zero and the diagonal uses independent real normals.
These additional letters satisfy the two qualitative conditions.
Use any orthogonal projection \(\pi=UU^*\) of rank \(k=o(n)\) almost surely on the original data, with \(U\) isometric, and let \(Z=U^*GU\).
Conditionally \(Z\) has independent entries of the same kind.
Take matrices \(A_n,X,Y\) of the sizes in (7), with no Gaussian dependence.
For \(k\)-square matrices \(T,P,R\) on the original data suppose \(\|T\|\le C\), and \(P,R\) are invertible contractions with
\[
                        J_k(P^{-1})+J_k(R^{-1})=o(n)                  \tag{10}
\]
almost surely.
Use empty terms when \(k=0\).
Consider the output
\[
               B_n=A_n+XU(T+PZR)U^*Y,\qquad
               M=U^*Y(zI-A_n)^{-1}XU .
\]
Almost surely in local area measure,
\[
      \frac{\log|\det(zI-B_n)|-\log|\det(zI-A_n)|-J_k(M)}{N}
                              \longrightarrow0 .                      \tag{11}
\]
In fact up to \(k\log 2\) the last term subtracted is the log maximum of the determinant ratio for all possible replacements of the middle coefficient by contractions.
Consequently almost sure weak convergence to \(\mu\) is equivalent to convergence in product area on each disk squared of the two-level differences of \(N^{-1}(\log|\det(zI-A_n)|+J_k(M))\) to \(U_\mu(z)-U_\mu(w)\) almost surely.
Here \(U_\mu(z)=\int\log|z-y|\,d\mu(y)\).
This is the [two-level test for probability potentials](Yin_C_F0510_v1.md#centering).

If \(A_n\) is a reference satisfying (6) and
\[
                         J_k(X\pi)+J_k(\pi Y)=o(n),                    \tag{12}
\]
then \(J_k(M)/N\) tends to zero in local area by the exterior power estimate and (6).
Consequently the corrected output converges weakly almost surely at every fixed choice satisfying the hypotheses, with weak convergence of the means.
Potentials centered by subtracting their unit disk averages converge almost surely in all finite local \(L^v\), \(v\ge1\), and the disk norm errors tend to zero in every positive finite moment by bounded kernel continuity.
One may take \(P=R=I_k\), or instead
\[
             P=(I_k+U^*X^*XU)^{-1},\qquad
             R=(I_k+U^*YY^*U)^{-1}.                                 \tag{13}
\]
For (13), (10) follows from \(\log(1+x^2)\le\log 2+2\log^+x\).
The correction to \(A_n+XUTU^*Y\) has operator norm at most \(\|Z\|/4\) because \(x/(1+x^2)\le1/2\) for the singular values in each of \(XUP\) and \(RU^*Y\).
Almost surely \(\|Z\|=O(\sqrt{(k+\log n)/n})=o(1)\).
Indeed conditional on \(k\), for the two unit spheres use the [Gaussian net argument](Yin_C_F0627_v1.md#gaussian) with at most \(9^{2k}\) points each and tail \(\exp(-ns^2)\) for an individual scalar pairing at threshold \(s\).
Choosing a sufficiently large constant in the stated bound gives failure probability \(O(n^{-12})\).

<a id="argument"></a>
<a id="compressed-proof"></a>
### A translated Gaussian determinant in the compressed space

At a fixed level outside the reference spectrum the determinant ratio equals
\[
     \det(I_k-M(T+PZR))=\det(B_0+B_1Z),\qquad
            B_0=I_k-RMT R^{-1},\qquad B_1=-RMP ,
\]
by the rectangular determinant identity and conjugation by \(R\).
For \(M=V\Sigma W^*\) in singular bases,
\[
      \max_{\|D\|\le1}|\det(I_k-MD)|=\prod_{j=1}^k(1+\Sigma_{jj})
\]
by singular comparison, with equality at \(D=-WV^*\).
At \(Z_*=P^{-1}(D-T)R^{-1}\) for this choice of \(D\), the determinant therefore has modulus at least \(\exp(J_k(M))\).
In particular \(S=(B_0B_0^*+B_1B_1^*)^{1/2}\) is invertible.
The row matrix \(S^{-1}[B_0\ B_1]\) has orthonormal rows, so applying its top exterior power to \(\binom{I_k}{Z_*}\) gives
\[
  \log\det S\ge J_k(M)-\tfrac12\log\det(I_k+Z_*^*Z_*)
           \ge J_k(M)-\tfrac{k}{2}\log 2-J_k(Z_*).
\]
Here \(J_k(Z_*)\le J_k(P^{-1})+J_k(R^{-1})+k\log(1+C)\).
For the opposite bound on the actual log ratio use \(s_i^\downarrow(M(T+PZR))\le (C+\|Z\|)s_i^\downarrow(M)\).
Thus it is at most \(J_k(M)+k\log(1+C+\|Z\|)\).

It remains to lower bound the random determinant after removing \(S\).
In singular bases write \(S^{-1}B_1=V_1 D_1 W_1^*\), where \(D_1\) is nonnegative diagonal and at most \(I_k\).
Since the row Gram matrices of the two normalized blocks sum to \(I_k\), we have \(S^{-1}B_0=V_1(I_k-D_1^2)^{1/2}W_0^*\) for a unitary \(W_0\), extending the orthonormal system even when some row norms vanish.
By unitary invariance the remaining modulus has the law of
\[
                    |\det((I_k-D_1^2)^{1/2}+D_1 Z)|.
\]
For \(1\le k\le n\), fix \(C_0\) large so that \(\|Z\|>C_0\) has probability at most \(e^{-n}\), by the same net bound.
Choose \(\delta>0\) small with \(\sqrt{1-\delta^2}-\delta C_0\ge1/2\).
Order the \(d\) indices of \(D_1\) exceeding \(\delta\) first.
Reveal only the other rows of \(Z\) and require their rectangular norm at most \(C_0\), with failure at most \(e^{-n}\).
The corresponding \(k-d\) rows of the displayed matrix have all row singular values at least \(1/2\), so their volume is at least \(2^{-(k-d)}\).
Project the remaining rows onto the orthogonal complement of this span, using orthonormal coordinates there, and divide each by its diagonal entry of \(D_1\).
Restoring these factors multiplies the projected volume by at least \(\delta^d\).
The resulting \(d\)-square matrix \(W'\) has independent translated circular Gaussian entries of variance \(1/n\) conditional on the revealed rows.

For fixed \(0<\alpha<1\) we have
\[
              \mathbb E|\det W'|^{-\alpha}
                   \le C_\alpha^d(n^d/d!)^{\alpha/2} .
\]
Indeed in successive row orthogonalization any translation can only decrease the negative moment of the residual length.
For a standard circular vector \(g\) in dimension \(j\) and a fixed vector \(v\), completing squares gives
\[
  \mathbb E e^{-s\|g+v\|^2}=(1+s)^{-j}
                            e^{-s\|v\|^2/(1+s)}\le(1+s)^{-j}.
\]
Integration against \(s^{\alpha/2-1}/\Gamma(\alpha/2)\) proves the comparison.
The [centered square Gaussian computation](Yin_C_F0627_v1.md#gaussian) now applies to each conditional residual, with the scale \(n^{-1/2}\) restored.
This includes the empty determinant.
Multiplying row volumes and applying Markov's inequality, the normalized block with \(S\) removed has log modulus at least
\[
                     -C'(k\log(e n/k)+\log n)
\]
except with probability \(O(n^{-12})\), since \(d\log(e n/d)\le k\log(e n/k)\), with zero used for \(d=0\).
All bounds are uniform in the deterministic matrices at the fixed level.
Combining with the bounds on \(\det S\) and the upper ratio, (10) gives (11) after integrating on each disk.
Indeed Fubini and Markov at bad area \(n^{-2}\) give summable failure probabilities, excluding the finitely many spectral points at each size and using the comparison on the events \(k\le n\).
Thus the bad area tends to zero and the other errors divided by \(N\) vanish on almost every path by (10), \(k=o(n)\) and the Gaussian norm bound.

<a id="application"></a>
### Application to the original row metric

In (1) use \(A_n=F_1\), \(X=CQ^\dagger E\), \(Y=B\) and the actual projection \(\pi=UU^*\) on the \(a\) retained columns, now \(k=a\).
It is a fixed nested expression since, with \(\pi_L=I-QQ^\dagger\) and \(\Theta=\pi_L E(I-\pi_L)\), one has \(\pi=\Theta\Theta^\dagger\) by the compression identity preceding (1).
The free projection vanishes.
Choose \(T=(t-1)(I+(t-1)\Lambda)^{-1}\), of norm at most \(|t-1|/\min(t,1)\) for fixed \(t>0\).
The hypotheses on the reference following (6) give exactly (12).
For those references the fixed nested expression
\[
 F_t+X\pi(I+\pi X^*X\pi)^{-1}G(I+\pi YY^*\pi)^{-1}\pi Y
\]
therefore has the desired limit at every fixed positive weight, without (2), and differs from \(F_t\) by a matrix tending to zero in norm.
The formula is (13) on the retained space.

For (7) one can instead take \(T=uI_k,\ P=R=I_k\).
The resulting \(A_n+uX\pi Y+X\pi G\pi Y\) has the same limit under (6), (12) and the reference weak limit.
The correction tends to zero in norm whenever \(\|X\pi\|\) and \(\|\pi Y\|\) are bounded eventually.
For affine \(L_0,X,Y\) and an affine reference this is again a single affine realization.
To add the correction use the extra direct summand
\[
  \begin{pmatrix}
      L_0&I&0&0\\0&L_0^*&0&0\\0&-G&L_0&I\\0&0&0&L_0^*
  \end{pmatrix},\qquad
   \operatorname{col}(Y,0,0,0),\qquad [\,0\ \ 0\ \ 0\ \ -X\,].
\]
The two equations \(L_0r+v=b,\ L_0^*v=0\) are consistent and force \(v=\pi b\).
The next pair uses \(Gv\) as right side and forces the final component to be \(\pi G\pi b\).
Every solution gives the same output, and the triangular free denominator is injective.
These additions supply specific regularized realizations.
Norm convergence of the correction alone does not transfer their Brown limits to the unmodified nonnormal outputs.

## Current assessment

[Selected decision](#decision-compressed-gaussian-reviewed)

## Assessment history

### Decision compressed-gaussian-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:19 |
| status | open |
| reason | The translated Gaussian comparison, normalization and both applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Compressed Gaussian](#statement) | A two-level criterion and norm-vanishing corrections on the existing kernel at each fixed weight. |
| argument | [Conditional estimate](#argument) | Gaussian determinant after translation, logarithmic losses and area transfer. |
| support | [Applications](#application) | Formula in the row metric and a realization of the projected correction. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized singular evaluations. |
| dependency | [weighted realizations](Yin_C_F0827_v1.md#statement) | Independent input laws, convention and normalization. |
| dependency | [qualifying reference](Yin_C_F0827_v1.md#reference) | Reference weak limit and resolvent estimates. |
| dependency | [row projection formula](Yin_C_F0827_v1.md#rows) | Active part of the row compression and formula (1). |
| support | [scalar interpolation argument](Yin_C_F0827_v1.md#transfer) | Scope of the earlier series condition. |
| dependency | [weighted block construction](Yin_C_F0827_v1.md#realization) | Projection on the left kernel and formula (7). |
| dependency | [two-level test for probability potentials](Yin_C_F0510_v1.md#centering) | Passage to and from weak convergence and centered norms. |
| dependency | [centered square Gaussian computation](Yin_C_F0627_v1.md#gaussian) | Norm estimate and negative moments by row orthogonalization. |

### Decision compressed-gaussian-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:25 |
| status | proved |
| reason | The independent review verifies the normalized determinant estimate and its applications to the two row metrics with their respective hypotheses. The norm conclusion alone does not determine the unmodified spectrum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Compressed Gaussian](#statement) | A two-level criterion and norm-vanishing corrections on the existing kernel at each fixed weight. |
| argument | [Conditional estimate](#argument) | Gaussian determinant after translation, logarithmic losses and area transfer. |
| support | [Applications](#application) | Formula in the row metric and a realization of the projected correction. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized singular evaluations. |
| dependency | [weighted realizations](Yin_C_F0827_v1.md#statement) | Independent input laws, convention and normalization. |
| dependency | [qualifying reference](Yin_C_F0827_v1.md#reference) | Reference weak limit and resolvent estimates. |
| dependency | [row projection formula](Yin_C_F0827_v1.md#rows) | Active part of the row compression and formula (1). |
| support | [scalar interpolation argument](Yin_C_F0827_v1.md#transfer) | Scope of the earlier series condition. |
| dependency | [weighted block construction](Yin_C_F0827_v1.md#realization) | Projection on the left kernel and formula (7). |
| dependency | [two-level test for probability potentials](Yin_C_F0510_v1.md#centering) | Passage to and from weak convergence and centered norms. |
| dependency | [centered square Gaussian computation](Yin_C_F0627_v1.md#gaussian) | Norm estimate and negative moments by row orthogonalization. |
| review | [Independent review](../audits/reviews/Yin_R_F0834_v1.md#finding) | Independent review of the translated Gaussian determinant estimate and the two compressed corrections. |
