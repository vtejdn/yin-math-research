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
## Original real entry laws in the alternating comparison

The [ordinary zero-energy sign comparison](../claims/Yin_C_F0376_v2.md#statement) only uses the special signs at the following places.
Consider the same three alternating channel matrices with the three independent original real Wigner colors; let each raw upper variable \(\xi_c\) be centered with variance one and \(\mathbb E|\xi_c|^4\log^{12}(e+|\xi_c|)<\infty\), and each centered raw diagonal \(\zeta_c\) have a finite second moment.
There is no sign, symmetry-in-law or positive diagonal support assumption.
The physical matrix is still real alternating at energy zero and the free law is unchanged.

Take the same \(n=N-4\lceil N^{1/25}\rceil\) and examine all prefixes of sizes \(n\le M\le N\) with the common normalization.
To apply the native [bounded-site theorem](../claims/Yin_C_F0374_v1.md#statement) before censoring, all its high-probability estimates may be unioned over the \(O(N^{1/25})\) deterministic prefixes.
For equality of their censored and uncensored versions, it suffices to discard *one* full-array event.
Take \(T=\sqrt n/\log^3(n+3)\), below every native upper threshold at the prefixes for large \(N\).
For diagonals use \(\epsilon_N\sqrt n\) with the decreasing sequence of the bounded-site theorem, so this also lies below their individual cutoffs.
In taking the dyadic summability of the diagonal maximum at a constant multiple of \(\epsilon_N\sqrt N\), choose the slow sequence with a factor-two reserve, e.g. use half of the admissible threshold \(1/l\) in constructing the diagonal jump times, and use \(1/l\) for the actual native cutoffs.
This is available by the very same fixed-level second-moment series; one may equivalently use the native theorem with twice a chosen weaker sequence.
The probabilities \(CN^2\sum_c\Pr\{|\xi_c|>T\}\) and \(CN\sum_c\Pr\{|\zeta_c|>\epsilon_N\sqrt n\}\) then tend to zero and are summable along dyadic \(N\), by the upper fourth-log and diagonal second moments.
The upper estimate tolerates a fixed factor \(1/2\) by applying the same tail calculation to twice the upper entry.
In particular the original low spectral subspaces satisfy the same sitewise bounds on this common good event.

For the channel gap and operator norm, separate the zero-diagonal strict upper entries into a centered core at \(L=\log^2(N+3)\), a centered intermediate part \(L<|\xi_c|\le T\), and the rest.
Outside the single modification event just described, the last centered part contributes only the deterministic mean, of matrix norm at most \(\sqrt N\,\mathbb E[|\xi_c|1_{|\xi_c|>T}]=O(\sqrt N/T^3)=o(1)\).
The centered intermediate full matrix has independent selfadjoint edge contributions of norm \(O(\log^{-3}N)\) and matrix variance at most \(C\mathbb E[|\xi_c|^2 1_{|\xi_c|>L}]=O(\log^{-4}N)\).
To see directly that this centered matrix \(H\) has norm at most \(\log^{-1/2}N\) outside arbitrary polynomial failure, take \(s=\lceil\log N\rceil\) in its trace moment of order \(2s\).
In a contributing closed walk every unoriented edge occurs at least twice; with \(e\) different edges it visits at most \(e+1\) vertices.
Label vertices by first occurrence, leaving at most \((2s)^{2s}\) patterns and \(N^{e+1}\) assignments per pattern.
Independence, the bound \(C/(N\log^4 N)\) on each normalized entry variance and the entry bound \(C/\log^3 N\) give \(\mathbb E\operatorname{Tr}H^{2s}\le N(2s)^{2s}(C/\log^2 N)^{2s}\).
Markov after division by \((\log^{-1/2}N)^{2s}\) decays faster than any fixed inverse power.
Its principal restrictions have no larger norm.
The true diagonal matrix on the common event has norm \(O(\epsilon_N)\) in every prefix.
These comparisons put every true prefix within \(o(1)\) of the corresponding zero-diagonal centered core in operator norm simultaneously.

For the core each flip in the [channel variance estimate](../claims/Yin_C_F0376_v2.md#guards) is replaced by one independent coordinate copy, whose difference is bounded by \(2L\).
The witness has \(f=\lambda_{\min}(W_a^2+W_b^2)\le CL^2\) by the normalized trace and \(\|(W_a h,W_bh)\|\le CL\).
The sum of squared positive differences of the two variational terms, uniformly in the new copies, is therefore bounded by \(C L^4/M\), using \(\sum_{ij}(h_i^2+h_j^2)^2=O(M)\).
Efron--Stein with the exchangeability of each replacement gives \(\operatorname{Var} f\le C L^4/M\).
For the individual upper edge of each centered core color, use a maximizing Rayleigh vector \(h\) and sum the squares of the positive old-minus-new eigenvalue differences.
This sum is bounded by \(C L^2 M^{-1}\sum_{ij} h_i^2h_j^2\le C L^2/M\), also for the negative spectral edge after changing the sign.
For each fixed channel-complement pair the native, original zero-diagonal polynomial has its spectral gap in probability by Anderson, Theorem 2, using its finite fourth moments and real entries.
The native single colors likewise have bounded operator norms in probability.
These statements are uniform over \(n\le M\le N\): along any chosen sequence of such prefixes one has \(M\to\infty\) and \(M/N\to1\), and the core differs from the original zero-diagonal model by \(o(1)\) in probability as just shown.
Together with the vanishing variances, these median or fixed-quantile bounds give the same bounds with slack for the expectations (a variable lies within two standard deviations of its mean with probability at least three quarters).
Chebyshev then bounds failure for each core prefix by \(O(L^4/M)\) before the finite channel net and the prefix union.
On the common coupling event the resulting norm and channel gap transfer to the true matrix, uniformly for its entire low subspace as in the sign proof.

For every balanced split \(B,B^c\) in any of these prefixes, the true cross block has squared Hilbert--Schmidt norm bounded below by \(cM\), off an exponentially small event.
For instance use a single color with \(\Pr(|\xi_c|\ge b)>c_0\) for some \(b,c_0>0\); its \(|B||B^c|\) independent cross coordinates meet this condition on a positive fraction except with failure \(e^{-cM^2}\).
There are at most \(2^M\) splits.
The resulting cross-block singular count, using the original norm guard, feeds the commutator and all later coordinate-recovery arguments with the same rank margins.

For each projected \(l=2,3\) remaining direction test, a real centered upper variable of variance one has characteristic function of modulus \(\le\exp(-c t^2)\) for small real \(t\), uniformly across the fixed three laws.
The original sitewise bound on each coefficient and the uniform real channel covariance therefore give precisely the same characteristic-function estimate up to scale \(cM^{31/64}\).
Use \(\epsilon=M^{-1/4}\) now.
Every entry of the raw test matrix has second moment at most one, so \(\|T_{\rm test}\|\le M^{1/16}\) outside conditional \(O(M^{-1/8})\).
The \(l-1\) dimensional sphere net and fixed-direction smoothing give conditional failure
\(O(M^{-1/8})+O(M^{(l-1)/16}\epsilon)=O(M^{-1/8})\) for \(l\le3\).
These estimates condition only on the past of the new physical site.
In particular \(O(N^{1/25})\) successive steps still cost a dyadically summable error.

The internal diagonal of the new site is a real alternating \(3\)-by-\(3\) block independent of the fresh cross variables.
It may be exposed before them.
It adds degree at most one in the odd-to-even cubic Pfaffian and a constant in the even-to-odd quadratic principal comparison; in the simultaneous small-frame fill it belongs to the lower corner.
For the original entries in the quadratic and cubic matching steps, take two independent copies at each coordinate and use a fair selector.
On a fixed positive fraction of the disjoint top monomials every endpoint difference has absolute value bounded below by a common constant, outside \(e^{-c\sqrt M}\) failure, by independence and the nontriviality of the three upper laws.
On conditioning on these pairs the surviving top coefficient is the original one times the half-differences.
Repeated indices or lower degrees cannot produce a distinct-index top monomial.
The [original matching bound](../audits/literature/MNV16/Yin_U001.md#matching-rank) on the true selectors then gives the same \(M^{-1/4+o(1)}\) short-interval cost.
The algebra and three parity remainders in the fixed comparison are unchanged, using the actual norm guards to bound all retained columns and internal blocks.
These substitutions give the same even ordinary-log, dyadic and full limsup conclusions, with the additional full-array failure tending to zero and summable on dyadics; they give no uniform polynomial rate for uncensored matrices.
Passing below the fourth-log upper hypothesis would require an appropriate original or modified sitewise estimate after the necessary heavy-edge corrections.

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
