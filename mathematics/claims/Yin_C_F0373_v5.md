---
author: Yin
---

# Ordinary nonreal determinants for a shared Wigner product with a symmetric integer first color

<a id="statement"></a>
## Power tails and the critical logarithmic improvement

Let \(M\) have a fixed symmetric integer law with \(0<\sigma^2=\mathbb E M^2<\infty\), and write \(V=|M|\).
Assume that for some \(p>0\) and fixed \(C\), for all sufficiently large \(T\),
\[
 \Pr(V>T)\le C T^{-3}\log^{-p}(e+T).
 \tag{1}
\]
Assume also the following relative interval estimate on the tail whenever it has positive probability:
\[
 \sup_{w\in\mathbb C}
 \Pr\{|M-w|\le h|w|\mid V>T\}\le C(h+T^{-1}),\qquad 0<h<1/2.
 \tag{2}
\]
Let \(X\) have zero diagonal and independent strict upper entries with law \(M/(\sigma\sqrt N)\), reflected symmetrically.
Let \(Y,Z\) be independent real symmetric matrices of independent equiprobable signs divided by \(\sqrt N\) on and above the diagonals, independent of \(X\).
Set \(P=(2+X)(XY+YX+ZYZ)\).
For free centered standard semicirculars \(s_x,s_y,s_z\) write \(p_\infty=(2+s_x)(s_xs_y+s_ys_x+s_zs_ys_z)\) and \(u(z)=\tau\log|p_\infty-z|\).

For each prescribed \(z\in\mathbb C\setminus\mathbb R\), in particular \(z=i\),
\[
  U_N(z)=N^{-1}\log|\det(P-z)|\ \longrightarrow\ u(z)
    \quad\text{in probability through all dimensions}.
\]
Under every coupling across dimensions, \(\limsup_N U_N(z)=u(z)\) almost surely.
If (1) holds with \(p>1\), then also \(U_{2^j}(z)\to u(z)\) almost surely under every such coupling.
These are ordinary determinants, with \(\log 0=-\infty\).
The almost-sure events may depend on the fixed shift.

A tail bound \(C T^{-\beta}\) with \(\beta>3\), together with (2), satisfies the dyadic assertion.
For example the symmetric masses proportional to \(k^{-(\beta+1)}\) at \(\pm k,\ k\ge1\), have no fourth moment when \(3<\beta<4\).
The symmetric masses proportional to \(k^{-4}\log^{-p}(e+k)\) satisfy (1) and (2) at the displayed exponent for every \(p>0\).
Indeed the corresponding tail is comparable to \(T^{-3}\log^{-p}(e+T)\) by summation, and a disk meeting that tail has \(|w|\ge T/(1+h)\).
Such a disk contains at most \(2h|w|+2\) integers of magnitudes comparable to \(|w|\), giving (2) by the atom masses; the identical counting argument applies to \(k^{-(\beta+1)}\).
The pure \(k^{-4}\) mass of the [critical first-color model](Yin_C_F0373_v4.md#statement) does not satisfy (1) for any \(p>0\).
The conclusion concerns this fixed polynomial and nonreal shift in the [scalar determinant Task](../tasks/Yin_T_F0014_v1.md#contract).

<a id="argument"></a>
<a id="core-norm"></a>
## Norm of the truncated first color

Write \(L=\log(N+3)\) and \(T_0=\sqrt N/L^3\).
For a cutoff \(T\), use \(X^{[T]}\) to denote the matrix with both reflected entries set to zero when their raw integer magnitude exceeds \(T\).
The core \(X^{[T_0]}\) has independent symmetric entries above the zero diagonal, each bounded in magnitude by \(u=1/(\sigma L^3)\) and of variance at most \(1/N\).
We show \(\limsup_N\|X^{[T_0]}\|\le2\) almost surely for every coupling.

Let \(\ell=\lceil L^2\rceil\), \(d=\lceil u^{-2}\rceil+\ell\), and take large \(N\) so \(Nu^2\ge1\).
Let \(G_d\) be the unnormalized real GOE, with independent Gaussian upper entries of variance one and diagonals of variance two.
In \(\mathbb E\operatorname{tr}_N(X^{[T_0]})^{2\ell}\) group closed walks of length \(2\ell\) by numbering their distinct vertices in order of appearance.
Only loopless walks with each undirected edge occurring an even number of times can contribute.
For a shape with \(v\) vertices and \(e\) different edges one has \(v-1\le e\le\ell\).
Each coefficient moment of even order \(s\) is at most \(u^{s-2}/N\).
With at most \(N^{v-1}\) normalized labelings, the shape contribution is at most
\[
  N^{v-1-e}u^{2\ell-2e}\le u^{2\ell}u^{-2(v-1)}.
\]
The same shape in \(\mathbb E\operatorname{tr}_d G_d^{2\ell}\) has \((d-1)\cdots(d-v+1)\ge u^{-2(v-1)}\) normalized labelings and each of its even Gaussian edge moments is at least one.
All other Gaussian shapes have nonnegative expectation.
It follows that \(\mathbb E\operatorname{tr}_N(X^{[T_0]})^{2\ell}\le u^{2\ell}\mathbb E\|G_d\|^{2\ell}\).

For completeness, \((\mathbb E\|G_d\|^{2\ell})^{1/(2\ell)}\le2\sqrt d+C\sqrt\ell\).
For real unit \(x,y\), the Gaussian quadratic process has increment variance \(4(1-(x^{\mathsf T}y)^2)\le8(1-x^{\mathsf T}y)\), the latter equal to the increment variance of \(2g^{\mathsf T}x\) for standard \(g\in\mathbb R^d\).
On any finite sphere net, comparison of the two expected maxima follows by Gaussian interpolation of the smooth maximum \(\theta^{-1}\log\sum_i e^{\theta Z_i}\).
Its derivative towards the process with larger increments is \((\theta/4)\sum_{ij}\mathbb E[p_i p_j]\) times the respective increment-variance differences inside the sum, by Gaussian integration by parts; here \(p_i=e^{\theta Z_i}/\sum_j e^{\theta Z_j}\).
Sending \(\theta\to\infty\) and increasing the finite sets on the sphere gives \(\mathbb E\lambda_{\max}(G_d)\le2\mathbb E\|g\|\le2\sqrt d\).
As a function of independent standard Gaussian coordinates \(\lambda_{\max}\) is \(\sqrt2\)-Lipschitz by the Frobenius bound.
The [Gaussian Lipschitz concentration inequality](Yin_C_F0186_v8.md#goe-concentration) and symmetry for the other edge bound \(\Pr(\|G_d\|>2\sqrt d+t)\le2e^{-ct^2}\).
Integrating the tail proves the moment inequality.

Since \(u\sqrt\ell\to0\) and \(u\sqrt d\to1\), the \(2\ell\)-th root of the normalized core trace moment is at most \(2+o(1)\).
For each fixed \(\varepsilon>0\), Markov bounds the norm failure at \(2+\varepsilon\) by \(N((2+o(1))/(2+\varepsilon))^{2\ell}\), summable through all dimensions.
The sign matrices \(Y,Z\) have norms bounded by a fixed constant with exponentially small failure, by the real-sphere sign-net argument in the [background norm calculation](Yin_C_F0373_v1.md#erasures).

Choose a fixed exponent \(0<a<\min(3,p/4)\) and set \(T=\sqrt N/L^a\).
If \(p>1\) choose it also below \((p-1)/4\).
The graph on physical vertices having an edge wherever its raw magnitude exceeds \(T_0\) has maximum degree at most two outside probability \(O(N^4\Pr(V>T_0)^3)\), by counting choices of three independent incident edges.
By (1) this is \(O(N^{-1/2}L^{27})\), hence tends to zero and is summable along dyadic dimensions.
On that event the difference \(X^{[T]}-X^{[T_0]}\) has every absolute row sum at most \(2T/(\sigma\sqrt N)=o(1)\).
Thus \((\|X^{[T]}\|-2)_+\to0\) in probability and almost surely along the dyadics under every coupling.
In particular, for \(A_T=2+X^{[T]}\) its negative part has norm tending to zero in both senses.
No lower bound on its smallest positive eigenvalue is required.

<a id="reference"></a>
## Logarithm before restoring the flagged edges

Put \(B_T=X^{[T]}Y+YX^{[T]}+ZYZ\), \(S_T=|A_T|^{1/2}\), \(Q_T=\mathbf1_{(-\infty,0)}(A_T)\) and \(C_T=S_T B_T S_T\).
The preceding estimates give bounded norms of all four matrices with probability tending to one and almost surely eventually on the dyadics.
Let \(J_T\) count the flagged edges at \(T\).
One has \(\mathbb E J_T/N=O(N^{-1/2}L^{3a})\), hence \(J_T/N\to0\) in probability and almost surely on dyadic sizes.
For every fixed selfadjoint matrix polynomial in these original colors, changing \(X\) to \(X^{[T]}\) costs \(O(J_T)\) in rank by telescoping the finitely many monomial factors.
The [original fixed-polynomial weak law](Yin_C_F0186_v4.md#statement) and rank interlacing therefore give weak spectral convergence of each such truncated evaluation in probability and almost surely on dyadic sizes.
For each fixed polynomial needed below one can take these dyadic conclusions on a common event over a countable approximation sequence.

On a fixed compact interval covering the guarded values of \(A_T\) and \(2+s_x\), uniformly approximate the continuous function \(\sqrt{|t|}\) by real polynomials.
The norm bounds on \(B_T\) then allow uniform replacement in \(C_T\) by the corresponding selfadjoint polynomial sandwiches.
Their free counterparts tend in norm to \(h=(2+s_x)^{1/2}(s_xs_y+s_ys_x+s_zs_ys_z)(2+s_x)^{1/2}\).
It follows by singular- or eigenvalue perturbation for Hermitian matrices, with each fixed approximant taken before the approximation error tends to zero, that the spectral law of \(C_T\) tends weakly to the law of \(h\) in the two senses stated above.
All involved spectra stay on a fixed compact interval on the norm guards, so the normalized Hermitian logarithm at the prescribed nonreal \(z\) tends to \(\tau\log|h-z|=u(z)\).
The last identity is [free cyclicity for a positive first factor](Yin_C_F0358_v1.md#free-inertia); the finite second factor may share the first color.

For every finite realization the [exact negative-subspace determinant](Yin_C_F0358_v3.md#argument) expresses the absolute determinant of \(A_T B_T-z\) as \(|\det(C_T-z)|\,|\det_{Q_T}D_T(z)|\), where \(D_T(z)=I_{Q_T}+2zQ_T(C_T-z)^{-1}Q_T\).
On this subspace \(D_T(z)+I_{Q_T}=2Q_T(C_T-z)^{-1}C_TQ_T\).
Consequently
\[
 \|D_T(z)+I_{Q_T}\|
 \le {2\over|\operatorname{Im}z|}\|B_T\|
       \sqrt{\|A_T\|\|(A_T)_-\|}\ \longrightarrow0
\]
in probability and almost surely on all dyadic dimensions.
Whenever the bound is at most \(d<1\), all the compressed singular values lie in \([1-d,1+d]\).
The vanishing of the normalized compressed log follows regardless of the dimension of \(Q_T\), and includes the empty compression.
In particular the starting truncated determinant is nonzero with probability tending to one, and eventually almost surely on the dyadics.
Its normalized logarithm \(U_N^{[T]}(z)\) converges to \(u(z)\) in probability and almost surely along the dyadics.

<a id="restore"></a>
## Restoration with the original integer law

Condition on \(Y,Z\), all exceedance indicators at \(T\) and all nonexceeding first-color integers.
The starting matrix is measurable here.
Order the \(J_T\) flagged entries deterministically and expose each original signed integer at the next flagged site; its conditional law is the original tail law, independently of the past.
The [reflected-edge polynomial calculation](Yin_C_F0373_v4.md#raw-tail-restore) depends only on the form of the product and works for any nonzero scaling constant and this prescribed \(z\).
Explicitly a normalized perturbation \(tH\) in \(X\) changes the evaluation from \(A_0 B_0-z\) by \(t(HB_0+A_0(HY+YH))+t^2H(HY+YH)\).
The sum of the three possible column ranges \(\operatorname{ran}H,\operatorname{ran}A_0H,\operatorname{ran}A_0YH\) has dimension at most six, so the ordinary determinant \(f(t)\) has degree at most twelve.

Start the following comparison only when the truncated determinant is nonzero.
Before the first step failing \(|f(t)/f(0)|\ge N^{-48}\), the current constant value \(f(0)\) is nonzero by induction.
The factorization relative to that constant shows that failure forces \(|t-w|<N^{-4}|w|\) at some nonzero root, including the case of a zero new determinant.
A nonzero constant polynomial has no failure.
By (2) the one-step conditional failure probability is at most \(12C(N^{-4}+T^{-1})\).
A stopped union bound and expectation give an error at most \(12C\,\mathbb E J_T(N^{-4}+T^{-1})\) beyond the possible singularity of the starting matrix.
No nonvanishing hypothesis on arbitrary integer configurations is used.
On all successful paths,
\[
 U_N(z)\ge U_N^{[T]}(z)-48J_T\log N/N.
\]
The last error tends to zero in probability and almost surely along the dyadics by the displayed expectation bound in the preceding section.
Since \(T=\sqrt N/L^a\), the stopped-union error is \(O(N^2T^{-3}\log^{-p}(e+T)(N^{-4}+T^{-1}))=O(L^{4a-p})+O(N^{-3}L^{3a})\).
It tends to zero; for \(p>1\) the choice \(4a<p-1\) also makes it summable at \(N=2^j\).
These estimates establish the lower bound in probability and, when \(p>1\), almost surely on the dyadics.
Under the weaker \(p>0\) assumptions, lower convergence in probability alone admits a deterministic subsequence with summable lower deviations at thresholds tending to zero.

For every coupling the [fixed positive regularizers](Yin_C_F0186_v4.md#statement) give \(\limsup_N U_N(z)\le u(z)\) almost surely on all sizes, by decreasing a countable sequence of regularizers to zero.
Here the finite free target follows from the Hermitian comparison.
This upper bound also gives vanishing upper-deviation probabilities.
Combining with the lower conclusions proves the full-sequence probability limit, the every-coupling dimension-limsup, and the dyadic almost-sure limit in the stated cases.

## Current assessment
[Selected decision](#decision-thinner-power-tail-reviewed)

## Assessment history

### Decision thinner-power-tail-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:50 |
| status | open |
| reason | A candidate norm comparison controls the capped first color at the free positivity edge, and restoration from the original tail law gives the ordinary nonreal logarithmic limit in probability and the claimed almost-sure limits. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tail, relative intervals and ordinary limits](#statement) | Symmetric integer first law, sign colors, prescribed nonreal shift, full probability limit, limsup and conditional dyadic conclusion. |
| argument | [Full proof](#argument) | Core norm, sparse intermediate magnitudes, Hermitian comparison and return to the original law. |
| support | [Closed walks and sparse row bound](#core-norm) | Sharp constant two without a fourth moment for the original first color. |
| support | [Truncated Hermitian logarithm](#reference) | Weak polynomial comparison, bounded first and second factors, negative compression and the free target. |
| support | [Restoring the original entries](#restore) | First-failure stopping and the probability and summability thresholds. |
| dependency | [Gaussian Lipschitz input](Yin_C_F0186_v8.md#goe-concentration) | Concentration of the centered raw GOE largest eigenvalue using its real-coordinate Lipschitz constant. |
| dependency | [Fixed finite-variance polynomial limits](Yin_C_F0186_v4.md#statement) | Weak law of selfadjoint polynomials and the universal regularized upper bound for the original tuple. |
| dependency | [Free cyclicity](Yin_C_F0358_v1.md#free-inertia) | Equality of the Hermitian and product free logarithms off the real axis. |
| dependency | [Negative-subspace factorization](Yin_C_F0358_v3.md#argument) | Finite determinant and norm comparison without a positive lower bound on the first factor. |
| dependency | [Entry restoration polynomial](Yin_C_F0373_v4.md#raw-tail-restore) | Degree of a single reflected raw integer at the fixed shared product. |

### Decision thinner-power-tail-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:55 |
| status | proved |
| reason | The original-law restoration and all probability and coupling conclusions have passed independent whole-proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordinary nonreal limits](#statement) | Power and logarithmic first-color tails under the relative interval condition, with the indicated probability and coupling conclusions. |
| argument | [Full original-law proof](#argument) | Truncated norm, nonreal determinant and restoration of the original integer entries. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0380_v5.md#thinner-first-color-whole-proof) | Core norm, truncated determinant and restoration at each prescribed nonreal shift. |
