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
<a id="skew-coarse"></a>
<a id="skew-ten-thirds"></a>
<a id="skew-above-two"></a>
<a id="skew-log-moments"></a>
## Large entries and the number of untested bottom values

The [sub-fourth physical comparison](../claims/Yin_C_F0376_v6.md#tail-space) first handles large entries on the actual near-zero subspace using its sitewise mass.
The [two-sided sparse sampling theorem](../claims/Yin_C_F0374_v4.md#compression) gives a variable coarse scale, and the [longer matching comparison](../claims/Yin_C_F0376_v7.md#matching) reaches each fixed moment above ten-thirds.
The [weighted marked resolvent and two preliminary principal trims](../claims/Yin_C_F0376_v8.md#tail-energy) remove the spectral-norm tail loss and the power-sized terminal deficit, giving full even marginal and whole dyadic convergence at every positive upper power surplus.
At a logarithmically weighted second moment the [deficit-dependent cost](../claims/Yin_C_F0376_v9.md#trim-cost) distinguishes the two marginal/dyadic regimes.
Under bare variance the [fixed-precision independent-site Schur argument](../claims/Yin_C_F0376_v10.md#fixed-sites) uses a common deterministic favorable dyadic subsequence; it does not bound all other even-size lower tails.
In particular the power and logarithmic scales in these fixed materials should not be read as a least-value bound.

<a id="complex-commutator"></a>
## Complex upper laws for the central commutator

The [one-plane comparison](../claims/Yin_C_F0376_v15.md#statement) retains the supported \(aa,ab\) tests, the eight-dimensional Hermitian output, the pure \(b\) active column and the exact complementary and invertible terminal targets.

<a id="ordered-phase-lines"></a>
## Two phase lines and the ordered endpoint algebra

The [two-line proof](../claims/Yin_C_F0376_v16.md#statement) identifies the intersection of the original and conjugate fields in the ordered path representation and transfers the resulting probes to the original atoms.

<a id="mixed-axial-diagonal"></a>
## The true imaginary-color noise diagonal

The [mixed-axis comparison](../claims/Yin_C_F0376_v17.md#statement) retains the quantitative inverse comparison, the maximum-volume estimate on the actual old frame and the bound for perturbing its mixed adjugates.
The [full central commutator theorem](../claims/Yin_C_F0376_v18.md#statement) also covers two imaginary upper axes with nonzero real diagonal variance.

<a id="general-bulk-frame"></a>
## Hermitian coefficient spaces beyond the positive frame

The [stable-bulk criterion and star example](../claims/Yin_C_F0385_v3.md#statement) retain the low-space test, true terminal restoration and the explicit interval for the sum of Wigner squares.

<a id="rectangular-gram"></a>
## Matrix-valued quadratic Schur complements at an interior energy

The [ordinary rectangular Gram theorem](../claims/Yin_C_F0385_v6.md#statement) retains the full-matrix Dyson calculation, rank-one residue and independent-free-row low projection.
It includes the connected-tree comparison for arbitrary remaining upper laws, its single-nonstandard-color extension, extra independent lower-block noise and the real representation for labelled axial colors.

<a id="tall-converse"></a>
## Sharpness for unrestricted tall shifts

The [native result and its converse](../claims/Yin_C_F0385_v11.md#native) identify the extra image dimensions needed when shifts can have large singular values at unrestricted ranks.
That statement includes the independent low-codimension output quotient and specifies the native rank budgets on its restricted prefixes.

<a id="triangular-gram"></a>
## Lower logarithmic tails for upper triangular rectangular factors

Let \(V_N=(V_{ij,N})_{1\le i,j\le d}\) be block upper triangular with fixed channel dimensions, the \(i\)-th diagonal block \(k_iN\)-by-\(\ell_iN\), \(k_i\ge\ell_i\).
Take the blocks to be fixed matrix polynomials of one original two-moment Wigner tuple, allowing every block to use the same raw coordinates.
For an affine square Schur pencil use affine blocks in \(V_N\).
Suppose the diagonal blocks have full column rank with probability tending to one and their lower logarithms are uniformly integrable in probability, and separately assume the corresponding eventual full rank and lower-log integrability almost surely along one common size sequence when that mode is wanted.
By lower-log integrability on a deterministic sequence we mean
\[
  \lim_{T\to\infty}\limsup_N
       \frac1N\sum_j \big(\log^+(1/s_j(V_{ii,N}))-T\big)_+=0 .
\]
In probability use the vanishing upper limit of the probabilities that this quantity exceeds each positive tolerance as \(T\to\infty\), ignoring the vanishing rank-failure events.
Each block free evaluation is injective with finite free negative logarithm.
This diagonal input holds in the modes of any adopted finite ordinary log comparison with finite free log, a matching weak singular-law comparison and the original positive-log bounds.
Indeed fixed clipping gives the lower-log excess as the difference between the clipped and ordinary traces, up to an arbitrarily small positive-log tail.
For the [tall physical theorem](../claims/Yin_C_F0385_v8.md#statement) the uniform eventual diagonal least floor suffices on the full sequence under every coupling.
Square diagonal blocks may instead have zero in their free spectrum and the known weaker probability or whole-dyadic comparison.
An arbitrary separate favorable subsequence in each block is insufficient without common sizes.

On the simultaneous finite full-rank event write \(L_0=\operatorname{diag}(V_{ii,N}^\dagger)\), with dagger the rectangular Moore--Penrose left inverse, and \(Z=V_N-\operatorname{diag}(V_{ii,N})\).
The square matrix \(L_0 V_N=I+L_0 Z\) is unit upper triangular in channel blocks, and \((L_0 Z)^d=0\).
Thus \(L=\sum_{p=0}^{d-1}(-L_0 Z)^p L_0\) is a true physical left inverse.
Moreover \(V_N^\dagger=L P_{\operatorname{ran}V_N}\).
The positive log tails of \(L_0\) are the assumed lower log tails of the separate diagonal blocks.
Every \(V_{ij,N}\) has the original polynomial positive-log tail, by the [finite-variance controls](../claims/Yin_C_F0186_v4.md#positive-tail) for its finitely many block entries.
Uniform integrability of positive log tails passes to any finite sum or product of compatible matrices in the indicated mode.
For example \(n_{>e^t}(AB)\le n_{>e^{t/2}}(A)+n_{>e^{t/2}}(B)\) by subtracting the two high singular ranges and bounding the remaining norm.
For sums use \(e^t/2\) in each of the two evaluations.
Integrating these count inequalities against \(dt/N\) above a large threshold proves the closure assertion with fixed channel dimensions.
This controls the positive log tail of \(L\) and therefore every lower log tail of \(V_N\), by restricting its left inverse to the true range.
Exactly the same argument applies in the free affiliated algebra with the support projections and tracial singular-number inequalities.
Alternatively the uniform finite lower-log estimate and the weak Gram convergence show the free lower logarithm is integrable.
Injectivity also follows from the individual free affiliated left inverses and the finite triangular formula.

Let \(J\) be a fixed square invertible top pivot in the summed row channel dimension with \(\operatorname{Re}(e^{i\theta}J^{-1})\ge\gamma I>0\).
Use \(S_N=B_N-V_N^*J^{-1}V_N\), where \(\operatorname{Re}(e^{i\theta}B_N)\le0\) and the same holds freely, for example any constant of that sign plus \(i e^{-i\theta}\) times a selfadjoint matrix polynomial in the same colors.
For any ascending input index \(j\), test on the span of the right singular vectors of \(V_N\) corresponding to values at least \(s_j^\uparrow(V_N)\).
On this subspace the real part of \(-e^{i\theta}S_N\) has floor \(\gamma s_j^\uparrow(V_N)^2\); Cauchy--Schwarz and min-max give the same floor for \(s_j^\uparrow(S_N)\).
Its lower-log tails are consequently uniformly integrable in the established common mode, without bounding the full least singular value away from zero.
Fixed clipping, weak singular-law comparison and the pathwise positive-log bounds now give ordinary logarithmic convergence of \(S_N\), and exact constant-pivot Schur elimination gives it for the square block matrix with rows \((J,V_N),(V_N^*,B_N)\).
The proof covers each stated common mode separately, including full-sequence almost-sure convergence when all diagonal inputs supply it.
For a common almost-sure witnessing subsequence the original fixed-point upper bound also gives the full almost-sure limsup.
This retains the possible free-spectrum zero at a singular diagonal and does not infer a uniform true least floor from an ordinary logarithm.

<a id="subspace-expansion"></a>
## Strict subspace expansion for bounded shifts

The [native sharp theorem](../claims/Yin_C_F0385_v11.md#native) retains the mixed-domain covariance ranks, original supported grids and the balanced-subspace Dyson obstruction.
The [two-color rectangular Toeplitz example](../claims/Yin_C_F0385_v10.md#example) separates the bounded and unrestricted drift criteria.

<a id="drift-expansion"></a>
## Separating the true drift and noise

The [fixed sitewise drift proof](../claims/Yin_C_F0385_v11.md#statement) retains the two cases for the projected noise, the independent rank tests and all regularization, covariance, and deletion tolerances.

<a id="axial-first-order"></a>
## A genuine imaginary-color diagonal

The [first-order axial theorem](../claims/Yin_C_F0385_v13.md#statement) proves the normalized finite endpoint identity on singular histories by amplification, differentiates the whole original field and recovers exact targets at the actual \(N^{-1/2}\) scale.

<a id="axial-alternating"></a>
## Exact signed reflection and alternating packages

The [exact axial comparison](../claims/Yin_C_F0385_v14.md#statement) gives the signed matrix-unit interchange, separate source and target forms, real or quaternionic normalization, and the two-site ordinary return with its precise parity restrictions.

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
