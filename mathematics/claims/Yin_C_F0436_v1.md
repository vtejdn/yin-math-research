---
author: Yin
---

# The almost-sure planar singular tail starting at index two for a Wigner sum

<a id="statement"></a>
## A single remaining singular value

Use the [complex affine model and diagonal condition](Yin_C_F0433_v1.md#statement).
Thus for fixed complex \(c_\beta\), \(\sum_\beta |c_\beta|^2=1\), the active normalized Hermitian arrays have independent entries on and above the diagonal, are independent across colors, have centered strict upper entries of second absolute moment \(1/n\), and satisfy (L-off) and (D-trunc).
Use any coupling across sizes with
\[
       X=\sum_\beta c_\beta W_\beta,\qquad
       e_n=\frac1n\sum_i\min(\log^+|X_{ii}|,\log n)\longrightarrow0
                                             \quad\text{almost surely}. \tag{1}
\]
Write \(M=X-zI\), \(d_n=n^{-1}\sum_i\log^+|X_{ii}|\), and use increasing singular values.
Use disks \(D_R\) centered at zero, \(0<R<\infty\).

On one event of probability one for each such coupling, for all \(R\) and all \(1\le p<\infty\),
\[
    \lim_{L\to\infty}\limsup_{n\to\infty}
    \left\|\frac1n\sum_{i=2}^n(\log^-s_i(M)-L)^+\right\|_{L^p(D_R)}=0.    \tag{2}
\]
In particular the sum of the full negative logs from index two through any \(o(n)\) initial segment, divided by \(n\), tends to zero in these spaces.
Let \(x=\sum c_\beta s_\beta\) for free standard semicirculars.
On this event
\[
       \frac1n\log|\det M|-d_n
               +\frac1n\log^-s_1(M)\longrightarrow
                  \tau\log|x-z|
                    \quad\text{in every finite }L^p_{\rm loc}.          \tag{3}
\]
All statements of convergence are up to planar null sets in the functions.
This reduces the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) with the indicated offset to the first singular value.
It does not control that value.

<a id="bounds"></a>
## Full and ordinary logarithms

Fix an integer \(R\ge1\), using larger disks when needed.
For a square matrix \(Y\) write
\[
         L_Y=\sum_i\log^-s_i(Y),\quad P_Y=\sum_i\log^+s_i(Y),
           \qquad k_Y(t)=\#\{i:s_i(Y)\le e^{-t}\}.
\]
For subspaces \(U\subset\mathbb C^n\) fixed in \(z\), use the compression \(M_U=X_U-zI_U\).
Almost surely, eventually the zero-diagonal part of \(X\) has norm at most \(n^2\) and bounded normalized sum of singular half-powers.
The number of sites with \(|X_{ii}|>1\) is \(o(n)\).
By the [compression and full-size bounds](Yin_C_F0433_v1.md#compression), along these paths
\[
 \begin{split}
     &\lim_{a\downarrow0}\limsup_n
       \sup_{U}\int_{D_{R+4}} L_{M_U}/n\,d^2z=0,\\
     &\sup_n\|L_M/n\|_{L^p(D_{R+4})}<\infty,\qquad
                      P_M/n-d_n\le C_R\quad (z\in D_{R+4}),             \tag{4}
 \end{split}
\]
where the supremum over \(U\) is over dimension at most \(a n\) and inclusion of all axes with \(|X_{ii}|>1\).
Constants in path estimates may depend on the path.
For the second line, the positive singular log estimate is uniform, and factoring the determinant gives the bound for \(L_M/n\) by the positive eigenvalue log lower bound and the uniform disk \(L^p\) norm of each negative eigenvalue log, as in the [fixed-index proof](Yin_C_F0433_v1.md#disk).
Also \((\log|\det M|)/n-d_n\) has bounded norms of these orders.

Use a small fixed \(0<\eta<10^{-3}\) and the [local Schur estimate](Yin_C_F0435_v1.md#statement) on \(D_{R+3}\), with deterministic list given below.
Its uniform conclusions hold eventually almost surely.
Use \(T,O,N,B,S,F_j\) and \(b,H,w,\gamma,h\) of that estimate.
Then \(S^{-1}\) is the ordinary principal part of \(M^{-1}\) off the finite spectra, so
\[
                   \log^-s_i(S)\le\log^-s_i(M)\quad(1\le i\le N).
                                                                         \tag{5}
\]

The integrated difference \(n^{-1}(L_M-L_S)\) on \(D_R\) has limsup tending to zero as \(\eta\downarrow0\).
In fact
\[
        0\le L_M-L_S=P_M-P_S-\log|\det B| .
\]
Padding \(S\) by zeros gives a change of rank at most \(3|T|\) from \(M\), by deleting the rows and columns and subtracting the Schur correction.
Thus \(P_M-P_S\) is at most the sum of the largest \(3|T|\) positive singular logs of \(M\).
By the [positive-log perturbation inequality (7)](Yin_C_F0398_v2.md#proof), this is at most \(n d_n\) plus an error whose normalized limsup tends to zero uniformly on \(D_R\) as \(\eta\downarrow0\).
Use the inequality on the diagonal and the rest, whose normalized sum of half-powers is bounded on that disk.
By the positive eigenvalue log lower bound in the compression argument for (4), applied on \(T\), one has
\[
          \log|\det B|\ge n d_n-5n e_n-O_R(1/n)
                                -\sum_{\lambda}\log^-|\lambda-z|,
\]
using eigenvalues of \(X_{T,T}\) with multiplicities.
The normalized integral of this last sum is \(O_R(\eta)\).
This proves the comparison, including the empty-set case.

<a id="mesh"></a>
## Controlling exterior products on a predetermined mesh

For \(0\le j\le H+1\), \(f_j=F_j/n\) extends to a subharmonic function on the plane by the polynomial minor representation and submean for the logarithm of an operator norm.
The latter follows by testing a maximizing pair of unit vectors at the center of a disk.
These minors form a submatrix, up to compatible row and column signs, of \(\bigwedge^{n-j} M\).
Thus \(f_j\le P_M/n-d_n\), and
\[
                     f_0=\frac1n\log|\det M|-d_n,\qquad
              f_j-f_{j-1}=-\frac1n\log s_j(S).
\]
For the stated indices \(s_j(S)\) are uniformly bounded above eventually on \(D_{R+4}\) outside the finite exceptions.
Indeed \(S\) differs by rank at most \(|T|\) from \(M_{O,O}\), whose diagonal is bounded and whose off-diagonal singular half-powers have bounded normalized sum by compression.
A sufficiently large constant therefore bounds all but \(n/4\) of the latter square's singular values.
The rank inequality proves the assertion.
Consequently \(f_j\ge f_0-C_R(H+1)/n\) almost everywhere and the functions have uniformly bounded disk \(L^1\) norms on \(D_{R+4}\).

Put \(r=b^{-300}\).
Take centers \(y\) on the square grid of step \(r/8\) within distance \(r\) of \(D_R\).
For each center use a disk \(D\) of radius \(r\), and its double \(2D\).
The \(D_{1/4}\) cover \(D_R\) and the doubles have bounded overlap.
For the average \(m_{j,D}\) of \(f_j\) over \(2D\),
\[
              \sum_D \int_{2D}|f_j-m_{j,D}|\,d^2z
                                     \le C_R r^{1/4}.                   \tag{6}
\]
Indeed smooth \(f_j\) by a fixed smooth nonnegative radial kernel of integral one rescaled to radius \(u=r^{1/4}\).
Submean gives a nonnegative difference of the smoothed function minus \(f_j\).
Its integral over \(D_{R+2}\) is \(O_R(u)\) by majorizing with the integral against a fixed smooth cutoff supported in \(D_{R+3}\) and moving the smoothing onto that cutoff.
The derivative of the smoothed function on \(D_{R+2}\) is bounded by \(C_R u^{-3}\) by the local \(L^1\) estimate.
Bound the integral of each deviation from the average by twice the integral of the absolute smoothing error plus the area times \(C_R r u^{-3}\).
This yields (6).

Discard disks for which any one of these mean absolute deviations on \(2D\) exceeds \(b^{-32}\).
Their total area is \(O_R((H+2)b^{32}r^{1/4})=o(1)\).
On a remaining disk, submean on a radius \(r\) disk at each point of \(D\) gives for every \(j\)
\[
       f_j\le m_{j,D}+4b^{-32}\quad\text{on }D .
\]
Also, except on relative area at most \(400 b^{-2}\) in \(D\) for each one \(j\),
\[
                         |n f_j-n m_{j,D}|\le w/100 .                    \tag{7}
\]
The latter bound alone need only be used for three neighboring indices when checking the local hypotheses.
To compare all indices at the target point, further discard from \(D_{1/4}\) points violating
\[
                         |n f_j-n m_{j,D}|\le n/b^{20}
                                              \quad(0\le j\le H+1).     \tag{8}
\]
The total area so lost is \(O_R((H+2)b^{-12})=o(1)\).
Additionally discard points with \(|f_0|>b\) or \(L_M/n>b\), of area tending to zero by (4).

<a id="levels"></a>
## The deterministic list and the gap

Use all the mesh disks and all integers \(2\le j\le H\).
For each, use the real lattice \(v\in (w/4)\mathbb Z,\ |v|\le n b^2\) and all levels
\[
                     t=2^a n/b^2\le n b^2,\qquad a=0,1,2,\ldots .
\]
This list has size bounded by a fixed power of \(b\), hence at most \(n^2\) eventually.
Its construction uses no random inputs.
It is the list used in the local Schur estimate.

Consider one retained point \(z\in D_{1/4}\) and a listed level with \(k=k_S(2t)\ge2\).
Then \(k\le b^3/2\), by (4)'s retained bound \(L_M\le n b\) and (5).
The losses \(\ell_i=-\log s_i(S)\) satisfy \(\ell_k\ge 2t\), while \(\ell_{H+1}< t\) by the same total bound.
For some \(k\le j\le H\),
\[
                            \ell_j\ge t,\qquad \ell_j-\ell_{j+1}\ge 2h .
\]
Indeed stop at the first loss below \(t\) after \(k\) and sum the intervening differences.
The total exceeds \(t\) and \(2H h=o(t)\).

Choose a listed \(v\) within \(w/8\) of \(n m_{j,D}\), possible by the bound on \(f_0\), (8) and the upper and lower bounds on \(f_j\).
Then \(F_j\le v+w\) on \(D\).
By (8) at our point,
\[
 \begin{split}
           n(m_{j,D}-m_{j-1,D}) &\ge t-2n/b^{20},\\
         n(2m_{j,D}-m_{j-1,D}-m_{j+1,D}) &\ge 2h-4n/b^{20}.
 \end{split}
\]
The submean upper bound for \(f_{j-1}\) gives \(F_{j-1}\le v-0.8t\) throughout \(D\).
On the intersection of the three good sets in (7) at \(j-1,j,j+1\), one has
\[
                  F_j\ge v-w,\qquad
                 \log(s_{j+1}(S)/s_j(S))\ge h .
\]
The relative area of this intersection is at least \(1-10^{-15}\) for all sufficiently large \(n\).
These are the hypotheses of the local result.
This argument needs no gap comparable with \(t\).

For each disk and \(j\), keep just the nearest listed lattice value to \(n m_{j,D}\), with fixed tie breaking.
Use the local conclusions at every level where the hypotheses hold with this value.
Discard the exceptional sets of (5) of the local result in \(D_{1/4}\) for these choices.
Only one lattice value per index and disk is used in this discard.
The total area discarded here is \(O_R(b^{-16}H(1+\log b))=o(1)\).
The larger list was used in the probability bound before choosing the values.
We can work pathwise with any of the local witnesses.

<a id="common"></a>
## A common compression over all disks, levels and columns

Apply the [exterior estimate for Wigner sums](Yin_C_F0434_v1.md#random) with fraction \(10\eta\) and initial set \(T\).
Here \(\eta\) is sufficiently small and the size and inclusion conditions hold eventually.
Obtain a common set \(S_*\) of size at most \(20\eta n\).
For each pair of local columns take the triples with those two lifted vectors, all allowed points of \(D_{1/4}\), and tolerance \(e^{-t/2000}\).
The variable coordinate exception outside \(S_*\) lies in \(E\setminus S_*\), of size at most \(4\eta n\), which is within the permitted size.
The subspace \(V\) has dimension at most \(n^{1/10}\).
Thus the [reduction of variable exceptions](Yin_C_F0434_v1.md#statement) gives one subspace \(U\supset\mathbb C^{S_*}\) of dimension at most \(21\eta n\) eventually, with
\[
                       \operatorname{dist}(v_a,U)\le e^{-t/3000}
\]
for all the columns under consideration.
Indeed there are only a fixed power of \(b\) many families, and the loss \(O((\log n)^2)\) in the error exponent is \(o(t)\).
The same subspace works regardless of the sizes of the lifts on \(T\).

At every remaining point and level with \(k_S(2t)\ge2\) we now have the \(j\ge k_S(2t)\) columns above.
After orthogonal projection onto \(U\) their least singular value is still at least \(e^{-\gamma}/2\) because of the ordinary-coordinate bound (5) of the local result and the error bound just obtained.
As \(U\) contains the large diagonal axes, the norm of \(M\) on \(U^\perp\) is bounded by \(n^2+1+R\).
Each projected column has image under \(M_U\) of norm at most
\[
                          e^{-0.7t}+(n^2+1+R)e^{-t/3000}.
\]
Multiplying by \(\sqrt j\) and dividing by the least singular value bound, we get norm at most \(e^{-t/5000}\) on the whole span for large \(n\).
In particular for every listed \(t\),
\[
                     (k_S(2t)-1)^+\le k_{M_U}(t/5000) .                 \tag{9}
\]
The right side may contain losses at index one.
There is only one compression to pay for in (4).

<a id="summation"></a>
## Removing all growing initial segments

Fix \(m_n=\lceil 200\log n\rceil\).
On the remaining points the sum of negative singular logs of \(S\) from index two through \(m_n\) is at most
\[
            2m_n n/b^2
                  +\sum_{t\ {\rm listed}} 2t\,(k_S(2t)-1)^+
            \le 2m_n n/b^2+20000 L_{M_U}.                               \tag{10}
\]
Indeed integrate the counts above \(2n/b^2\) over intervals \([2t,4t]\), using \(L_S\le nb\) for the last interval.
For the final inequality use (9) and sum the geometric progression separately up to \(5000\log^-s_i(M_U)\) for each singular value.
On all discarded sets the normalized integral of this initial sum is \(o(1)\), by (4), (5) and Cauchy–Schwarz.

By (5) the corresponding sum for \(M\) exceeds the sum for \(S\) by at most \(L_M-L_S\).
After division by \(n\) and integration, use the full-to-ordinary comparison and (4) with dimension fraction \(21\eta\).
Take \(\eta\downarrow0\) through a fixed countable sequence, using the first Borel–Cantelli lemma for every deterministic list and the eventual exterior estimates.
This proves that the normalized initial sum for \(M\) tends to zero in disk \(L^1\).

For the remaining indices the [estimate above a logarithmic initial segment](Yin_C_F0398_v2.md#residual) applies with the truncated positive log alternative, using (1) and the almost-sure truncated square condition from (D-trunc).
Thus (2) follows in disk \(L^1\).
Interpolation with (4) gives every finite \(p\) on this same event, using integer radii and integer higher exponents.
Keeping the first \(o(n)\) indices from two onward now costs at most an additional \(o(n)L/n\) in normalized loss at each fixed \(L\), proving the initial segment assertion.

<a id="potential"></a>
## The modified potential

At almost every \(z\) simultaneously almost surely the singular laws converge weakly to the free singular law.
The [positive-log comparison (9)](Yin_C_F0398_v2.md#proof) gives \(P_M/n-d_n\to\tau\log^+|x-z|\) in disk \(L^1\).
Its uniform upper bound in (4) also holds in absolute value after changing the constant by the two-sided perturbation estimate on the whole matrix.
For the negative logs clipped at \(L\), deleting the first term changes the normalized average by at most \(L/n\).
Thus fixed clipping gives convergence of these averages in disk \(L^1\) by bounded convergence.
Use (2) and monotone convergence to remove the clip, as in the [free potential argument](Yin_C_F0398_v1.md#integral).
The free negative log integral is finite on disks.
This proves (3) in disk \(L^1\), and (4) again gives convergence for higher powers by interpolation, with the same bounds for the limit by Fatou.

## Current assessment

[Selected decision](#decision-tail-reviewed)

## Assessment history

### Decision tail-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:08 |
| status | open |
| reason | A deterministic mesh locates a gap for every large count. Reduction of the variable coordinate exceptions lets the lifted columns use a single small compression. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tail from index two](#statement) | Pathwise local norms, arbitrary growing initial segments of vanishing fraction and the modified potential. |
| argument | [Schur comparison](#bounds) | Full proof starting with the whole-matrix bounds and the total loss under compression of the inverse. |
| support | [Exterior products on a grid](#mesh) | Mean deviation estimates with explicit rates. |
| support | [Simultaneous gap tests](#levels) | Level and index choices and the exceptional-area bound with a single lattice value per disk and index. |
| support | [One physical subspace](#common) | Confinement of all lifted columns and simultaneous singular counts. |
| support | [From counts to integral losses](#summation) | Dyadic summation and removal of the initial segment. |
| support | [Modified potential](#potential) | Convergence after restoring the first loss and subtracting the scalar offset. |
| dependency | [Complex affine model and diagonal condition](Yin_C_F0433_v1.md#statement) | Model and truncated positive diagonal log condition. |
| dependency | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope of the one-index reduction. |
| dependency | [Compression and full-size bounds](Yin_C_F0433_v1.md#compression) | Pathwise growth and positive eigenvalue log lower bounds on the full matrix and small compressions. |
| dependency | [Fixed-index proof](Yin_C_F0433_v1.md#disk) | All finite norm bounds for the full logarithm. |
| dependency | [Local Schur estimate](Yin_C_F0435_v1.md#statement) | Uniform local columns on the deterministic list. |
| dependency | [Positive-log perturbation inequality (7)](Yin_C_F0398_v2.md#proof) | Positive-log perturbation, singular laws and positive part with offset. |
| dependency | [Exterior estimate for Wigner sums](Yin_C_F0434_v1.md#random) | Input estimate with the initial set chosen after exposure. |
| dependency | [Reduction of variable exceptions](Yin_C_F0434_v1.md#statement) | Dimension and error under repeated removal of variable axes. |
| dependency | [Estimate above a logarithmic initial segment](Yin_C_F0398_v2.md#residual) | Tail beyond the first logarithmically many values under (1). |
| dependency | [Free potential argument](Yin_C_F0398_v1.md#integral) | Free logarithmic integrability and passage from fixed clips. |

### Decision tail-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:12 |
| status | proved |
| reason | The fixed mesh and the exterior reduction give one compression for all dyadic levels. Independent inspection verifies the exceptional areas, the simultaneous count and the comparison with the original loss. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tail from index two](#statement) | Pathwise local norms, arbitrary growing initial segments of vanishing fraction and the modified potential. |
| argument | [Schur comparison](#bounds) | Full proof starting with the whole-matrix bounds and the total loss under compression of the inverse. |
| support | [Exterior products on a grid](#mesh) | Mean deviation estimates with explicit rates. |
| support | [Simultaneous gap tests](#levels) | Level and index choices and the exceptional-area bound with a single lattice value per disk and index. |
| support | [One physical subspace](#common) | Confinement of all lifted columns and simultaneous singular counts. |
| support | [From counts to integral losses](#summation) | Dyadic summation and removal of the initial segment. |
| support | [Modified potential](#potential) | Convergence after restoring the first loss and subtracting the scalar offset. |
| dependency | [Complex affine model and diagonal condition](Yin_C_F0433_v1.md#statement) | Model and truncated positive diagonal log condition. |
| dependency | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope of the one-index reduction. |
| dependency | [Compression and full-size bounds](Yin_C_F0433_v1.md#compression) | Pathwise growth and positive eigenvalue log lower bounds on the full matrix and small compressions. |
| dependency | [Fixed-index proof](Yin_C_F0433_v1.md#disk) | All finite norm bounds for the full logarithm. |
| dependency | [Local Schur estimate](Yin_C_F0435_v1.md#statement) | Uniform local columns on the deterministic list. |
| dependency | [Positive-log perturbation inequality (7)](Yin_C_F0398_v2.md#proof) | Positive-log perturbation, singular laws and positive part with offset. |
| dependency | [Exterior estimate for Wigner sums](Yin_C_F0434_v1.md#random) | Input estimate with the initial set chosen after exposure. |
| dependency | [Reduction of variable exceptions](Yin_C_F0434_v1.md#statement) | Dimension and error under repeated removal of variable axes. |
| dependency | [Estimate above a logarithmic initial segment](Yin_C_F0398_v2.md#residual) | Tail beyond the first logarithmically many values under (1). |
| dependency | [Free potential argument](Yin_C_F0398_v1.md#integral) | Free logarithmic integrability and passage from fixed clips. |
| review | [Independent review](../audits/reviews/Yin_R_F0440_v1.md#finding) | All singular indices from two onward and the modified potential under the stated truncated log condition. |
