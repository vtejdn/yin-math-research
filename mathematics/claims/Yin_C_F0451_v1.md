---
author: Yin
---

# A common Schur complement for the scalar potential and a deterministic disk covering

<a id="statement"></a>
## Potential modulo the initial logarithms

Use the [arrays, coefficients, sites and Schur complement](Yin_C_F0450_v1.md#statement), in particular (L-off) and (D-trunc), with no further diagonal assumption.
Thus \(M=X-zI,\ X=\sum_j c_j W_j\), and on \(O=T^c\) with \(N=|O|\),
\[
          H=M_{T,T},\qquad P=M_{O,O},\quad K=X_{O,T}H^{-1}X_{T,O},
                        \qquad S=P-K .
\]
Use the empty-block conventions.
Put
\[
 \begin{split}
        U_n(z)&=n^{-1}\log|\det M|,\qquad
            U(z)=\tau\log|x-z|,\qquad x=\sum_j c_j s_j,\\
        d_n&=n^{-1}\sum_i\log^+|X_{ii}|,\quad b=\log n,\quad
        h=\lceil200b\rceil,\quad m=\lceil b^6\rceil,\\
        \ell_j&=\log^-s_j(S),\qquad L_h=\sum_{j=1}^h\ell_j .
 \end{split}
\]
Here \(s_j(S)\) increase, and the \(s_j\) in \(x\) are free standard semicirculars.
Let \(a_n\) be the [bordered coefficient maximum](Yin_C_F0403_v2.md#minors) in logarithmic units divided by \(n\), using these sites.
All statements concern sufficiently large sizes with \(N>m+1\).
For each coupling, on one event of probability one, in every disk \(D_R=\{|z|<R\}\) of fixed positive finite radius,
\[
           U_n-a_n+L_h/n\longrightarrow U\quad\text{in }L^1(D_R),
           \qquad
           \left\|\sum_{j=1}^{N}\ell_j\right\|_{L^p(D_R)}
                                      =o(n b)\quad(1\le p<\infty).     \tag{1}
\]
Moreover \(0\le a_n\le d_n+o(1)\).

<a id="disks"></a>
## Logarithms on a predetermined list

For \(0\le j\le m+1\) write
\[
          F_j=\log\big(|\det H|\ \|\textstyle\bigwedge^{N-j}S\|\big)
                    -n d_n,\qquad w=n/b^{40}.
\]
Use the holomorphic minor extension in the norm at poles.
Take the disks \(D\) of radius \(r=n^{-1/200}\) with centers in the square grid of step \(r/4\) at distance at most \(r\) from \(D_R\).
Use \(D^+\) for the concentric disk of radius \(r^{1/2}=n^{1/400}r\).
The number of disks is \(O_R(n^{1/100})\), they cover \(D_R\), and the original disks have bounded overlap.

On the same event we can discard disks of total area tending to zero and for each remaining disk choose numbers
\[
          v_j\in(w/4)\mathbb Z,\quad |v_j|\le n b^2,\qquad
                              \max_{D,j}|v_j|=o(n b)
\]
such that
\[
 \begin{split}
       & \sup_{D^+} F_j\le v_j+w\quad(0\le j\le m+1),\\
       & |F_j-v_j|\le w\quad(0\le j\le m+1)
                 \quad\text{together on relative area at least }
                            1-b^{-60}\text{ of }D .                   \tag{2}
 \end{split}
\]
On this latter part, omitting the finite spectra,
\[
                      |\ell_j-(v_j-v_{j-1})^+|\le 2w
                                      \quad(1\le j\le m+1).           \tag{3}
\]
For a fixed number of indices, the list using all choices in the indicated lattice range, all index choices and all disks has cardinality \(n^{1/100+o(1)}\) for fixed \(R\).
This prepares simultaneous tests for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## The size of a possible loss

Work almost surely and use integer disks for the estimates, enlarging as needed.
For a square \(Y\) write \(J^\pm(Y)=\sum_i\log^\pm s_i(Y)\).
The [positive log comparison](Yin_C_F0398_v2.md#proof) applies under truncated square negligibility of the combined diagonal, which follows almost surely by bounded concentration and (D-trunc).
In particular \(\|X^\circ\|\le n^2\) eventually and the normalized sum of singular half-powers of \(X^\circ\) is bounded.
The perturbation inequality (7) there on the full matrix with perturbation \(X^\circ-zI\) gives
\[
                         |J^+(M)-n d_n|\le C_R n .
\]
Such constants in the path argument may depend on the sample.

As in the [matching by diagonal disks](Yin_C_F0433_v1.md#compression), the eigenvalues of \(X\) match the \(X_{ii}\) within \(4n^3\) by continuing the perturbation in the components of the union of radius \(n^2\) disks.
The positive eigenvalue logs after shift by \(z\) sum to at least \(n d_n-o(nb)\), uniformly on each disk.
Indeed only \(o(n)\) sites have \(|X_{ii}|>1\), and each of those can lose at most \(\log(1+4n^3+R)\).
The negative logarithm of each eigenvalue distance has uniformly bounded \(L^p\) norm by polar integration.
Factoring the determinant and subtracting from \(J^+(M)\) therefore give
\[
            \|J^-(M)\|_{L^p(D_R)}=o(nb),\qquad
                      \|U_n-d_n\|_{L^p(D_R)}=o(b).
\]
Since \(S^{-1}\) is the ordinary compression of \(M^{-1}\), \(J^-(S)\le J^-(M)\), proving the second estimate of (1).

<a id="potential"></a>
## The scalar from the eliminated block

Put \(k=|T|=o(n)\).
Almost surely at almost every level, the singular laws of \(M\) tend weakly to the law of \(|x-z|\) by the [zero-diagonal limit](Yin_C_F0397_v1.md#weak), Fubini and the small-norm plus small-rank decomposition of the diagonal at each fixed cutoff.
Padding by zeros, \(S\) and \(P\) also have this limit since the changes cost rank at most \(3k\).
For the negative logs clip at each fixed positive integer.
Removing the first \(h\) terms in this clipped sum costs \(o(n)\).
The [tail beyond \(h\)](Yin_C_F0450_v1.md#tail) removes the clip after integration.
In detail, the fixed clipped sums divided by \(n\) converge in disk \(L^1\) by bounded convergence.
They are Cauchy in the iterated limit as the cutoff grows by that tail estimate.
Thus the free clipped functions are Cauchy there, so their monotone limit is integrable and
\[
                   (J^-(S)-L_h)/n\longrightarrow \tau\log^-|x-z|
                                                    \quad\text{in }L^1 .
\]
For the positive logs the corresponding limit is
\[
                (J^+(S)-J^+(K))/n\longrightarrow \tau\log^+|x-z|.
\]
Indeed the normalized singular half-power sum for \(P\) is bounded uniformly on disks by compression of \(X^\circ\), the bounded ordinary diagonal and the singular inequality for sums.
Thus the largest \(k\) positive singular logs of \(S\) sum to \(J^+(K)+o(n)\) uniformly by the same perturbation inequality, since \(K\) has rank at most \(k\).
For the rest use rank interlacing with \(P\) to control the tails, and the fixed clipped limits as before.

The bordered polynomials in the definition of \(a_n\) are determinants
\[
                    \det\begin{pmatrix}
                         H&X_{T,J}\\ X_{I,T}&0
                         \end{pmatrix},
              \qquad I,J\subset O,\quad |I|=|J|\le k .
\]
Their degrees are at most \(k\).
Use all coefficients and all these choices, including \(\det H\) with leading coefficient of modulus one.
Thus \(a_n\ge0\).
On the unit circle each matrix here differs from the padded diagonal on \(T\) by an error with bounded singular half-power sum divided by \(n\), uniformly in the choices.
Indeed each off-diagonal block and the off-diagonal part within \(H\) are restrictions of \(X^\circ\), and the shift has norm one.
Applying the positive log perturbation bound at size at most \(2k\) gives each log absolute determinant at most \(n d_n+o(n)\).
Taking the coefficient bound proves the upper bound on \(a_n\).

The deterministic part of the bordered coefficient argument, formula (7) there, gives
\[
         n^{-1}\big(\log|\det H|+J^+(K)\big)-a_n\longrightarrow0
                                      \qquad\text{in disk }L^1 .
\]
Indeed the largest absolute polynomial value differs from \(|\det H|\exp J^+(K)\) by at most a factor \(\max_{j\le k}\binom Nj=\exp(o(n))\) in either direction by the exterior powers.
Its log differs from \(n a_n\) in disk \(L^1\) by \(O_R(1+k)\), using the coefficient upper bounds and factoring the polynomial attaining a largest coefficient as there.
Combining with \(\det M=\det H\det S\) proves the first assertion of (1).

<a id="mesh"></a>
## Freezing the centers and enlarging the disks

The functions \(f_j=F_j/n\) are subharmonic.
Indeed the entries of \(\det H\) times the indicated exterior power are minors of \(M\) up to compatible signs, using the rows and columns of \(T\) first.
Test the operator norm on maximizing unit vectors at a point and apply submean to the holomorphic scalar coefficient.
Each \(f_j\le J^+(M)/n-d_n\) by restriction of the full exterior power.
Since \(P\) has bounded normalized singular half-power sum on disks and \(K\) has rank \(o(n)\), the bottom \(m+1\) singular values of \(S\) are bounded above by a common constant eventually.
Off the finite spectra \(F_j-F_{j-1}=-\log s_j(S)\).
Consequently \(f_j\ge f_0-O_R((m+1)/n)\) almost everywhere.
As \(f_0=U_n-d_n\), these functions have disk \(L^1\) norms uniformly \(o(b)\).

Use the [subharmonic smoothing argument](Yin_C_F0436_v1.md#mesh) at radius \(v=(r^{1/2})^{1/4}\), writing \(\widetilde f_j\) for the convolution with a smooth nonnegative radial kernel of mass one.
On \(D_{R+2}\),
\[
     \widetilde f_j\ge f_j,\qquad
       \|\widetilde f_j-f_j\|_1=O_R(bv),\qquad
                 \|\nabla\widetilde f_j\|_\infty=O_R(b v^{-3}).
\]
For the middle inequality integrate the nonnegative difference against a fixed smooth cutoff equal to one there and move the convolution to the cutoff, whose uniform change is \(O_R(v)\).
The derivative estimate follows by differentiating the kernel.
Within any \(D^+\), the oscillation of \(\widetilde f_j\) is \(O_R(b v)\), smaller than any fixed negative power of \(b\).

Remove disks on which the relative area where some \(\widetilde f_j-f_j>b^{-40}/4\) exceeds \(b^{-60}\).
By bounded overlap of the original disks, their total area is \(O_R(b^{101}(m+2)v)=o(1)\).
Also remove disks on which \(|\widetilde f_0|\) at the center exceeds \(\epsilon_n b\) for some sufficiently slowly decreasing \(\epsilon_n\to0\), possibly depending on the path.
This costs total area tending to zero by the \(o(b)\) bound on the \(L^1\) norm, the oscillation bound and bounded overlap.
For instance take \(\epsilon_n=1/b+(\|\widetilde f_0\|_{L^1(D_{R+2})}/b)^{1/2}\).
All smoothed values at the remaining centers are \(o(b)\) uniformly in \(j\) by the upper bound and the comparison with \(f_0\).
Round \(n\widetilde f_j\) there to the nearest multiple of \(w/4\).
The estimates prove (2), and subtraction and taking positive parts give (3).
Counting grid points and the polynomially many choices in \(b\) for a fixed number of indices proves the list bound.
The pathwise removal and rounding do not affect the original deterministic list.

## Current assessment

[Selected decision](#decision-mesh-reviewed)

## Assessment history

### Decision mesh-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:21 |
| status | open |
| reason | Removing the first logarithmically many ordinary losses leaves a bordered coefficient and the free potential. Smoothing the exterior logs on a larger disk gives small additive errors on a short predetermined list. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Potential and initial losses](#statement) | Almost-sure comparison with a scalar from a fixed family of bordered minors. |
| argument | [Coarse size](#proof) | Full argument beginning with the negative logarithm estimates. |
| support | [Predetermined covering](#disks) | Simultaneous control on an enlarged disk and approximation on most of the smaller disk. |
| support | [Scalar and free potential](#potential) | Clipping and degree estimates on the same sites. |
| support | [Smoothing and rounding](#mesh) | Uniform errors on the original disk and its enlargement by a power of the size. |
| dependency | [Arrays, coefficients, sites and Schur complement](Yin_C_F0450_v1.md#statement) | The common sites, input model and Schur complement. |
| dependency | [Bordered coefficient maximum](Yin_C_F0403_v2.md#minors) | Bordered coefficient definition and deterministic part of the comparison there. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine potential with truncated diagonal negligibility. |
| dependency | [Positive log comparison](Yin_C_F0398_v2.md#proof) | Pathwise bounds on the zero-diagonal square and positive log perturbation. |
| dependency | [Matching by diagonal disks](Yin_C_F0433_v1.md#compression) | Component matching under the off-diagonal norm bound alone. |
| dependency | [Zero-diagonal limit](Yin_C_F0397_v1.md#weak) | Weak singular convergence at each fixed level. |
| dependency | [Tail beyond \(h\)](Yin_C_F0450_v1.md#tail) | Removal of all later losses in disk norm. |
| dependency | [Subharmonic smoothing argument](Yin_C_F0436_v1.md#mesh) | Submean and convolution argument with the modified radii. |

### Decision mesh-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:26 |
| status | proved |
| reason | The bordered scalar and the deterministic disk estimates give the stated separation of the initial losses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Potential and initial losses](#statement) | Almost-sure comparison with a scalar from a fixed family of bordered minors. |
| argument | [Coarse size](#proof) | Full argument beginning with the negative logarithm estimates. |
| support | [Predetermined covering](#disks) | Simultaneous control on an enlarged disk and approximation on most of the smaller disk. |
| support | [Scalar and free potential](#potential) | Clipping and degree estimates on the same sites. |
| support | [Smoothing and rounding](#mesh) | Uniform errors on the original disk and its enlargement by a power of the size. |
| dependency | [Arrays, coefficients, sites and Schur complement](Yin_C_F0450_v1.md#statement) | The common sites, input model and Schur complement. |
| dependency | [Bordered coefficient maximum](Yin_C_F0403_v2.md#minors) | Bordered coefficient definition and deterministic part of the comparison there. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine potential with truncated diagonal negligibility. |
| dependency | [Positive log comparison](Yin_C_F0398_v2.md#proof) | Pathwise bounds on the zero-diagonal square and positive log perturbation. |
| dependency | [Matching by diagonal disks](Yin_C_F0433_v1.md#compression) | Component matching under the off-diagonal norm bound alone. |
| dependency | [Zero-diagonal limit](Yin_C_F0397_v1.md#weak) | Weak singular convergence at each fixed level. |
| dependency | [Tail beyond \(h\)](Yin_C_F0450_v1.md#tail) | Removal of all later losses in disk norm. |
| dependency | [Subharmonic smoothing argument](Yin_C_F0436_v1.md#mesh) | Submean and convolution argument with the modified radii. |
| review | [Independent review](../audits/reviews/Yin_R_F0455_v1.md#finding) | Full proof of the Schur identities, integrated tail application, logarithmic bounds and simultaneous disk choices. |
