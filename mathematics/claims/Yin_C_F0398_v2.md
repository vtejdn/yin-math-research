---
author: Yin
---

# Large diagonal entries and the scalar offset of a planar Wigner potential

<a id="statement"></a>
## Two ways to allow unbounded diagonals

Use the [complex linear combination](Yin_C_F0398_v1.md#statement)
\(X=\sum_j c_j W_j^{(n)}\), \(\sum_j|c_j|^2=1\), with free value \(x=\sum_j c_j s_j\) and (L-off) on all active colors.
Write \(D_i=X_{ii}\) for the combined normalized diagonal.
Replace the diagonal log condition there by almost-sure truncated negligibility
\[
                   n^{-1}\sum_i\min(1,|D_i|^2)\longrightarrow0            \tag{1}
\]
and **either** of the following almost-sure conditions.

* For each large \(n\) there are a unit complex number \(\omega\) and a set \(J\) of at most \(b\log n\) sites such that
\[
                      \sum_{i\notin J}|\Im(\omega D_i)|^2=O(n).            \tag{2}
\]
Here \(b\ge0\) is fixed.
In particular diagonal entries on a single line through zero can have arbitrary size.
* The truncated positive log satisfies
\[
                    n^{-1}\sum_i \min(\log^+|D_i|,\log n)\to0.             \tag{3}
\]
This permits arbitrary complex values on \(o(n/\log n)\) sites, with zeros elsewhere.

Set \(b=0\) when using (3), and
\[
       c_n=\frac1n\sum_i\log^+|D_i|,\qquad
       U_n(z)=n^{-1}\log|\det(X-zI)|,\qquad U(z)=\tau\log|x-z|.
\]
Under the [two edge alternatives](Yin_C_F0398_v1.md#smoothing), almost surely under each coupling meeting the hypotheses,
\[
        \mu_X\Longrightarrow\mu_x^{\rm Br},\qquad
                 U_n-c_n\longrightarrow U \quad\text{in every }
                      L^p_{\rm loc}(\mathbb C),\quad 1\le p<\infty.       \tag{4}
\]
In particular the mean measures converge weakly.
Ordinary local potential convergence on a sample in this event is equivalent to \(c_n\to0\), already on testing one disk of positive radius in \(L^1\).
The same equivalence holds in probability under these hypotheses, with \(c_n\to0\) in probability.

In the [independent array model](../tasks/Yin_T_F0013_v2.md#input-model) the expectation condition (D-trunc) on each active color implies (1) under **every** coupling.
Indeed apply bounded-difference concentration to the individual averages of the truncated squares, and use the triangle inequality with fixed coefficients.
Thus if only one active color has an unrestricted diagonal and every other active diagonal is zero, just (D-trunc) on that color suffices for the diagonal hypothesis of (4).
Other active diagonals with bounded average raw second moments are allowed as well.
Their total normalized squared diagonal divided by \(n\) need not be eventually bounded, but after discarding \(O(\log n)\) sites it is, by the truncation below.

<a id="residual"></a>
## What remains true for atomic edges

Without the extra edge conditions, put \(h=\lceil(200+8b)\log n\rceil\).
For \(M=X-zI\) with increasing singular values \(s_i(z)\), the bound
\[
       \lim_{L\to\infty}\limsup_n n^{-1}
             \int_{D_R}\sum_{i>h}(\log^-s_i(z)-L)^+\,d^2 z=0              \tag{5}
\]
still holds almost surely for every finite \(R\).
On that event after a further null-set exclusion, (4) is equivalent to
\[
            n^{-1}\int_{D_R}\sum_{i=1}^{h}\log^-s_i(z)\,d^2z\to0
                        \quad\text{for every finite }R.                 \tag{6}
\]
Here (4) includes the assertion about the scalar offset.
There is no assertion that the weak limit alone implies (6).

<a id="proof"></a>
## Cancelling the positive logs of the largest diagonal entries

We give some sample bounds valid under (1) without (2) or (3).
Let \(A=X-\operatorname{diag}D\).
With probability one eventually \(\|A\|\le n^2\) by its Frobenius second moment.
Also the decreasing singular values of \(A\) have bounded normalized \(1/2\)-power sum by the [input estimate](Yin_C_F0393_v1.md#paths).
In particular their largest \(\rho n\) contribute vanishingly little to the normalized sum of \(\log(1+s)\) as \(\rho\downarrow0\).
This holds uniformly with \(A-zI\) in place of \(A\) on each disk \(D_R\).

For arbitrary square matrices \(B,E\) of order \(n\) write
\(H_k(B)=\sum_{i\le k}\log^+ s_i^\downarrow(B)\), with decreasing order.
Then
\[
         |H_k(B+E)-H_k(B)|
           \le k\log2+\sum_{i\le k}\log(1+s_i^\downarrow(E)).             \tag{7}
\]
To see this, compress on the left and right by the two isometries of the top \(k\) singular values of \(B+E\).
Use \(F(Y)=\tfrac12\log\det(I+Y^*Y)\) on the resulting square matrices.
This majorizes \(H_k(Y)\) with excess at most \(k\log 2\).
For a rank-one change \(ab^*\) the change of \(F\) has modulus at most \(\log(1+\|a\|\|b\|)\).
Indeed use the selfadjoint dilation at \(i\), where the inverse norm is at most one and the perturbation has rank at most two, and use the determinant ratio in both directions.
Sum over the singular expansion of the compressed \(E\), whose singular values are dominated by those before compression.
This proves one direction and interchanging the two original matrices gives the other.

By (1), for every fixed \(\rho>0\) all the positive diagonal logs are eventually among the top \(\lfloor\rho n\rfloor\).
Hence
\[
       \lim_{\rho\downarrow0}\limsup_n\sup_{z\in D_R}
                    \left|n^{-1}H_{\lfloor\rho n\rfloor}(M)-c_n\right|=0. \tag{8}
\]
For almost every \(z\) simultaneously almost surely the empirical singular laws converge to that of \(x-z\), by the [zero-diagonal comparison](Yin_C_F0397_v1.md#weak), (1) and Fubini.
For the remainder of the singular list after removing \(\lfloor\rho n\rfloor\) entries, use a fixed upper clip \(K>\max(1,\|x\|+R)\).
For each such \(z\) eventually all values beyond those removed are below \(K\).
Their positive log sum divided by \(n\) differs from the fully clipped positive log average by at most \(\rho\log K\).
The remainder is bounded above uniformly on the disk for each fixed \(\rho\), since the next singular value is bounded by the sum of singular values at indices of order \(\rho n\) of \(A-zI\) and \(\operatorname{diag}D\).
Thus (8) and bounded convergence give
\[
          n^{-1}H_n(M)-c_n\longrightarrow\tau\log^+|x-z|
                                    \quad\text{in disk }L^1.            \tag{9}
\]

We also need a coarse bound for \(L_M=\sum_i\log^-s_i(M)\).
The eigenvalues of \(\operatorname{diag}D+tA\), \(0\le t\le1\), all lie in the union of disks of radius \(n^2\) centered at the \(D_i\), by the inverse bound for a diagonal matrix.
Each connected component keeps its initial number of eigenvalues by continuity of the roots with multiplicities.
We can match the final eigenvalues to the diagonal entries with displacement at most \(2n^3\) by the diameter bound.
Therefore the positive log sum of the eigenvalue moduli of \(M\) differs from \(nc_n\) by \(O_R(n\log n)\), using
\(|\log^+|v|-\log^+|w||\le\log(1+|v-w|)\).
The scalar negative logarithms of the eigenvalue distances have uniformly bounded disk \(L^2\) norms.
Taking \(k=n\) in (7) now gives
\[
                       \|L_M/n\|_{L^2(D_R)}=O_R(\log n).                 \tag{10}
\]
In particular a polynomially small area can be discarded even for arbitrarily large diagonals.

<a id="compression"></a>
## Integrated losses on the small compression

The [common exceptional sets](Yin_C_F0398_v1.md#spread) use the diagonal only through \(\#\{i:|D_i|>1\}=o(n)\), supplied by (1).
For each small \(\vartheta>0\), set \(m=\lfloor\vartheta n\rfloor\) and take the [subspace \(U\)](Yin_C_F0398_v1.md#compression) of dimension at most \(6m\).
The large singular cutoff exists by (1) and the bounded normalized \(1/2\)-power sum for \(A\), using the sum inequality.
Consequently both the compression alternative and the [principal deletion count](Yin_C_F0398_v1.md#deletion) hold as proved there, with the same exponent \(\alpha\) independent of \(\vartheta\).
In particular at sufficiently large dyadic \(\ell\le n^2\) and \(k=k_M(\ell)\ge\lceil20\log n\rceil\), either
\[
                 k\le C_R n e^{-\ell/C_R}
                  \qquad\text{or}\qquad k\le4k_{M_U}(\alpha\ell) .         \tag{11}
\]
The exceptional area over all these levels is at most \(n^{-3}\) eventually almost surely.
Indeed the expected area is at most \(C_R(\log n)e^{-10\lfloor10\log n\rfloor}\) by the list count there, so Markov and summability suffice.
By (10) one may also discard \(\{L_M>n^2\}\) at negligible normalized integral cost, since its area is \(O_R((\log n)^2/n^2)\).

We show that in (11) one can use a matrix \(Y\) on \(U\), independent of \(z\), for which
\[
 \begin{split}
       k_{M_U}(\alpha\ell)&\le k_{Y-zI_U}(\alpha\ell)+(20+b)\log n,\\
       \lim_{\vartheta\downarrow0}\limsup_n\frac1n
                      \int_{D_R} L_{Y-zI_U}\,d^2 z&=0 .                  \tag{12}
 \end{split}
\]
As usual it suffices to take a fixed countable sequence of \(\vartheta\)'s.
This is the step where we use either (2) or (3).

### Perpendicular component of bounded squared sum

For (2), truncate the off-diagonal part by erasing both orientations of an edge if
\(Z_{ij}=|A_{ij}|^2+|A_{ji}|^2>n/\log n\).
The independent edge weights have total expectation \(n-1\).
The expected number of erasures is at most \(\log n\), so the probability of more than \(10\log n\) erasures is summable by the Bernoulli exponential bound \((e/10)^{10\log n}\).
The remaining squared sum is \(O(n)\) almost surely eventually.
Indeed for independent weights truncated at \(T=n/\log n\), the exponential moment of their sum divided by \(T\) is at most \(\exp((e-1)n/T)\) by convexity, giving summable probability above \(10n\).
This last argument and the erasure count also apply to a list of nonnegative independent diagonal weights with bounded total expectation, using the same \(T\).
In particular the combined diagonal of any group of colors satisfying the average raw second-moment condition can be treated this way.

Also erase the diagonal on \(J\) in (2).
Let \(Y\) be the compression of the resulting matrix to \(U\).
The total rank change is at most \((20+b)\log n\) and
\(\|\Im(\omega Y)\|_{\rm HS}=O(\sqrt n)\), where \(\Im B=(B-B^*)/(2i)\).
The rank inequality proves the first part of (12).
In a unitary Schur basis of \(Y\), the Hilbert--Schmidt norm of the strict upper part is at most \(\sqrt2\|\Im(\omega Y)\|_{\rm HS}\), by reading its entries in the two triangles of the imaginary part.
The shift \(zI_U\) leaves this part unchanged.
Therefore
\[
       L_{Y-zI_U}\le \sum_{i\le\dim U}\log^-|\lambda_i(Y)-z|
                            +O(\sqrt{n\dim U}).                         \tag{13}
\]
Indeed the sum of the positive singular logs differs from the positive log sum on the Schur diagonal by at most that error.
One can use (7)'s rank-one perturbation estimate on the full space with the additional \(\dim U\log2\) error, which is absorbed since \(\dim U\le n\).
The sum of the singular values of the strict upper part is bounded by \(\sqrt{\dim U}\) times its Hilbert--Schmidt norm.
Factoring the determinant gives (13).
Integration proves the second part of (12).

### Arbitrary directions with a truncated log bound

For (3), use \(Y=X_U\).
The coordinate space of all sites with \(|D_i|>1\) lies in \(U\).
In the orthogonal splitting of \(U\) by these sites write \(Y=D'+E\), where \(D'\) has exactly these diagonal entries and zero on the remaining summand.
Here \(\|E\|\le n^2+1\) and the normalized top singular log sums of \(E-zI_U\), divided by \(n\), are negligible as \(\vartheta\downarrow0\), by the \(1/2\)-power estimate for \(A\), the bounded leftover diagonal and compression.
Use the connected-component argument preceding (10) to match the eigenvalues of \(Y\) to entries \(d_i'\) of \(D'\) within \(4n^3\).
For \(|d_i'|>n^5\), \(\log^+|\lambda_i(Y)-z|\ge\log^+|d_i'|-O_R(n^{-2})\).
For the other entries the total positive log of \(D'\) is \(o(n)\) by (3).
Applying (7) to \(D'\) and \(E-zI_U\), then factoring the determinant, proves the integrated bound in (12), since the sum of scalar negative log integrals is \(O_R(\dim U)\).

<a id="return"></a>
## Returning to the original law

The [dyadic summation](Yin_C_F0398_v1.md#integral) applied to (11) and (12) proves (5).
Indeed for each retained level
\[
       (k_M(\ell)-h)^+\le C_R n e^{-\ell/C_R}
                                    +4 k_{Y-zI_U}(\alpha\ell)
\]
because \(h\) absorbs the logarithmic rank errors.
The preceding discarded integrals are negligible by (10).
The exponent in (12) stays fixed as \(\vartheta\downarrow0\).

Combining (5) with (9), the same fixed-clipping and subtraction argument as in the [residual test](Yin_C_F0398_v1.md#integral) gives equivalence of (6) and \(U_n-c_n\to U\) in local \(L^1\).
The Laplacian is unchanged by \(c_n\), so the latter assertion implies weak convergence.
On this weak event the [centered kernel result](Yin_C_F0393_v1.md#kernel) gives
\[
        U_n-\ell(\mu_X)\longrightarrow U-\ell(\mu_x^{\rm Br}),\qquad
          \ell(\nu)=\int\log^+|y|\,d\nu(y),
\]
in all finite local \(L^p\).
Subtracting on one disk yields \(\ell(\mu_X)-c_n\to\ell(\mu_x^{\rm Br})\) and hence (4).
The assertions on ordinary potentials follow by subtraction also in probability.

Finally, under the indicated edge hypotheses, the [one-edge determinant tests](Yin_C_F0398_v1.md#derivatives) give
\(\log^-s_1\le C+7\log n+2\log(1/\delta_n)\)
outside an area of order at most \(n^{-2}\) almost surely eventually.
The expected failure area for the derivative tests is \(O_R(n^{-4})\), and the diagonal disks add only \(O(n^{-5})\).
Use Markov and summability.
By (10) the discarded integral is negligible.
The bound times \(h/n\) tends to zero by the stipulated rate of \(\delta_n\), proving (6).

## Current assessment

[Selected decision](#decision-diagonal-reviewed)

## Assessment history

### Decision diagonal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:26 |
| status | open |
| reason | The positive log comparison isolates the exact scalar offset. Two estimates for the small compression allow large diagonals. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Diagonal conditions](#statement) | Weak convergence, shifted potentials and exact criterion under the edge conditions. |
| support | [Atomic inputs](#residual) | Upper part of the profile and the remaining criterion without the edge conditions. |
| argument | [Positive logarithms](#proof) | Complete proof including order statistics, disk bounds and the diagonal scalar. |
| support | [Small compression](#compression) | Rank trimming, Schur triangular part and the alternative truncated logarithm. |
| support | [Planar conclusion](#return) | Trimming errors, Laplacian, scalar criterion and derivative tests. |
| dependency | [Independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence and the expectation version of diagonal negligibility. |
| dependency | [Edge conditions](Yin_C_F0398_v1.md#smoothing) | Coordinate representations and their rate. |
| dependency | [Exceptional sites](Yin_C_F0398_v1.md#spread) | Diagonal use only on the retained sites. |
| dependency | [Compression](Yin_C_F0398_v1.md#compression) | Dimension, singular cutoff and exponent. |
| dependency | [Deletion](Yin_C_F0398_v1.md#deletion) | Principal count and quantitative exceptional area. |
| dependency | [Integral](Yin_C_F0398_v1.md#integral) | Dyadic bound and fixed-clipping comparison. |
| dependency | [Derivatives](Yin_C_F0398_v1.md#derivatives) | Single-edge derivative estimate, independent of the diagonal magnitude. |
| dependency | [Input paths](Yin_C_F0393_v1.md#paths) | Positive half moment on the zero-diagonal part. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | Weak convergence gives centered potentials in all finite local norms. |
| dependency | [Singular comparison](Yin_C_F0397_v1.md#weak) | Zero-diagonal weak singular convergence. |

### Decision diagonal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T13:31 |
| status | proved |
| reason | The comparison of the top singular logs isolates the diagonal scalar. Independent inspection confirms the Schur triangular estimate, the alternative truncated log argument and the precise remaining condition without edge regularity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Diagonal conditions](#statement) | Weak convergence, shifted potentials and exact criterion under the edge conditions. |
| support | [Atomic inputs](#residual) | Upper part of the profile and the remaining criterion without the edge conditions. |
| argument | [Positive logarithms](#proof) | Complete proof including order statistics, disk bounds and the diagonal scalar. |
| support | [Small compression](#compression) | Rank trimming, Schur triangular part and the alternative truncated logarithm. |
| support | [Planar conclusion](#return) | Trimming errors, Laplacian, scalar criterion and derivative tests. |
| dependency | [Independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence and the expectation version of diagonal negligibility. |
| dependency | [Edge conditions](Yin_C_F0398_v1.md#smoothing) | Coordinate representations and their rate. |
| dependency | [Exceptional sites](Yin_C_F0398_v1.md#spread) | Diagonal use only on the retained sites. |
| dependency | [Compression](Yin_C_F0398_v1.md#compression) | Dimension, singular cutoff and exponent. |
| dependency | [Deletion](Yin_C_F0398_v1.md#deletion) | Principal count and quantitative exceptional area. |
| dependency | [Integral](Yin_C_F0398_v1.md#integral) | Dyadic bound and fixed-clipping comparison. |
| dependency | [Derivatives](Yin_C_F0398_v1.md#derivatives) | Single-edge derivative estimate, independent of the diagonal magnitude. |
| dependency | [Input paths](Yin_C_F0393_v1.md#paths) | Positive half moment on the zero-diagonal part. |
| dependency | [Kernel](Yin_C_F0393_v1.md#kernel) | Weak convergence gives centered potentials in all finite local norms. |
| dependency | [Singular comparison](Yin_C_F0397_v1.md#weak) | Zero-diagonal weak singular convergence. |
| review | [Independent review](../audits/reviews/Yin_R_F0402_v2.md#finding) | Entire proof, both regimes for diagonal entries and the edge-dependent and conditional conclusions. |
