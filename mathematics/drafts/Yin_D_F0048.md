---
author: Yin
---

# Diagonal moment requirements for the physical support-difference argument

The [diagonal-support theorem](../claims/Yin_C_F0356_v6.md#decision-diagonal-support-reviewed) permits complex upper entries with dependent real and imaginary parts and a different positive support difference on each reducing block.
The scalar sum of squares and scalar drift on each block are the hypotheses of its [Dyson-root analysis](../claims/Yin_C_F0356_v5.md#dyson-roots).
The remaining moment question is how much integrability the diagonal flow actually needs for the ordinary limsup.

<a id="scalar-square-edge"></a>
## Censoring large diagonal coordinates on favorable dimensions

Keep the coefficient and support hypotheses and all finite moments for the strict upper laws.
As a first test, suppose the original diagonal laws have a finite common moment of order \(p>2\).
Choose \(\gamma>0\) so small that \(s=1/2-2\gamma>1/p\), and set \(b_N=N^{-\gamma}\), with \(\gamma<1/6\).
At each size replace any raw diagonal coordinate of magnitude exceeding \(N^s\) by zero.
Coupling through the original diagonals shows that the probability of changing even one entry is at most \(CN^{1-sp}\), which tends to zero and is summable along dyadic sizes.
The strict upper laws and their conditioning remain untouched.

In the [physical endpoint representation](../claims/Yin_C_F0356_v6.md#endpoints), use bounded neighborhoods of the two support points, sample the latent representation from the original law, and apply the censoring map afterwards at each site.
For large \(N\) it fixes all pre-sampled active endpoints.
Thus the active probability, the central binomial counts and their polynomial conditioning costs stay fixed, and the inactive residual may depend on \(N\).
The diagonal perturbation at every path state is deterministically \(O(N^{-2\gamma})=o(b_N)\).
The concentration of the fresh strict upper rows does not see this coordinate, and the [Dyson initialization and continuation](../claims/Yin_C_F0356_v6.md#upper-rows) use its size in the Schur equation without a centering requirement for the censored diagonal.
At the coarser scale \(b_N\), comparison with the diagonal-free matrix still gives \(O(b_N)\) for every site block of the central spectral projection.
The Bernoulli selector proof with moment order proportional to \(\log N\) retains arbitrary polynomial failure since \(b_N\log N\to0\).
The leakage of the smaller \(2a\)-window outside that projection is \(O((a+N^{-2\gamma})/b_N)=o(1)\) with \(a=N^{-31/32}\).
The [thin-window sampling and inertia estimates](../claims/Yin_C_F0356_v6.md#crossing) use this surviving positive mass and the bounds at \(a\); their block length \(\lceil N^{1/8}\rceil\) is unaffected.
These substitutions give a bound \(C_E N^{-1/4}+C N^{1-sp}\) for the original-law failure of the \(N^{-3}\) floor at each fixed real energy.
The [clipped logarithm](../claims/Yin_C_F0186_v40.md#determinant) on the original centered model then gives all-size convergence in probability, dyadic almost-sure convergence and the all-size almost-sure limsup.
This need not retain the \(N^{-1/4}\) failure rate for the original laws.
In particular only the bound on the physical diagonal blocks at the coarser scale, the selector concentration \(mN(Cb_N\log N)^{\lceil\log N\rceil}\), and the leakage \((2a+O(N^{-2\gamma}))/b_N=o(1)\) use its new exponent.
The endpoint inertia comparison uses the fine-scale dyadic counts from \(a\) to one, already available uniformly from the same weak block estimate.

At precisely two moments, the bound \(N\Pr\{|\zeta|>N^{1/2-2\gamma}\}\to0\) for fixed \(\gamma>0\) can fail.
For instance a symmetric tail comparable at infinity to \(1/(t^2\log^2 t)\) has finite second moment and makes this quantity grow at a positive polynomial rate up to logarithms.
At the second-moment endpoint the [slow raw cutoff and near-space energy argument](../claims/Yin_C_F0356_v7.md#energy-leakage) retain a small original modification probability while comparing the two matrices only on the current thin spectral subspaces.
Its exact original-law assertions and review status are recorded in the [fixed statement](../claims/Yin_C_F0356_v7.md#statement).

<a id="thin-energy-exception"></a>
## Real energies without any support difference

There is a separate full-sequence statement for every fixed Hermitian affine pencil \(H_N\) under the whole [finite-second-moment Wigner contract](../tasks/Yin_T_F0013_v1.md#contract), including zero diagonals, without the scalar sum-of-squares or positive support-difference hypotheses.
It allows an exceptional set of real energies that can contain a prescribed target.
The [mean-potential theorem](../claims/Yin_C_F0348_v1.md#statement) already gives a dimension-limsup comparison outside a polar set when the mean spectral measures converge to the target, as they do here by selfadjointness.
The following counting argument gives full-sequence convergence on its stated parameter set.

Let \(\bar\mu_N\) denote the mean empirical eigenvalue probability measure of the \(mN\)-dimensional Hermitian matrix, and for a fixed positive integer \(B\) put \(r_N=N^{-B}\).
Consider bad centers \(t\in\mathbb R\) satisfying \(mN\,\bar\mu_N([t-r_N,t+r_N])>N^{-2}\).
Choose a maximal collection of such centers with pairwise distances \(>2r_N\).
The closed mass intervals of the selected centers are disjoint, and every such interval has mass \(>1/(mN^3)\).
The procedure therefore stops with at most \(mN^3\) centers, and their intervals of radius \(2r_N\) cover all bad centers.
For \(s>4/B\) the sum of the \(s\)-powers of the covering diameters, over \(N\ge n\), is at most \(C_{s,m}\sum_{N\ge n}N^{3-Bs}\to0\).
Thus the set bad infinitely often for this \(B\) has Hausdorff dimension at most \(4/B\).
The intersection \(\mathcal E\) of these limsup sets over all positive integers \(B\) has Hausdorff dimension zero.
This deterministic exceptional set depends only on the size-wise marginal laws and the chosen Hermitian pencil.

For each fixed \(t\notin\mathcal E\), there is a fixed \(B=B(t)\) such that at every sufficiently large \(N\),
\[
 \Pr\{s_{\min}(H_N-t)\le N^{-B}\}
 \le mN\,\bar\mu_N([t-N^{-B},t+N^{-B}])\le N^{-2}.
\]
The first inequality uses selfadjointness to identify the least singular value with the distance to the finite spectrum.
These failures are summable over all \(N\).
If the free logarithm is finite, the [polynomially clipped logarithm](../claims/Yin_C_F0186_v40.md#determinant) at this fixed \(B\) converges to it almost surely under every coupling and eventually coincides with the ordinary logarithm.
At a free target of minus infinity the fixed-clip upper bound already gives full-sequence convergence in the extended sense.
For a finite target, applying the full-sequence conclusion also to the independent coupling gives summability of every fixed positive absolute log-deviation probability by the second Borel--Cantelli lemma.
The polynomial exponent and probability-one event may depend on the prescribed energy.

The [odd-dimensional skew example](../claims/Yin_C_F0356_v5.md#pauli) has zero as an exact eigenvalue in every odd dimension and a finite free logarithm there.
Thus full-sequence convergence really can fail at a particular energy, and this zero-dimensional exception result does not settle the limsup there.
For a general nonselfadjoint pencil the least singular value need not be the distance to its spectrum, so the interval-count step does not extend to it.

<a id="offdiagonal-at-zero"></a>
## The exceptional energy zero for off-diagonal channel matrices

The [nonisolated two-channel Dyson example](../claims/Yin_C_F0356_v5.md#pauli) can nevertheless be resolved at its prescribed energy zero.
Its matrix with the two Pauli coefficients has upper-right block \(L_N=W_1-iW_2\), lower-left block \(L_N^*\) and zero diagonal channel blocks.
The singular values of this Hermitian dilation consist of two copies of the singular values of \(L_N\), including zeros.
The same normalized spectral identity holds for the absolute value of the free dilation by polar decomposition in the finite tracial algebra.
Thus its normalized ordinary determinant and free logarithm at zero coincide exactly with those of the scalar affine polynomial \(x_1-i x_2\).
The [scalar affine theorem](../claims/Yin_C_F0186_v11.md#statement) gives the F0013 limsup at this point for every permitted complex Hermitian finite-variance law, including zero diagonals.
For independent real symmetric inputs, [rank-one elimination](../claims/Yin_C_F0353_v2.md#statement) also gives the all-dimension convergence in probability and dyadic almost-sure convergence at this energy.
The argument uses the two separate fixed off-diagonal colors of the pencil without assuming that their combination is a Wigner matrix.

This same dilation explains the difficulty of resolving *all* prescribed centers without a sign condition.
For any square affine pencil \(L=b+\sum B_jx_j\), form \(\mathcal H(L)=\left(\begin{smallmatrix}0&L\\L^*&0\end{smallmatrix}\right)\), an affine Hermitian pencil in the same selfadjoint Wigner inputs.
Each variable coefficient has trace zero, so every real linear combination and every diagonal-support difference has trace zero on the full displayed channel space.
The finite identity \(|\det\mathcal H(L_N)|=|\det L_N|^2\) and its normalized free version reduce the unrestricted F0013 question exactly to the prescribed center zero of these Hermitian dilations.
Some specific examples may admit further reducing decompositions or previously proved smaller off-diagonal blocks.
For an unrestricted off-diagonal coefficient block the dilation supplies no new bottom-log estimate.
Translating the scalar drift puts zero at any prescribed real energy; the exceptional energy sets cannot be required to be common to all coefficient tuples even for the full-sequence statement.

<a id="skew-border"></a>
## Three new coordinates at zero for the alternating sign pencil

The [finite-field count](../claims/Yin_C_F0376_v1.md#statement) bounds the probability of excess exact real nullity in either physical parity for the three-channel alternating pencil with genuine independent fair signs and zero diagonal.
At zero its free Dyson solution \(iI/\sqrt2\) is isolated, even though no positive diagonal support difference exists.
Appending three physical coordinates to a simple odd kernel yields a cubic in the new signs, and the [disjoint-coefficient estimate](../claims/Yin_C_F0376_v2.md#cubic) bounds the resulting ratio of the even determinant to the old nonzero singular product.
The ratio alone leaves the old bottom product unconstrained.
The [full comparison](../claims/Yin_C_F0376_v2.md#gap) first controls this product by selecting a growing singular gap and filling its low directions on true physical sites.
For residue two the proof uses the determinant of a codimension-one even minor of the next odd prefix and then resumes with the complete original odd matrix.
The resulting [ordinary-log statement and selected assessment](../claims/Yin_C_F0376_v2.md#statement) concern this sign model at the prescribed zero.
The argument gives a sublinear total loss in the logarithm and leaves a polynomial individual least-value bound unresolved.
Extending the proof past the cross-product coefficients requires verifying transversality for low vectors and recovering sufficiently many off-site inverse entries from the new-coordinate quadratic forms.
Neither condition follows from the trace-zero property of a general channel pencil.

<a id="skew-border-moments"></a>
## Moment thresholds for the alternating comparison

The [ordinary fourth-moment extension](../claims/Yin_C_F0376_v3.md#statement) treats arbitrary real upper entry laws of finite fourth moment and arbitrary centered real diagonal laws of finite second moment.
Its [common cutoff](../claims/Yin_C_F0376_v3.md#common) handles all the selected prefixes with a single raw-law failure.
For an overlapping full-rank real coefficient array and fixed alternating drift, the [drifted zero-height root and original-coordinate comparison](../claims/Yin_C_F0376_v5.md#statement) give the applicable coefficient-dependent free value and the finite-moment proof at its selected assessment.

<a id="skew-subfourth"></a>
## Rare large edges tested on the actual low subspaces

Consider that whitened three-channel alternating model with any fixed common upper moment \(s>4-1/48\), still taking the centered independent diagonal laws only to have finite second moments.
For \(s\ge4\) the preceding fourth-moment result applies, so take \(4-1/48<s<4\).
The [sub-fourth physical estimate](../claims/Yin_C_F0374_v3.md#statement) applies at zero because the [explicit root](../claims/Yin_C_F0376_v5.md#dyson) has strictly positive definite imaginary part.
For the moving \(o(1)\) prefix drift, the Schur equation, the isolation annulus and the strict imaginary-part margin tolerate the same deterministic shift as in the [fourth-moment application](../claims/Yin_C_F0376_v5.md#spread).
Only the diagonal needs censoring for that local estimate.
Choose the slow cutoff with the factor-two reserve and charge the full original diagonal event once for all \(n\le M\le N\), just as for the original fourth-moment comparison.
The native high-confidence event on the censored diagonal is unioned over \(k=4\lceil N^{1/25}\rceil\) prefix sizes.
Hence the true initial count and the true prefixwise site mass of every unit low vector are still \(O(Mt)\) and \(O(M^{-31/32})\) respectively, with the latter at the smallest tested window.
The original operator norm can now grow, so it needs a separate treatment in the transverse and inverse estimates.

Put \(\gamma_0=(4-s)/2<1/96\) and choose \(\gamma_0<\gamma<1/96\).
On the full array mark every upper edge in every color of raw magnitude greater than \(T=\sqrt n/\log^3(N+3)\).
Their total mean is \(O_s(N^{\gamma_0}\log^{3s}N)\).
The factorial-moment tail of the independent Bernoulli flags gives at most \(N^\gamma\) affected sites outside arbitrary polynomial failure, allowing a harmless fixed factor two.
Each site's mean incident flag count is \(O(N^{-1+\gamma_0}\log^{3s}N)\), so a fixed sufficiently large incident cap holds simultaneously outside \(O_D(N^{-D})\).
Also the probability that any upper raw entry exceeds \(N^{1/2+\beta}\), \(\beta=1/128\), is \(O(N^{\gamma_0-s\beta})\), which decays polynomially because \(\gamma_0<1/96\) and \(s\beta>3/128\).
Let \(\Delta\) be the actual normalized alternating contribution from the marked entries, restricted as needed to any prefix.
Its operator norm is \(O(N^\beta)\) by the block row and column sums and its range and initial space are supported on the marked site set \(S\).
For every unit vector \(v\) in the true low space of any prefix, its actual mass bound therefore gives
\[
  \|\Delta v\|\le C N^\beta\|\mathbf1_S v\|
    \le C N^{\beta+(\gamma-31/32)/2}=o(1).
\]
This tests the possibly large perturbation on the original low vector, whose location can depend on all the flags and their weights.
It requires no independence between the vector and the flags.

To derive a channel gap without applying Anderson's fourth-moment theorem to an infinite-fourth-moment input, fix a constant raw cutoff \(R\).
Split the normalized upper entry into its centered fixed core \(|\xi|\le R\), its centered middle \(R<|\xi|\le T\), and the rest, with zero diagonals in these three parts.
The norm of the mean of the marked tail is \(O(\sqrt N T^{1-s})=o(1)\) by the \(s\)-moment.
The original diagonal contributes \(o(1)\) uniformly on the same global cutoff event.
For the whitened model the fixed-core standard deviations converge to one as \(R\to\infty\), uniformly over the finitely many colors.
In the free realization the test on each pure channel is a stacked pair of fixed linear combinations of free semicirculars with scalar drifts.
Multiplying each coefficient column by its fixed-core standard deviation changes this stacked operator by \(o_R(1)\) in norm, uniformly in the test channel, as the coefficients are fixed and every standard semicircle is bounded.
The [free gap for the original covariance](../claims/Yin_C_F0376_v5.md#spread) is therefore retained with a fixed margin for all sufficiently large fixed \(R\).
At that fixed cutoff Anderson's theorem applies to each centered bounded law after division by its positive standard deviation.
The same upper-edge and stacked-minimum Efron--Stein tests, now with bounded constants depending on \(R\), give \(O_R(1/M)\) failure for the fixed-core norm and uniform channel gap at each prefix after the finite channel net.
The deterministic prefix rescaling and drift stay bounded and converge.

To make the middle operator small, put \(v_R=\max_c\mathbb E[|\xi_c|^2 1_{|\xi_c|>R}]\), tending to zero.
For each color use an independent copy \(H'\) of its centered middle full matrix \(H\).
Convexity of the Schatten norm to power \(2\ell\) and Jensen give \(\mathbb E\operatorname{Tr}H^{2\ell}\le\mathbb E\operatorname{Tr}(H-H')^{2\ell}\).
The comparison on the right is symmetric even if the original upper law is asymmetric, has variance at most \(2v_R/N\) per independent edge and normalized amplitude \(O(\log^{-3} N)\).
When \(v_R>0\), divide by \(\sqrt{2v_R}\), take \(\ell=\lceil\log^2(N+3)\rceil\), and apply the [even closed-walk shape comparison to GOE](../claims/Yin_C_F0373_v5.md#core-norm).
Its hypotheses are exactly variance at most \(1/N\), zero diagonal, symmetry and bound \(u_R=O_R(\log^{-3}N)\); \(N u_R^2\ge1\) for the chosen bound and \(u_R\sqrt\ell\to0\).
The \(2\ell\)-th root of the normalized trace moment of the divided matrix is at most \(2+o_R(1)\).
Markov gives \(\|H\|\le 3\sqrt{2v_R}\) except with arbitrary polynomial failure, simultaneously on all prefixes by compression of the full matrix.
For \(v_R=0\) the middle is identically zero.
First choose \(R\) so large that these operator errors, summed against the fixed coefficients, are smaller than a fixed fraction of the retained pure-channel gap.
For each true low unit vector \(v\), the displayed \(\|\Delta v\|\) bound and these operator comparisons give a small residual for \(v\) under the bounded fixed-core alternating matrix with the same deterministic drift.
Its norm is bounded and it has a fixed pure-channel gap, so \(v\) has distance at least a constant from each \(e\otimes\mathbb R^M\) as in the earlier full-channel proof.
This gives the required original projected covariance for all low vectors while allowing the true matrix norm \(O(N^\beta)\).

The low-rank perturbation must also be accounted for before invoking the inverse commutator.
For a balanced split, the uncentered upper part with \(|\xi|\le T\) has squared cross Hilbert--Schmidt norm \(\ge cM\) with exponentially small failure uniformly in the split.
Indeed one original edge vector has positive probability of lying in a fixed bounded input box on which its projected axial vector has norm \(\ge b>0\); such a box exists since \(WW^\mathsf T=I\) and the raw covariance is the identity.
On this event none of that edge's colors is omitted for large \(N\).
Independent edges give exponential cost \(e^{-cM^2}\), compared with at most \(2^M\) splits.
The same unmarked core has bounded operator norm by the fixed-core and middle bounds and the \(o(1)\) mean correction.
Its cross block therefore has \(cM\) singular values above \(c\); the marked contribution has rank \(O(N^\gamma)\) and preserves this macroscopic count for the true block.
When \(G\) is the inverse or the odd pseudoinverse of the true prefix \(K\), the [inverse commutator identity](../claims/Yin_C_F0376_v2.md#cubic) now loses a factor \(\|K+uu^\mathsf T\|^2=O(N^{2\beta})\) in the odd case, or \(\|K\|^2\) in the even case.
It still gives \(cM\) singular values of \(G_{BC}\) of magnitude at least \(cN^{-2\beta}\), after all bounded-rank corrections and the \(O(M^{1/2})\) deletions.
The original cubic coefficient contradiction would approximate this cross block by a rank-\(54\) matrix with error \(O(M^{-3/2})\); the quadratic one would bound its entire norm by \(O(M^{-1})\).
Both are smaller than \(cN^{-2\beta}\).
Thus the same disjoint raw coefficient thresholds and the same original conditional matching estimates apply.

The truncated gap fill only requires a polynomial guard for the auxiliary corner and new columns.
If \(t_r<N^{-Ah} t_{r+1}\) then \(t_r(1+t_{r+1}^{-1})\le N^{-Ah}(1+C N^\beta)\), so changing one fixed constant in the complementary-inverse exponent still makes the relative perturbation \(N^{-(A-C)h}\).
The projected volume costs \(N^{-Ch}\), and products of \(O(h)\) upper norms \(O(N^\beta)\) still cost at most \(N^{C'h}\); the old truncated inverse is used just once.
The three parity remainders and conditional failure exponents remain as in the fourth-moment proof.
In transferring a fixed lower log clip from old to full size, a polynomial upper norm guard now gives total variation \(O_d(\log N)\), costing \(O(k\log N/N)\) under rank interlacing.
The weak singular and positive-log limits continue to apply on the original finite-variance laws.
Every extra exceptional probability above tends to zero and is dyadically summable, with the slow diagonal exception paid only once.
These estimates give a sub-fourth extension on the stated range; the weak-scale sitewise physical theorem for the true prefix still limits how far this argument reaches.

<a id="skew-coarse"></a>
## Positive bulk sampling above the initial tail rank

Use a native model of size \(M\), with a finite fixed set of coefficient matrices, independent fixed complex Hermitian Wigner colors and some common upper moment \(2<s<4\).
The original real diagonals have two moments.
Suppose the fixed physical Dyson root at the target is isolated, invertible and has strictly positive definite imaginary part.
Write \(\gamma_0=(4-s)/2\) and take any fixed \(\gamma_0<\delta<1\).
At heights \(\eta\ge M^{-1+\delta}\) one can sample the resolvent on the tail endpoints at their actual density, using two successive independent coordinate selectors and the small off-diagonal entries before restoration.
Here are the quantitative details.

For even \(q\ge C\log M\), let \(H_i\ge0\), \(\max_i\|H_i\|\le L\), \(\|\sum H_i\|\le V\), acting in dimension \(O(M)\).
For independent Bernoulli selectors \(\epsilon_i\) of mean \(p\), \(S=\sum\epsilon_iH_i\) satisfies
\[
  \big\|\|S\|\big\|_{L^q}\le C(pV+qL).
\]
Indeed symmetrize with independent copies \(\epsilon'_i\), then insert independent fair signs on the differences.
The [matrix sign moment estimate](../claims/Yin_C_F0356_v1.md#negative-sites) gives, conditional on both selector lists, the norm moment bound \(C\sqrt q\|\sum_i(\epsilon_i-\epsilon'_i)^2H_i^2\|^{1/2}\) (the dimension factor to power \(1/q\) is bounded).
Since \(H_i^2\le L H_i\), the variance term is at most \(L\|S+S'\|\), with \(S'\) the copy.
If \(x=\|\|S\|\|_{L^q}\), Jensen and Minkowski now give \(x\le pV+C\sqrt{q L x}\), proving the estimate.
This statement also applies to scalar row squared lengths and to a site selector that keeps its whole fixed channel block.

Consider a deterministic block matrix \(A\) of zero diagonal blocks, operator norm at most \(C/\eta\), row and column sums of squared block norms at most \(C/\eta\), and maximum block norm \(\mu\).
For a Bernoulli site projection \(P\) of density \(p\) one has
\[
 \big\|\|PAP\|\big\|_{L^q}
    \le C\big(p/\eta+\sqrt{pq/\eta}+q\mu\big).                    \tag{5}
\]
To see this take a random fair partition independent of everything into \(B,C\).
The identity \(PAP=4\mathbb E_{B,C}P_B P A P P_C\) holds since the diagonal blocks vanish.
For each fixed partition the two site projections on opposite sides have independent draws, so it suffices by Jensen to estimate their rectangular mask.
For the selected columns \(P_C P\), use the selector estimate on \(A_{.j}A_{.j}^*\) to bound the \(L^q\)-norm of \(\|AP_C P\|^2\) by \(C(p/\eta^2+q/\eta)\).
For each row, apply the scalar selector estimate to its squared block norms; the \(L^q\)-norm of the largest selected row squared length is at most \(C(p/\eta+q\mu^2)\), since the factor \(M^{1/q}\) is bounded.
Conditional on these columns, apply the selector estimate to the row-block Gram matrices, with operator bound the largest row squared length and sum bound \(\|AP_C P\|^2\).
A second expectation and the preceding two estimates give \(C(p^2/\eta^2+pq/\eta+q^2\mu^2)\) for the \(L^q\)-norm of the squared rectangular norm.
This proves (5), even for nonselfadjoint matrices.

Use the [independent base and flag experiment](../claims/Yin_C_F0374_v3.md#argument) now with \(T=\sqrt M/\log^5(M+3)\) and uncensored true tails.
Regard the native higher-cut diagonals as a common separate event under the slow second-moment cutoff in the eventual application.
The \(s\)-moment gives \(\rho_c\le C M^{-2+\gamma_0}\log^{5s}M\).
The bounded conditional base has centered variance tending to one and raw mean \(O(T^{1-s})\).
In the [row and root bootstrap](../claims/Yin_C_F0374_v1.md#continuation), the normalized row mean times the deterministic centered row bound divided by \(\eta\) is \(O(M^{\gamma_0-\delta}\log^{C_s}M)=o(1)\).
The linear mean error is smaller by a power.
Thus on the polynomial mesh, for any fixed \(D\), the physical base blocks are bounded, the near-zero-height base diagonals have \(\Im G_{ii}\ge cI\), and off-diagonal blocks are bounded by
\(\mu=O_D(\sqrt{\log M/(M\eta)}+\log^{-4}M)+O(M^{-c'}\log^{C_s}M)\).
This is \(o_D(1/\log M)\) uniformly over the stated small heights; above a fixed positive height the deterministic resolvent bound suffices.
Indeed the entrywise linear row estimate has the displayed first two terms when its moment order is \(C_D\log M\); deletion bounds its minor and the uniform front diagonal factor as in the bootstrap.
The normalized mean contribution to the linear form is \(O(T^{1-s}/\eta)\) at the lowest height, with negative exponent since \(\delta>\gamma_0\).
The initial and subsequent deterministic diagonal shift by \(o(1)\), if present, only adds \(o(1)\) to the diagonal Schur residual.

Conditional on the full base, the number of flag endpoints is at most \(M^\gamma\) with arbitrary polynomial failure for fixed \(\gamma_0<\gamma<\delta\), by the Bernoulli factorial bound.
Their actual set, conditional on its cardinality, is uniform across vertex subsets by simultaneous permutation invariance of all fixed-color edge flags, and independent of the base; this uses identical edge laws within each color.
Take \(p=2M^{\gamma-1}\).
A Bernoulli set of this density contains at least \(M^\gamma\) sites except with exponentially small probability on that scale.
Conditional on this count, a uniformly selected subset of any smaller fixed cardinality has the desired uniform law.
Operator norms of principal compressions and the selected squared row and column lengths are nondecreasing under inclusion, so the high-probability bounds for Bernoulli sampling pass to the true set \(S\) of flags without conditioning the base on the restored matrix.
For \(A=G-\operatorname{diag}(G_{ii})\) the resolvent operator bound and Ward's identity give the hypotheses above, including both row and column square sums.
Take \(q=C_D\log M\), so \(p/\eta=O(M^{\gamma-\delta})\) and (5) tends to zero.
Markov at a fixed multiple of this moment yields \(O_D(M^{-D})\) failure, simultaneously on the mesh after increasing \(C_D\).
Thus the off-diagonal compression has norm \(o(1)\); the individual maps to and from \(S\) are bounded uniformly by the scalar row sampling estimate above with the diagonal block separately allowed.
The positive imaginary-part lower bound on the base diagonals yields \(\Im G_{SS}\ge(c/2)I\).
The [exact range inverse identity](../claims/Yin_C_F0374_v3.md#restore) now restores the true arbitrarily large edges, with no bound needed on their singular values.
This proves the coarser original physical bound before restoring the slow diagonal cutoff.

<a id="skew-ten-thirds"></a>
## The terminal exponent budget for \(s>10/3\)

In the whitened full-rank real alternating model with fixed drift, take \(10/3<s<4\).
Choose \(\gamma_0<\gamma<\delta<\kappa<1/3\), \(2\kappa<\nu<1-\delta\), and \(\kappa<\alpha<(1-\delta)/2\).
These choices are possible since \(\gamma_0<1/3\).
Take \(h=\lceil N^\kappa\rceil,\ k=4h,\ n=N-k\).
The coarse physical estimate gives true site mass \(O(N^{-1+\delta})\) for the bottom window, and \(O(N^\delta)=o(h)\) singular values below its upper endpoint.
Use the same full-array flag at \(T=\sqrt n/\log^5(N+3)\).
At most \(N^\gamma\) endpoints and uniformly bounded incident degree hold with arbitrarily polynomial confidence.
The largest normalized upper is at most \(N^{1/8}\) outside \(O(N^{\gamma_0-s/8})\), a negative power since \(s/8>5/12\).
Thus on every true low unit vector \(v\) the marked operator obeys \(\|\Delta v\|\le C N^{1/8+(\gamma-1+\delta)/2}=o(1)\), since \(\gamma+\delta<2/3\).
The fixed-core comparison and the independent-copy symmetric middle bound of the [sub-fourth argument](../claims/Yin_C_F0376_v6.md#core-gap) transfer the transverse gap to these true low vectors.
The raw middle cutoff can be decreased to \(\sqrt n/\log^5N\); its divided maximal amplitude times \(\sqrt{\lceil\log^2N\rceil}\) still tends to zero.

For every fixed entry of a projected \(l\)-frame raw test, \(l=2,3\), the original real coefficients have squared sum bounded by a constant and maximum \(O(N^{-(1-\delta)/2})\).
Truncate each individual product of a coefficient with its original raw variable at \(1/\log N\).
By the \(s\)-moment the probability that any such product changes is at most \(N^{-(s-2)(1-\delta)/2+o(1)}\); the removed total mean is at most the same power times a power of \(\log N\), by summing the \(s\)-powers of the coefficients.
The centered bounded contributions have total variance \(O(1)\), so scalar Bernstein gives probability \(e^{-c\log^2N}\) for a raw test entry to exceed \(C\log N\) on this comparison.
This supplies a norm guard for the fixed-size projected matrix, without conditioning its original small-ball test on having passed a tail test.
The Fourier smoothing at \(\epsilon=N^{-\alpha}\) is within the cosine or characteristic-function range \(c N^{(1-\delta)/2}\).
A net of the \((l-1)\)-sphere at spacing \(c\epsilon/\log N\) now gives projected-frame failure
\[
  N^{-\alpha+o(1)}+N^{-(s-2)(1-\delta)/2+o(1)}.
\]
Both exponents in absolute value exceed \(\kappa\); in particular \((s-2)(1-\delta)/2>4/9\).
This permits \(O(h)\) predictable steps with polynomially decaying total failure.

Use \(N^\nu\) disjoint coefficients in the even and odd actual border steps, since deleting that many sites loses at most \(O(N^{\nu-1+\delta})=o(1)\) old kernel mass and rank \(o(N)\).
The bounded core still has \(cN\) fixed-size cross singular values and the marked rank is \(O(N^\gamma)\).
The true bounded-by-\(O(N^{1/8})\) norm gives \(cN\) inverse cross singular values at least \(cN^{-1/4}\).
The previous \(O(N^{-3/2})\) cubic and \(O(N^{-1})\) quadratic contradiction errors are smaller.
Matching on the original raw coordinates costs \(N^{-\nu/2+o(1)}\) per step, again with \(\nu/2>\kappa\).
The largest-gap argument absorbs the polynomial guard in its fixed inverse exponent, and all \(O(h)\) steps now have summable dyadic total failure in addition to the separately charged slow diagonal cutoff.
Finally \(h^3\log N=o(N)\) since \(3\kappa<1\).
This proves all the formerly needed numerical interfaces of the ordinary even, dyadic and full limsup comparison under \(s>10/3\).
The same grouped estimates require simultaneously more initial directions than the present marked-rank scale and a terminal \(o(N)\) gap loss; they do not prove the ordinary result at \(s=10/3\).

<a id="skew-above-two"></a>
## Above two upper moments using the true tail-resolvent energy and a preliminary trim

For the [full-rank real alternating model with drift](../claims/Yin_C_F0376_v5.md#statement), suppose the raw real upper laws have a common finite moment \(s>2\), with the original second diagonal moments.
Choose fixed \(0<\delta<\lambda<1\) such that \(\delta>\max(0,(4-s)/2)\), reducing to some \(2<s<4\) if necessary.
Use \(a=C_0 N^{-1+\delta}\), \(b=\lceil N^\lambda\rceil\), \(H=\lceil\log^2(N+3)\rceil\), \(n=N-4H\) and \(n_0=n-b\).
The old blocks are deterministic prefixes of size \(M\in[n_0,N]\), all normalized at \(N\).
The [coarse physical bound](../claims/Yin_C_F0374_v4.md#statement) allows the \(o(1)\) native drift shift and yields a true low-space site mass \(O(a)\) and count \(O(Nt)\) on \(a\le t\le1\).
Take the low base cutoff of its proof in common raw units \(T=\sqrt{n_0}/\log^5(N+3)\), comparable to every native value with ratio tending to one.
The row mean, variance, maximal size, flag density and all strict exponents in that proof still hold uniformly; use its full independent conditional base and the genuine original tail draws on a single auxiliary array for this target.
Pay for the original diagonal restoration once, choosing the slow cutoff with a factor-two reserve, and union the arbitrary polynomial local failures over at most \(N\) prefixes.

For each prefix at height \(a\), let \(S\) be that prefix's flagged site set, \(\Delta=E V E^*\) the actual Hermitian replacement from the bounded conditional base on those sites and \(R=E^* G^0 E\) the base resolvent compressed to them.
Here \(E\) is the isometric site inclusion.
The [two-sided restriction proof](../claims/Yin_C_F0374_v4.md#sampled) gives \(\|R\|\le C\) and \(\Im R\ge cI\) on the same good base and flag samples, with constants uniform over the chosen prefixes.
For an empty \(S\) the following correction vanishes.
The exact true compressed resolvent is \(Q=(R^{-1}+V)^{-1}\), by the resolvent identity (multiply on the left by \(I+RV\)).
One has \(\|R^{-1}\|\le1/c\) and \(-\Im R^{-1}=R^{-*}(\Im R)R^{-1}\ge c\|R\|^{-2}I\), so \(\|Q\|\le C^2/c\) since \(V\) is Hermitian.
Expanding \(V=Q^{-1}-R^{-1}\) on both sides gives
\[
 V Q V=V-R^{-1}+R^{-1}Q R^{-1}.
\]
Taking imaginary parts, the first term disappears, and the other terms are bounded in norm independently of all tail amplitudes.
This yields \(\|V(\Im Q)V\|\le C'\).
The true low projection \(P=\mathbf1_{[-a,a]}(iK)\) satisfies \(P\le2a\Im G\) for the corresponding true full resolvent \(G\).
Consequently \(\|\Delta P\|^2=\|\Delta P\Delta\|\le 2a\|V(\Im Q)V\|\le C a\), with no lower bound on \(s-2\) beyond positivity in the required coarse local theorem.
The same reasoning applies to the actual scaled prefix by multiplying the native height by the deterministic scale factor.
This uniform estimate on the whole low space is stronger than summing the pointwise mass bounds over all flagged sites.

To transfer pure-channel transversality, subtract the actual marked entries from the true matrix.
Compared to the independently sampled base, their net replacement differs only by the base entries at flagged edges, each normalized size \(O(\log^{-5}N)\).
The maximum incident flag degree is bounded by a fixed constant with arbitrary polynomial failure, because its mean is \(O(N^{-1+\gamma_0}\log^{5s}N)\), \(\gamma_0=(4-s)/2<1\).
Their entire operator norm is \(o(1)\); the deterministic raw tail mean produces \(O(\sqrt N T^{1-s})=o(1)\).
The fixed-\(R\) norm and spectral gap, and small middle in the [independent-copy comparison](../claims/Yin_C_F0376_v6.md#core-gap), only require fixed bounded cores and finite variance for the middle; its bounded upper cutoff times the square root of the trace moment order still tends to zero.
Thus any true \(a\)-low unit vector has small residual in the bounded fixed core, uniformly for the \(g\) original colors and the scalar drift, by the \(\|\Delta P\|\) bound and the fixed small middle norm.
The fixed-core channel gap and bounded norm give the original uniform transverse covariance for this true low space.
Its \(O_R(1/M)\) per-prefix failure sums to \(O_R(b/N+H/N)=o(1)\), dyadically summable.
The whole true matrix and all prefixes have the coarse polynomial guard \(O(N^2)\) outside \(O(N^{-3})\) by Frobenius Markov on the full array.
The bounded unmarked part has \(cN\) cross singular values above \(c\) for any balanced split by the [bounded-box edge count](../claims/Yin_C_F0376_v6.md#cross).
Marked entries change rank by \(O(N^\gamma)=o(N)\) for any \(\gamma_0<\gamma<1\), so the true cross block retains this count.
Auxiliary comparisons only establish actual old-block properties; those properties and previously revealed columns are all that the subsequent original-site tests condition on.

To reduce the number of untested bottom values at the terminal prefix \(n\), establish both
\[
 (3N)^{-1}\log p_{3n-j}(K_n)\longrightarrow u_{\rm white}
       \quad(j=H,\,2H)
\]
in probability and almost surely along the dyadics, where \(p_r\) is the product of the \(r\) largest singular values and \(K_n\) is the whitened real alternating prefix.
For each such \(j\), start at \(n_0\) with deficit \(3b+j\) from full rank.
By the coarse count, \(O(N^\delta)=o(b)\) values there are below \(a\).
The smallest retained value is therefore at least \(a\) on the guards.
For the retained log below a fixed clip \(d\) apply \(\int_a^d CNt\,dt/t=O(Nd)\).
For the clipped log itself, pad the \(n_0\)-prefix by zeros and compare to the full weak singular law: the rank difference and omitted factors cost \(O_d((b+H)\log N/N)=o(1)\) on the polynomial guard.
Taking the fixed-clip limit then \(d\downarrow0\) initializes the required lower bound at \(n_0\).
The same fixed clipping gives the final upper bound for both retained endpoints.

One new physical site moves the current deficit \(j'\ge H\) down by three, by gaining six singular factors while the ambient dimension increases by three.
More precisely let \(r=3M-j'\).
If fewer than \(j'/2\) old values are at most \(a\), old compression alone gives \(p_{r+6}(K_{M+1})\ge a^6p_r(K_M)\) for \(j'\ge12\).
Otherwise at least \(\lfloor j'/4\rfloor\) low real directions survive in each complement after removing the first \(r+3\) left and the first \(r\) right singular vectors of one measurably chosen real SVD.
For each real unit new channel \(e\), the adjoint of the raw column map to this surviving subspace sends a unit old test vector \(v\) to the concatenated original-color coefficients \(W^\mathsf T(e\times v_i)\) at each old site.
Its squared norm equals \(\sum_i\|e\times v_i\|^2\ge c\) uniformly on the low subspace; the row map differs by sign and uses the same true fresh column.
Min--max therefore gives at least \(\lfloor j'/4\rfloor\) singular values at least \(c'\) for either projected raw map, separately.
The [finite-variance projected-row bound](../claims/Yin_C_F0186_v41.md#flattening) for the independent fixed-color coordinates (equivalently the [weighted projection argument](../claims/Yin_C_F0187_v10.md#finite-variance-projected-row)) gives norm at least \(c''\sqrt{j'/N}\) on each normalized observation at fixed \(e\), outside \(C e^{-c j'}\) conditional failure.
Indeed its orthogonal projection on the input right singular space of that rank has this unnormalized square-root spread; the lower map singular values and \(N^{-1/2}\) provide the displayed normalization.
The fresh raw \(gM\)-vector norm exceeds \(N^2\) with conditional probability \(O(N^{-3})\) by the second moment.
On its complement the normalized projected block has operator norm \(O(N^{3/2})\); a mesh of the fixed two-dimensional real sphere at spacing \(N^{-4}\) preserves the floor, up to a constant.
Both left and right floors follow by a single union bound without assuming their independence.
Apply the [paired border product inequality](../claims/Yin_C_F0366_v1.md#statement) with \(a=b=3\) there, using its projections at the stated indices, to gain six retained values at cost \(N^{-C}\) on this same actual matrix, irrespective of the new diagonal.
The per-step failure is \(N^C e^{-cH}+O(N^{-3})\), summable after the \(b\le N\) sequential tests even along the dyadics.
After \(b\) additions the deficit is \(j\) and the total logarithmic cost is \(O(b\log N)=o(N)\).
This proves both retained lower bounds and positivity on the successful paths.
If \(t_1\le\cdots\le t_{3n}\) are the terminal old singular values and \(t_{2H+1}<1\), then
\[
 H\log^-t_{2H+1}\le\log p_{3n-2H}(K_n)-\log p_{3n-H}(K_n).
\]
For \(t_{2H+1}\ge1\) the loss is zero.
Thus the adjacent negative factor times \(H/N\) tends to zero in both probability modes; positivity on high-probability, eventually dyadic paths makes the subtraction above finite where required.

Now return to the [actual terminal gap and physical remainders](../claims/Yin_C_F0376_v2.md#gap) with \(H=\lceil\log^2 N\rceil\) in place of its original power of \(N\).
Uniform two- or three-vector frame bounds only cost an inverse polynomial per site since \(\delta<1\) is fixed: choose \(0<\alpha<(1-\delta)/2\) and smooth at \(N^{-\alpha}\).
The [truncated individual summand estimate](../claims/Yin_C_F0376_v7.md#frames) costs \(N^{-(s-2)(1-\delta)/2+o(1)}\); the sphere-net cost is \(N^{-\alpha+o(1)}\), both summable after the \(O(H)\) terminal steps.
Every initial bottom vector at a positive gap remains within the \(a\)-low space since \(t_r\le N^{-AH}O(N^2)\ll a\).
The gap product now uses the adjacent estimate just proved instead of a deterministic polynomial floor for \(t_{2H+1}\).

Choose \(0<\nu<1-\delta\) to retain \(N^\nu\) disjoint coefficients throughout the terminal even and odd transitions.
Deleting \(O(N^\nu)\) sites costs \(O(N^\nu a)=o(1)\) in squared low-vector mass and \(o(N)\) in cross rank.
The inverse commutator through \(K+uu^\mathsf T\), or \(K\) in even size, loses at most \(C N^4\) on the polynomial norm guard, so the tested inverse cross block still has \(cN\) singular values at least \(cN^{-4}\).
If all raw formal cubic coefficients were smaller than \(N^{-10}\), the anchor construction would approximate this block by rank \(54\) within \(O(N^{5/2-10})\); if all quadratic coefficients were smaller than \(N^{-8}\), it would have norm \(O(N^{1-8})\).
Both contradict that cross count, so these lower thresholds suffice.
The [original overlapping-color substitutions](../claims/Yin_C_F0376_v5.md#mixing) incur only a fixed factor.
Normalize by \(N^{-3/2}\) or \(N^{-1}\), respectively, and use, for example, \(N^{-13}\) per Pfaffian-ratio threshold for the two-copy interval test; its \(N^{-\nu/2+o(1)}\) failure remains dyadically summable after \(O(H)\) steps.
Even for the larger true norms all gap and border product penalties are \(O(H^3\log N)=o(N)\), since the comparison uses only one old inverse and the new coefficients and norms remain polynomial.
Both the original-coupling dyadic and even marginal lower limits now follow, and the unrestricted almost-sure limsup has the same value by the fixed-clip upper bound.
This method requires some fixed \(s>2\) for its polynomial sparse flag density and coarse physical scale.
It does not cover every finite-variance law or establish a polynomial floor for an individual eigenvalue.

<a id="skew-log-moments"></a>
## Logarithmic surplus above the original second upper moment

Let \(l=\log(N+3)\) and suppose \(\mathbb E|\xi_c|^2\log^R(e+|\xi_c|)<\infty\) for each original upper color, with a fixed \(R>5\), and only the original second moment on each diagonal.
This includes laws with no finite \(2+\varepsilon\) moment for any \(\varepsilon>0\), for example after centering and rescaling a symmetric law with tail comparable to \(x^{-2}(\log x)^{-(R+2)}\).
At every even size the ordinary alternating-pencil log still converges in probability, giving the dyadic and full almost-sure limsup under every coupling.
For \(R>9\) the entire dyadic subsequence converges almost surely under every coupling.
The following choices separate these two scopes.

Choose \(\theta>0,\ e>0,\ \omega>0\) so \(R>5+2e+\theta+2\omega\), and write \(a=C_0 l^{-\theta}\).
For the dyadically summable version choose \(\theta>4\) first.
Use a bounded-base raw cutoff \(T=\sqrt{n_0}/l^{2+e}\) for all prefixes \(M\in[n_0,N]\), where \(n_0/N\to1\).
The flag probability per color is \(O(N^{-1}l^{4+2e-R})\) since \(\log(e+T)\) is comparable to \(l\).
The full or per-prefix endpoint set has size at most \(Np/2\) at arbitrary polynomial confidence with \(p=l^{4+2e-R+\omega}\), by the Bernoulli factorial bound (its mean is smaller by \(l^\omega\)).
The maximum incident degree is \(O_D(l)\) at the same confidence by that bound since its mean is \(O(l^{4+2e-R})=o(1)\).
The conditional-small base raw mean is \(O(T^{-1}l^{-R})\), the variance tends to one and its centered normalized bound is \(O(l^{-2-e})\).
In the [conditional row bootstrap](../claims/Yin_C_F0374_v1.md#continuation) with moment order \(C_D l\), restoring the mean to the quadratic estimate costs at most
\(C(T^{-1}l^{-R}\sqrt N/l^{2+e}+(T^{-1}l^{-R})^2)/a=o(1)\).
The normalized linear-row mean costs \(O(T^{-1}l^{-R}/a)=o(1/l)\).
The quadratic fluctuation \(O_D(l^2((Na)^{-1/2}+l^{-2-e}))\) tends to zero.
The individual off-diagonal blocks on the good base satisfy \(\mu=O_D(\sqrt{l/(Na)}+l^{-1-e})+o(1/l)\).
The isolated positive-imaginary-part root and the \(o(1)\) prefix drift therefore give the same diagonal lower imaginary margin and all uniform base bounds.
For the [two-sided restriction estimate](../claims/Yin_C_F0374_v4.md#compression), \(p l/a\to0\) and \(l\mu\to0\).
The uniform endpoint set conditional on its size, Bernoulli domination and \(C_D l\)-th moment Markov on the polynomial mesh yield \(\|G^0_{SS}\|\le C,\ \Im G^0_{SS}\ge cI\) and bounded maps to and from \(S\), simultaneously at all required heights on good prefixes.
All sparse corrections preserve bounded true diagonal resolvents, without truncating true upper weights.
The [weighted true projection comparison](../claims/Yin_C_F0376_v8.md#tail-energy) gives \(\|\Delta P_a\|\le C\sqrt a\) uniformly on the original low space.
The flagged-site base values have total operator norm \(O_D(l/l^{2+e})=o(1)\).
The deterministic mean contribution from original upper tails is \(O(\sqrt N T^{-1}l^{-R})=o(1)\).
The bounded fixed-\(R_0\) directional argument for a sufficiently large raw truncation \(R_0\), the small centered middle operator and the macroscopic true inverse cross rank in the previous proof still apply: the middle's normalized maximal size times \(l\) tends to zero in its independent-copy trace comparison.
The upper moments of order strictly above two are unnecessary in this step.
The polynomial true norm guard and one slow diagonal-return charge still use only finite second moments.

Set \(H=\lceil A\log l\rceil\) with fixed \(A\) large, \(n=N-4H,\ b=\lceil N/l^m\rceil,\ n_0=n-b\), taking \(0<m<\theta\).
For \(R>9\) take also \(m>1\).
Now \(CN a=o(b)\).
The logarithmic cost of the \(b\) high-dimensional trim additions must be computed using their actual projected floors.
At a step with deficit \(d\), the raw-frame projection estimate of [the two preliminary trims](../claims/Yin_C_F0376_v8.md#trim) gives, at fixed unit new channel, a floor \(c\sqrt{d/N}\) on each normalized observation with failure \(e^{-c' d}\) if at least \(d/2\) old values are below \(a\).
For the whitened mixed border \(U\), conditional on the old block,
\(\mathbb E UU^\mathsf T=2I_{3M}/N\), by edge independence and \(\sum_j[w_j]_\times[w_j]_\times^\mathsf T=2I_3\).
Thus the squared Hilbert--Schmidt norm of either projected three-column border has expectation \(O(d/N)\), since the respective projections have rank at most \(d\).
Markov gives an upper norm \(C e^{t d}\sqrt{d/N}\) on both sides off \(O(e^{-2t d})\), for any fixed \(t>0\).
A real two-sphere net of spacing \(c_1e^{-td}\) has \(C e^{2td}\) points.
Choose \(t\) small compared to \(c'\) and \(c_1\) small relative to the norm and floor constants.
Then both full projected least values exceed \(c_2\sqrt{d/N}\) except with total \(O(e^{-c_3 d})\) conditional failure.
No future event is imposed on the current column.
The [paired three-plus-three volume inequality](../claims/Yin_C_F0366_v1.md#statement) now charges a log loss \(C+3\log(N/d)\) per such step.
These charges sum to \(O(b(1+\log(N/b))+H\log N)=o(N)\) since \(d\) decreases by three per site, by the factorial bound \(\sum_{j=1}^b\log(b/j)\le b\).
At a step with fewer than \(d/2\) old values below \(a\), old compression alone costs \(6\log(1/a)=O(\log l)\); over \(b\) sites this is \(O(b\log l)=o(N)\).
The failure bound *summed over the arithmetic progression of deficits* is \(O(e^{-c_3 H})\), with no factor of \(N\).
Choose \(A\) large enough for dyadic summability of this term.
The fixed-core directional failures cost \(O_{R_0}(b/N+H/N)=O_{R_0}(l^{-m})\); this tends to zero for all \(m>0\) and is dyadically summable if \(m>1\).

In the initial and final trimmed-log comparison use both a fixed upper clip \(L_0>1\) and fixed lower clip \(d_0>0\).
Rank interlacing between the padded old principal matrix and the full matrix now costs \(O_{d_0,L_0}(b/N+H/N)=o(1)\) on these bounded tests, even when \(m\le1\).
After sending \(N\to\infty\), remove the upper clip using [the original pathwise positive-log tail control](../claims/Yin_C_F0186_v4.md#log-statistics).
For the compression the descending singular values are individually dominated by those of the full physical Hermitian matrix, so its positive log tails have the same uniform-integrability control.
The omitted \(o(N)\) terms in any bounded test cost \(o(1)\); for the positive log their absolute total omitted mass is bounded by an arbitrary small uniform-integrability tail plus \(o(1)\).
The excess on the retained indices between the lower fixed clip and \(a\) is at most \(C d_0\) after normalization by the true low count.
This proves both principal trim limits and the adjacent loss in the desired modes by the same subtraction on successful positive paths as before.

At the \(O(H)\) terminal small-frame steps, physical site weights are \(O(l^{-\theta/2})\).
For any exponents \(b_0,a_0>0\) with \(2a_0<b_0<\theta/2\), smooth at \(\epsilon=l^{-b_0}\) on the original product law.
The finite-variance characteristic function lower covariance gives \(O(\epsilon^j)\) at a fixed input direction for the \(j\)-frame, \(j=2,3\).
Its raw matrix norm is at most \(l^{a_0}\) outside \(O(l^{-2a_0})\) by the second moment.
The \((j-1)\)-sphere net hence gives total one-step failure \(O(l^{-2a_0}+l^{2a_0-b_0})\), which remains \(o(1)\) after \(O(\log l)\) steps.
For \(\theta>4\) choose \(2a_0>1,\ b_0-2a_0>1\) to make the total terminal failure dyadically summable.
The normalized small-frame floor \(c l^{-b_0}/\sqrt N\) still exceeds a fixed inverse power of \(N\).
Delete \(l^\nu\) sites in the later cubic/quadratic matching with any \(0<\nu<\theta\).
This loses \(O(l^{\nu-\theta})=o(1)\) in squared kernel mass and rank \(o(N)\); the polynomial full-norm guard still gives inverse-cross singular scale \(cN^{-4}\), so all previously tested coefficient thresholds remain valid.
The actual two-copy sign matching then costs \(l^{-\nu/2+o(1)}\) per site.
For \(\theta>4\) take \(\nu>2\) for dyadic summability.
The three parity remainders and conditional ordinary transfers are now unchanged, with deterministic terminal loss \(O(H^3\log N)=o(N)\).

For \(R>5\) these estimates give convergence in probability of the original ordinary sign-alternating log through the even sizes.
Together with the fixed-clip almost-sure upper bound, applying this probability convergence to the dyadic sequence and selecting a further deterministic subsequence with summable deviations gives both the dyadic and full almost-sure limsup under each coupling.
For \(R>9\) all the original lower failures specified above can instead be charged on the whole dyadic sequence, giving full dyadic almost-sure convergence there.
This argument does not prove that convergence on every dyadic size when \(5<R\le9\), nor remove the logarithmic moment entirely.

<a id="ehr25-fullness"></a>
## The covariance hypothesis in the correlated cusp local law

Theorem 2.8 of Erdős, Henheik and Riabov, *Cusp Universality for Correlated Random Matrices*, assumes their fullness condition, Assumption 2.4, equation (2.9).
For a real symmetric random matrix \(H\) of dimension \(n\), that hypothesis requires a fixed \(c>0\) such that
\[
 n\,\mathbb E\big|\operatorname{Tr}((H-\mathbb EH)T)\big|^2
 \ge c\,\operatorname{Tr}(T^2)
\]
for every deterministic real symmetric \(T\), with the ordinary matrix trace on both sides.
The numbering and hypothesis agree in the [published article](https://link.springer.com/article/10.1007/s00220-025-05417-z) and the [authors' arXiv v2](https://arxiv.org/html/2410.06813v2#S2.A4).

For either [critical pencil](../claims/Yin_C_F0356_v4.md#statement) take \(n=2N\) and \(T=(E_{12}+E_{21})\otimes I_N\) with two-dimensional channel matrix units.
In the channel decomposition \(H-\mathbb EH\) is block diagonal, so \((H-\mathbb EH)T\) has zero diagonal blocks and its trace vanishes for every realization.
On the other hand \(T^2=I_{2N}\), so \(\operatorname{Tr}(T^2)=2N\).
The optimal local law in Theorem 2.8 therefore cannot be applied directly to these pencils.
The [bounded-block estimate for these two shifts](../claims/Yin_C_F0356_v4.md#weak-law) uses the isolated zero-height Dyson solution and the original independent physical rows.
