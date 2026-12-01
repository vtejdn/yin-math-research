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
These substitutions propose a bound \(C_E N^{-1/4}+C N^{1-sp}\) for the original-law failure of the \(N^{-3}\) floor at each fixed real energy.
If verified, the [clipped logarithm](../claims/Yin_C_F0186_v40.md#determinant) on the original centered model then gives all-size convergence in probability, dyadic almost-sure convergence and the all-size almost-sure limsup.
This need not retain the \(N^{-1/4}\) failure rate for the original laws.
Check the uses of the coarse projection in the complete count-conditioning argument before adopting this extension.

At precisely two moments, the bound \(N\Pr\{|\zeta|>N^{1/2-2\gamma}\}\to0\) for fixed \(\gamma>0\) can fail.
For instance a symmetric tail comparable at infinity to \(1/(t^2\log^2 t)\) has finite second moment and makes this quantity grow at a positive polynomial rate up to logarithms.
The next issue there is controlling the exceptional diagonal sites in the physical projections while retaining the other sites for resampling.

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
