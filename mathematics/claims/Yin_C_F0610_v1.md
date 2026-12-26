---
author: Yin
---

# Exact nullity and all positive singular logarithms for fixed laws

For the [singular evaluations of an affine denominator](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the number of obstructed diagonal blocks need not be the nullity of their triangular extension.
We test the actual final Schur complement, using both the polynomial and nonpolynomial directions of its entries.

<a id="statement"></a>
## Positive singular values on all sizes

Use the [fixed independent Wigner model](Yin_C_F0604_v1.md#statement) with finite second moments, arbitrary upper support in each color and any coupling across sizes.
Let \(P=P_0+\sum_j P_j X_j\) be a fixed square affine pencil of channel order \(p\) having no shrunk subspace of its combined tuple.
Use \(W^{(N)}\) for the full input.
Write \(k\) for the [minimum nullity over admissible odd substitutions](Yin_C_F0612_v1.md#statement) with the real upper spans, Hermitian reflection and allowed diagonal spaces specified there.
Thus \(0\le k\le p\), and it has a finite test.
Set \(k_N=0\) on even sizes and \(k_N=k\) on odd sizes.

There is a fixed \(C>0\) such that outside summable failure probabilities,
\[
   \dim\ker P(W^{(N)})=k_N,\qquad
                   \|P(W^{(N)})^\dagger\|\le N^C .                    \tag{1}
\]
On odd \(N\) write \(n=N-1\), \(W=W^{(N)}_{[n],[n]}\) at the same normalization.
The old block \(P(W)\) is invertible almost surely eventually.
With \(S\) the [last-site Schur complement](Yin_C_F0607_v1.md#statement) of \(P(W^{(N)})\), we have almost surely eventually
\[
                 \max_{|I|=|J|=p-k}|\det S_{I,J}|\ge n^{-C}.           \tag{2}
\]
An empty minor has determinant one.

Use the free standard semicircular tuple \(s\) with faithful tracial state, normalized matrix trace, and the singular probability \(\nu\) of \(P(s)\).
Then almost surely on a common event for all continuous functions \(f:(0,\infty)\to\mathbb R\) of growth at most \(C_f(1+|\log x|)^v\), \(0<v<\infty\),
\[
        \frac1{pN}\sum_{s_i(P(W^{(N)}))>0} f(s_i(P(W^{(N)})))
                           \longrightarrow\int f\,d\nu.              \tag{3}
\]
The finite sums omit zeros without changing the denominator \(pN\).
This gives the ordinary normalized logarithm of the positive singular product including odd singular sizes.
It gives no moment bound on a finite-sample inverse.

<a id="argument"></a>
## Conditional characteristic functions on the final star

Take \(N\) odd and \(n=N-1\).
The [finite odd witness](Yin_C_F0612_v1.md#argument) permits last diagonal zero with a regular even prefix and rank \(p-k\) of its Schur complement.
Consequently the uniform coefficient lower bound of the [translate argument](Yin_C_F0607_v1.md#rank) applies to the sum \(F\) of squared minor moduli of this order.
Use the notation \(P_h,\mathcal T=U\oplus V,S\) there, \(h\) the normalized diagonal at the last site.
It tends to zero almost surely under every coupling, since for each raw diagonal \(\zeta\) and fixed \(\eta>0\) the series \(\sum_N\mathbb P\{|\zeta|>\eta\sqrt N\}\) is at most \(\mathbb E|\zeta|^2/\eta^2\).
Use the [polynomial inverse bound](Yin_C_F0604_v1.md#statement) at the even prefix, its consequence for the [scaled systems](Yin_C_F0608_v1.md#counts) and the eventual polynomial norm bounds on the letters from their second moments.
The Frobenius estimate at cutoff \(N^2\) has summable failures.
In particular \(\|S-P_h\|\le n^{a_0}\) eventually for some fixed \(a_0>0\), using Euclidean norms on the finite channel spaces.
When \(V=0\) the coefficient bound is on the value itself, proving (2).
Suppose \(V\ne0\).

Given the old data and last diagonals let \(\phi(\theta)\) be the conditional characteristic function of \(S-P_h\) in \(\mathcal T\) with exponent \(\mathrm i\theta(S-P_h)\).
There is a fixed \(A_0\) such that, for any fixed \(B_2>A_0,\ D_2>0\), on old tests holding almost surely eventually and outside summable additional old failures,
\[
     |\phi(\theta)|\le n^{-D_2}\quad
       \text{if}\quad \|\theta\|\le n^{B_2},\qquad
                                      \|\theta|_V\|\ge n^{A_0}.          \tag{4}
\]
The bound is uniform in \(h\) since the last-site shift has been removed.
Take \(D_1,D_3>2D_2+10\).
Here and below use the supported real coordinates, indexing a color and direction together by \(j\) or \(l\).
Take the [paired matrices](Yin_C_F0607_v1.md#symbols) in those coordinates and the [scaled realization](Yin_C_F0607_v1.md#gscale) with input columns \(b^\delta_{jl}(\theta)\).
Use the notation of the [two-orientation frequency estimate](Yin_C_F0609_v1.md#statement), in particular \(r_0\), its interval observations \(T_{a,b}\), and its admissible source fraction \(\alpha\).
The period in the following calculation will be fixed after the norm exponents and interval list.

Take two distinct periodic classes \(I,J\) of a fixed sufficiently large period so \(|J|\le\alpha n\).
Use Cauchy–Schwarz conditioning on the coordinates outside \(J\), and resample the \(J\) coordinates.
Let \(\Delta_j\) be the old minus resampled raw vector in coordinate \(j\) on \(J\), extended by zero.
The two exponents differ by a function affine in the coordinates off \(J\).
The coefficient in position \(i\in I\) in coordinate \(j\) is \(-Z_{ij}/N\), with
\[
     Z_{\cdot j}=\pi_I\sum_l f_{\theta,jl}(W)\Delta_l
                 = C_I y_j,\qquad
     M_\delta y_j=\sum_l b^\delta_{jl}(\theta)\otimes\Delta_l .                         \tag{5}
\]
If \(\psi\) is the joint characteristic function of one raw vector of all colors, this gives
\[
              |\phi(\theta)|^2\le
                   \mathbb E_\Delta\prod_{i\in I}|\psi(Z_i/N)|.
\]
Only the differences enter the product.
The real columns in (5) come from actual reflected entries.
All \(y_j\) use the old scaled inverse.
For the frequency theorem take the source space of all target columns tensored with \(\operatorname{span}\{\Delta_l\}\).
It has bounded dimension and is independent of the old data.
By the second moment, the matrix of differences has norm at most \(n^{C(D_3)}\) outside probability \(O(n^{-D_3})\), with the exponent independent of the period.

<a id="intervals"></a>
### A common normalization on two neighboring intervals

The vectors of differences on \(J\) now have positive definite joint covariance in these coordinates.
Choose every interval used in the frequency theorem to contain \([1/3,2/3]\).
With exponentially small joint failure over the old diagonals and differences we have
\[
    \sum_{i\in J,\ i/n\in[1/3,2/3]}
           \big\|Q_i\textstyle\sum_l e_l\Delta_{l,i}\big\|^2
                          \ge c n\sum_l\|e_l\|^2                       \tag{6}
\]
simultaneously for all vectors \(e_l\) in the quotient target channels.
Indeed retain only bounded difference rows with positive definite truncated second moment and use the expectation bound (13) on the site projections \(Q_i\) of the scaled realization, independence and the bounded fixed-dimensional Gram matrix estimate.
Explicitly the expected Gram matrix per site on these retained rows, counted as zero on discarded rows, is the tensor product of that truncated real second moment matrix and \(\mathbb E Q_i\), since \(Q_i^*Q_i=Q_i\).
Its least eigenvalue is bounded away from zero, and bounded concentration applies to each of the fixed number of entries on the positive fraction of sites indicated in (6).
The period of \(J\) is fixed before sampling.
On the other hand, the projected output in the central rows of the state equation is bounded in norm by \(n^{C_1}\|T_{a',b'}y\|\) for any such interval, on the old polynomial norm bounds.
For this use the crossing and interior decomposition in the [interval row argument](Yin_C_F0609_v1.md#spread) with the full-letter polynomial norms, now without a row deletion.
The projection \(Q_i\) removes all terms of the invisible component in \(K_H\).
For the last upper bound one may use the Frobenius norms of the normalized letters and the uniform bound on the site shifts where \(Q_i\ne0\).
Thus \(C_1\) is independent of the intervals and period.

As in the [whole-vector Fourier argument](Yin_C_F0396_v1.md#fourier), a fixed number of independent raw difference vectors \(d\) have a fixed positive probability of forming a bounded basis with smallest singular value above a fixed positive threshold.
This also follows by choosing a basis in the support of the difference law, which spans by positive covariance, and taking small neighborhoods.
Use \(y(d)=\sum_j d_j y_j\).
Fix \(A_0\) sufficiently large in terms of \(C_1,r_0\) and the fixed systems, before fixing \(B_2,D_2\) in (4).
In the basis draw for (5) choose one bounded difference \(d\) with the coefficient list \(e_l=\sum_j d_j\Pi_o b^\delta_{jl}(\theta)\) having norm at least a constant times \(\delta\|\theta|_V\|\).
This is possible on the well-conditioned basis event by the scaled source bound (11) in the scaled realization.
For \(y=y(d)\), (6) shows that the norm \(R_{\rm in}=\|T_{a',b'}y\|\) for **every** such inner interval satisfies
\[
           R_{\rm in}\ge c n^{1/2-C_1}\delta \|\theta|_V\|,
                  \qquad R_{\rm in}/(2\pi N)\ge n^{r_0}
\]
in the range of (4), by increasing \(A_0\).
The constants may depend on the fixed period but the power does not.
The full norm of \(y\) and \(\|T_{0,1} y\|\) are bounded by \(n^{C_2}\) on the old tests and polynomial difference bound, using the scaled inverse bound.
The exponent \(C_2\) can be fixed in terms of \(B_2,D_2\) and the desired difference failure power, independently of the period.

Choose \(A,B_1>C_2+2\) in the frequency theorem and thereby fix \(\epsilon\).
Take an integer \(l_0>(C_2+2)/\epsilon\) and the successive nested intervals
\[
                 [i/(4l_0),\,1-i/(4l_0)],\qquad 0\le i\le l_0 .
\]
Take \(\alpha\) small enough for all neighboring pairs in the interval row argument, then choose the period.
For at least one adjacent pair the larger norm is at most \(n^\epsilon\) times the smaller, by multiplication of the ratios and the upper and lower bounds above.
Thus \(y/R_{\rm in}\) satisfies condition (2) of the frequency theorem for this pair and frequency \(R_{\rm in}/(2\pi N)\).
All frequency statements for the finite list are simultaneous.
In particular no choice of interval or coefficient depends on an untested additional conditional estimate.

Consequently the distance in that theorem is greater than \(\log n\).
The vector compared with the integer lattice has real coordinates \(\langle Z_i,d\rangle/(2\pi N)\), by (5).
Since \(|\sin(\pi x)|\ge 2\operatorname{dist}(x,\mathbb Z)\) for real \(x\), this yields
\[
             \sum_{i\in I}\sin^2\big(\langle Z_i,d\rangle/(2N)\big)
                         \ge c (\log n)^2 .
\]
Averaging over the basis draws gives the same bound up to constants in expectation over one difference.
Since \(1-|\psi(w)|^2=2\mathbb E\sin^2(\langle w,d\rangle/2)\), the product is at most \(\exp(-c'(\log n)^2)\).
The estimate holds for all frequencies in (4) on the **same** good history of old entries and differences.
Use the joint exceptional bounds for the old data and differences, including (6), the norm bound and the frequency theorem with exponent \(D_1\).
By Markov's inequality, outside summable failures of the old data, on the old tests the conditional exceptional probability over the differences is at most \(n^{-2D_2-2}\).
This proves (4).

<a id="smoothing"></a>
### The small minors

Put \(d_V=\dim_{\mathbb R}V,\ d_T=\dim_{\mathbb R}\mathcal T\).
For all last diagonals \(h\) in the fixed small ball and all \(\|u\|\le 2n^{a_0}\), choose \(E_0>0\) sufficiently large that the volume in \(\|v\|\le2n^{a_0}\) with
\[
                      F(P_h+u+v)\le 2n^{-E_0}
\]
is at most \(n^{-A_0d_V-6}\).
This follows from the uniform coefficient lower bound on translates and the [product sublevel estimate](Yin_C_F0186_v31.md#product-polynomial-sublevel) for independent uniforms in a cube containing this ball.
Indeed dilation of the unit cube by \(2n^{a_0}\) cannot decrease the largest coefficient, and increasing \(E_0\) pays any fixed polynomial volume factor.

Add an independent real isotropic Gaussian in \(\mathcal T\) of coordinate standard deviation \(n^{-B_2/2}\).
Take \(B_2\) large after fixing \(E_0,a_0,A_0\).
Except on a Gaussian event of probability \(O(n^{-10})\), the added vector has norm at most \(n^{-B_2/3}\).
On the original ball of radius \(n^{a_0}\), the resulting change in \(F\) is at most \(n^{-E_0}\) by its fixed polynomial degree.
For the smoothed conditional joint density \(p(u,v)\) and its marginal \(p_U(u)\) we have
\[
             p(u,v)\le C n^{A_0d_V}p_U(u)+n^{-D_4}                      \tag{7}
\]
for any desired fixed \(D_4\), taking \(D_2\) sufficiently large after \(B_2,D_4\).
To see this, in Fourier inversion in the \(V\) variables the transform at fixed \(u\) has modulus at most \(p_U(u)\).
Use this bound up to radius \(n^{A_0}\).
For the remaining integral invert also in the \(U\) variables, use (4) in the joint ball of radius \(n^{B_2}\), and integrate the Gaussian tail outside it.
The first error costs at most \(C n^{B_2 d_T-D_2}\) and the tail is smaller than every inverse power.
This proves (7), also with a trivial marginal when \(U=0\).
In particular there is no need to condition on exact values of polynomial outputs.

Integrate (7) on the enlarged sublevel set in the two balls of radius \(2n^{a_0}\), choosing \(D_4>a_0d_T+8\).
The first term costs \(O(n^{-6})\) by integrating the marginal, the second \(O(n^{-7})\).
Thus the original event \(F(S)\le n^{-E_0},\ \|S-P_h\|\le n^{a_0}\) has conditional probability \(O(n^{-6})\) for old data satisfying the indicated tests and \(h\) in the small ball, after including the Gaussian error.
Summing and then using eventual validity of the tests proves (2).

<a id="rank"></a>
## Positive singular values and the law on the whole sequence

On even sizes (1) follows from the prefix theorem at codimension zero.
At every odd size the actual tuple is admissible almost surely, so its nullity is at least \(k\).
By (2) and Schur elimination it is at most \(k\) almost surely eventually.
When \(p>k\) the last-site minor bound and the polynomial norm bound on \(S\) give a polynomial lower bound on its smallest positive singular value.
Indeed the product of its \(p-k\) largest singular values dominates every minor modulus of that order by exterior powers.
If \(p=k\) there is no nonzero singular value in \(S\).
The full matrix is the product of two invertible block triangular factors around \(\operatorname{diag}(P(W),S)\), with norms of those factors and their inverses bounded polynomially.
Their off-diagonal terms are products of a true border and \(P(W)^{-1}\).
Multiplication by invertible matrices changes each singular value by factors between the reciprocal inverse norms and the norms of the multipliers, by rank approximation on both sides.
This proves (1) almost surely eventually with a deterministic exponent.
Apply it to independent sizes to get summability of the marginal failures by the second Borel–Cantelli lemma.

For (3) it remains to control powers of the small singular logarithms beyond a bounded number of entries.
The following argument also covers an arbitrary triangular extension of singular blocks.
Use the [fixed triangular factorization](Yin_C_F0385_v15.md#blocks).
For each noisy strict diagonal block the [intermediate singular-value estimate](Yin_C_F0187_v32.md#statement) gives \(s_i\ge c i/N\) in increasing order for \(i\ge C_1\log N\), almost surely eventually on all sizes irrespective of parity.
Replace the first \(\lceil C_1\log N\rceil\) values in that singular-value decomposition by one.
This gives an invertible block whose inverse has bounded normalized positive singular log moments of every fixed order, by comparison with the integral of a power of \(1+|\log x|\) on \((0,1)\).
Leave the other blocks unchanged.
The resulting triangular inverse is a fixed sum of products of these inverses and affine entries with the [input positive log bounds](Yin_C_F0393_v1.md#proof).
The [sum and product inequalities](Yin_C_F0187_v32.md#triangular) give bounded normalized positive singular log moments of every order for this inverse, also after restoring the fixed changes of channel basis.
Thus the modified full matrix has bounded normalized negative singular log moments of every order.
It differs from the original in rank at most \(C_2\log N\).

In increasing order, every original singular value with index greater than the rank cost dominates the modified value at that index less the rank cost, by singular-value interlacing.
Among the initial \(O(\log N)\) values every positive one has negative log at most \(C\log N\) by (1).
The normalized contribution of any fixed power over these indices tends to zero.
This bounds the normalized moments over all positive values for every power, also for the positive logs by the affine input bounds.
Using a higher power gives uniform integrability of each smaller one.
Intersect the events for positive integer powers.
The [weak singular limit](Yin_C_F0397_v1.md#weak) and [absence of a free kernel](Yin_C_F0385_v17.md#statement) now give (3) by truncation, since only \(k_N=O(1)\) zeros are omitted.
This uses a single event for weak convergence and for the countable moment bounds, so it applies to the whole indicated class.

## Current assessment

[Selected decision](#decision-nullity-reviewed)

## Assessment history

### Decision nullity-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:01 |
| status | open |
| reason | The last-site comparison combining the fixed rank test with the two frequency ranges and the positive singular conclusions awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nullity and singular laws](#statement) | All fixed inputs and couplings, the polynomial inverse bound on positive singular directions, minors and convergence of logarithmic tests. |
| argument | [Final star](#argument) | Whole proof starting from the witness and the conditional Fourier estimate. |
| support | [Neighboring intervals](#intervals) | Simultaneous test on the source differences, choice of period, scale and frequencies and return to old data. |
| support | [Small minors](#smoothing) | Gaussian smoothing in the supported real space and the conditional determinant bound. |
| support | [Ranks and logarithms](#rank) | Schur elimination, summability, modifications of triangular factors and interlacing. |
| support | [singular evaluations of an affine denominator](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sizes for rational evaluation. |
| dependency | [polynomial inverse bound](Yin_C_F0604_v1.md#statement) | Input conventions and old inverse and norm bounds. |
| dependency | [minimum nullity over admissible odd substitutions](Yin_C_F0612_v1.md#statement) | Algebraic minimum, bound and spaces of admissible tuples. |
| dependency | [last-site Schur complement](Yin_C_F0607_v1.md#statement) | Schur complement at the actual normalization. |
| dependency | [finite odd witness](Yin_C_F0612_v1.md#argument) | Witness at zero last diagonal with a regular prefix. |
| dependency | [translate argument](Yin_C_F0607_v1.md#rank) | Uniform polynomial coefficient lower bound on each translate. |
| dependency | [scaled systems](Yin_C_F0608_v1.md#counts) | Norm and inverse bounds including the scaled systems. |
| dependency | [paired matrices](Yin_C_F0607_v1.md#symbols) | Ordered observation of a pair of entries. |
| dependency | [scaled realization](Yin_C_F0607_v1.md#gscale) | Source floor and the projected diagonal expectation. |
| dependency | [two-orientation frequency estimate](Yin_C_F0609_v1.md#statement) | Frequency range, exponents, subspaces and joint exceptional probability. |
| dependency | [interval row argument](Yin_C_F0609_v1.md#spread) | Interior and crossing estimates for a projected state. |
| dependency | [whole-vector Fourier argument](Yin_C_F0396_v1.md#fourier) | Averaging a bounded basis of raw differences. |
| dependency | [product sublevel estimate](Yin_C_F0186_v31.md#product-polynomial-sublevel) | Real polynomial small sublevels on uniform cubes. |
| dependency | [fixed triangular factorization](Yin_C_F0385_v15.md#blocks) | Strict flag with arbitrary extensions. |
| dependency | [intermediate singular-value estimate](Yin_C_F0187_v32.md#statement) | All-size linear lower bound above logarithmic indices. |
| dependency | [input positive log bounds](Yin_C_F0393_v1.md#proof) | Positive log power control. |
| dependency | [sum and product inequalities](Yin_C_F0187_v32.md#triangular) | Singular lists of sums and products. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Weak comparison on all sizes. |
| dependency | [absence of a free kernel](Yin_C_F0385_v17.md#statement) | Free injectivity from the tuple. |

### Decision nullity-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:10 |
| status | proved |
| reason | The independent review confirms the existence and size of the witness, the frequency bounds in the required order, the smoothing argument on both subspaces and the passage to summable rank failures. The positive singular sums have their original normalization after omitting the zeros. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nullity and singular laws](#statement) | All fixed inputs and couplings, the polynomial inverse bound on positive singular directions, minors and convergence of logarithmic tests. |
| argument | [Final star](#argument) | Whole proof starting from the witness and the conditional Fourier estimate. |
| support | [Neighboring intervals](#intervals) | Simultaneous test on the source differences, choice of period, scale and frequencies and return to old data. |
| support | [Small minors](#smoothing) | Gaussian smoothing in the supported real space and the conditional determinant bound. |
| support | [Ranks and logarithms](#rank) | Schur elimination, summability, modifications of triangular factors and interlacing. |
| support | [singular evaluations of an affine denominator](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sizes for rational evaluation. |
| dependency | [polynomial inverse bound](Yin_C_F0604_v1.md#statement) | Input conventions and old inverse and norm bounds. |
| dependency | [minimum nullity over admissible odd substitutions](Yin_C_F0612_v1.md#statement) | Algebraic minimum, bound and spaces of admissible tuples. |
| dependency | [last-site Schur complement](Yin_C_F0607_v1.md#statement) | Schur complement at the actual normalization. |
| dependency | [finite odd witness](Yin_C_F0612_v1.md#argument) | Witness at zero last diagonal with a regular prefix. |
| dependency | [translate argument](Yin_C_F0607_v1.md#rank) | Uniform polynomial coefficient lower bound on each translate. |
| dependency | [scaled systems](Yin_C_F0608_v1.md#counts) | Norm and inverse bounds including the scaled systems. |
| dependency | [paired matrices](Yin_C_F0607_v1.md#symbols) | Ordered observation of a pair of entries. |
| dependency | [scaled realization](Yin_C_F0607_v1.md#gscale) | Source floor and the projected diagonal expectation. |
| dependency | [two-orientation frequency estimate](Yin_C_F0609_v1.md#statement) | Frequency range, exponents, subspaces and joint exceptional probability. |
| dependency | [interval row argument](Yin_C_F0609_v1.md#spread) | Interior and crossing estimates for a projected state. |
| dependency | [whole-vector Fourier argument](Yin_C_F0396_v1.md#fourier) | Averaging a bounded basis of raw differences. |
| dependency | [product sublevel estimate](Yin_C_F0186_v31.md#product-polynomial-sublevel) | Real polynomial small sublevels on uniform cubes. |
| dependency | [fixed triangular factorization](Yin_C_F0385_v15.md#blocks) | Strict flag with arbitrary extensions. |
| dependency | [intermediate singular-value estimate](Yin_C_F0187_v32.md#statement) | All-size linear lower bound above logarithmic indices. |
| dependency | [Input tails](Yin_C_F0393_v1.md#paths) | Pathwise positive power bounds on the letters under fixed laws. |
| dependency | [input positive log bounds](Yin_C_F0393_v1.md#proof) | Positive log power control. |
| dependency | [sum and product inequalities](Yin_C_F0187_v32.md#triangular) | Singular lists of sums and products. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Weak comparison on all sizes. |
| dependency | [absence of a free kernel](Yin_C_F0385_v17.md#statement) | Free injectivity from the tuple. |
| review | [Independent review](../audits/reviews/Yin_R_F0618_v1.md#finding) | Independent review of almost sure minimum nullity and logarithms of all positive singular values in the fixed-law model. |
