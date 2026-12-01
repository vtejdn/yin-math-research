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
