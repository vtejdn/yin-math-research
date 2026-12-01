---
author: Yin
---

# Independent review of several critical colors and a selfadjoint second factor

<a id="critical-colors-pulse"></a>
## Finding at the prescribed nonreal point

Review performed on 2026-12-01T21:07 UTC for Yin.
I did not develop this multi-color theorem, its cutoff argument, or the odd-polynomial corollary.
I used the fixed v3 and its required fixed inputs without development drafts or an existing finding about this revision.
The original ordinary log normalized by the physical dimension \(N\) has the claimed all-dimensional convergence in probability, deterministic almost-sure dyadic subsequence and full-dimensional almost-sure limsup under each coupling.
The conditions include absence of a real-amplitude first-color resonance when that color has unbounded upper support.
The odd factor condition removes this test at every fixed \(z\) off both coordinate axes.
The general proof does not give almost-sure convergence along every dyadic size.

### Exact free target and the possible pulses

Put \(A=\alpha+s_1,\ B=B(s)\).
The cyclic inverse formula relates \(AB-z\) to \(A^{1/2}BA^{1/2}-z\) for the nonzero \(z\) in the statement, including \(\alpha=2\), without an inverse of \(A\).
The linked triangular determinant identities give equality of the ordinary free logarithms.
The selfadjoint sandwich has real spectrum and finite logarithm at the prescribed nonreal point.
The unit upper triangular word-chain pivot has the exact physical Schur complement for every input.

Writing \(V a=a\otimes\Omega\), a real pulse of color \(j\) gives the finite determinant \(\det(I_m+tC_j V^*\mathcal L_z^{-1}V)\).
A kernel vector \(a\ne0\) of this matrix gives \(\mathcal L_z^{-1}Va\ne0\) in the pulsed kernel.
The unit auxiliary pivot therefore gives an eigenvector at \(z\) of the pulsed physical product.
For \(j\ne1\) the left factor stays positive and cyclic reduction to the selfadjoint pulsed sandwich rules this out.
For \(j=1\) it is excluded by hypothesis if the color has flags.
The physical two-site exchange diagonalizes to opposite single pulses, giving \(p_j(t)p_j(-t)\).
The positive minimum uses continuity on the chosen finite interval, with no bound at infinity.

For a first-color pulse, \(A_t=\alpha+s_1+tP_\Omega\) has negative index at most one by intersecting any proposed two-dimensional negative space with \(\Omega^\perp\).
Cyclic transport of nonzero eigenvectors to the product of \(\operatorname{sgn}_+(A_t)\) with the selfadjoint sandwich preserves their nonzero eigenvalues.
The span of eigenvectors at distinct upper-half-plane eigenvalues is isotropic for this sign form, hence has dimension at most one.
Real conjugation and the selected sign unitary commute with the first pulse and respectively conjugate and negate the physical product's eigenvalues.
A single off-axis eigenvalue would yield two distinct upper-half-plane ones.
This uses only the free real representation and oddness of the second factor.

### Uniform base, raw flags and the sampled inverse

At every eligible edge the Bernoulli flag, a conditional-small draw and the independent conditional tail draw realize the original law exactly, independently over colors and edges.
The whole conditional-small background is independent of the colored flag graph.
The number of marks exceeds a suitable \(C_K\sqrt N\) with vanishing probability by the Bernoulli exponential bound, also when some tails are much smaller.
Rescale the symmetric core by \((1-\Pr(|\xi|>T))^{1/2}\) to bound its normalized variance by \(1/N\).
The even-walk bound at cap \(O(\log^{-3}N)\) then gives the sharp upper edge \(2+o_{\Pr}(1)\) after undoing the scale factor tending to one.
A union over a vertex and three distinct intermediate edges costs \(O_K(N^{-1/2}\log^{27}N)\), so a fixed color's intermediate row sums are at most \(2K\) on the guards.
For a bounded centered real upper law I checked conditions (1)–(5) and Theorem 2 on p. 4 of the [retained Anderson v3](../../literature/pdf/And13--arxiv-v3.pdf).
The standardized bounded real law with zero diagonal meets all five conditions, including independence of the constant imaginary coordinate.
Its spectral confinement implies the marginal norm estimate under the allowed couplings.
The actual diagonal maximum is \(o_{\Pr}(1)\) after normalization by the finite second moment and the union bound.

At the fixed small \(K\), the negative part of the first factor has norm at most \(2K\) plus the stated slack and its normalized rank goes to zero by the free weak limit, including the atomless spectral endpoint at \(\alpha=2\).
On \(Q=\mathbf1_{(-\infty,0)}(A_0)\), \(S=|A_0|^{1/2}\), \(H=S B_0 S\), the bound \(\|QH\|\le\sqrt{\|(A_0)_-\|\|A_0\|}\|B_0\|\) gives \(\|(I_Q+2zQ(H-z)^{-1}Q)+I_Q\|<1/2\) by the resolvent identity.
The small sign block and its inverse are uniformly bounded, so the normalized log correction is \(O(\operatorname{rank}Q/N)\).
The cyclic inverse and unit triangular factors give the asserted affine inverse guard.
The weak limit of the uniformly bounded selfadjoint sandwich gives the full base ordinary limit.

For typical-site inverse blocks approximate \((L^*L)^{-1}L^*\) uniformly on the fixed upper and inverse-norm guards, using an interval also containing the free comparison.
At fixed raw height \(H\), the squared normalized Hilbert--Schmidt error between base and symmetrically clipped entries is bounded by the stated second-moment tail plus the replacement cost at flags.
On a flag the fixed-height clipped raw value is zero and its conditional-small substitute has uniformly bounded second moment.
Telescoping each bounded word controls mean squared diagonal errors on the good guards, first taking the dimension limit and then the raw height to infinity.
For fixed bounded nonsymmetric real colors singleton edges vanish by centering, and a shared edge in the two anchored closed walks rules out joint maximal tree size.
Typical diagonal entries thus approach the appropriate vacuum traces.

The expected collision count is \(O_K(1)\), from \(O_g(N^3)\) incident-edge choices at \(O_K(N^{-3})\) per independent pair, counting same endpoints of different colors as well.
The surviving matching has uniform endpoint set conditional on size and its graph is independent of the base.
For each fixed finite list of inverse site matrices the restriction estimate deletes \(O_K(N^{1/4})\) further edges in expectation and leaves off-diagonal operator norm \(O_K(N^{-1/32})\) on its guards.
The additional \(o_{K,L}(\sqrt N)\) local blocks are counted before geometry-dependent deletions using the typical marginal site estimate on each original isolated colored matching.
Further deletion preserves the off-diagonal norm bound by principal compression.
All these decisions precede any true tail draw.

### The two restorations and limit order

For each retained pair use its original amplitude only up to \(L\sqrt N\) and its base otherwise.
The resulting normalized update satisfies \(|t_e|\le L+1\).
The ideal pair determinant has limiting modulus bounded below and bounded operator norm on this interval, giving a positive singular floor even when \(C_j\) is singular.
Selecting on-site blocks at compatible fixed accuracy and then taking \(N\) large controls all pairs by the direct sum floor and the vanishing operator norm of the off-site remainder.
The absolute lower log loss is \(O_{K,L}(\sqrt N)\).

Reveal the interval label at \(L\sqrt N\) only for the retained edges.
Suppressed ones retain their full original conditional law above \(T=K\sqrt N\).
Each update polynomial has degree at most \(2m\) by the affine rank of one physical edge.
Starting with the nonzero retained determinant, a first drop below \(N^{-4m}\) forces a root \(w\) satisfying \(|x-w|\le N^{-2}|w-m^0|\).
Since \(|m^0|\le T<|x|\), the triangle inequality gives \(|w-m^0|\le2|w|+|x-w|\), and thus \(|x-w|\le4N^{-2}|w|\).
A constant nonzero polynomial incurs no failure.
Roots may depend on earlier restored true values and all retained interval labels.
The remaining eligible value keeps its indicated conditional tail distribution.

The expected suppressed count on the guards is \(o_{K,L}(\sqrt N)\), times \(O_m(N^{-2}+(K\sqrt N)^{-1})\) per suppressed draw.
The expected number of retained extremes is at most the unconditional count \(C N^{1/2}L^{-3}\) over all raw original entries.
Multiplying by the second-stage cost \(O_m(N^{-2}+(L\sqrt N)^{-1})\) gives a limiting bound \(C L^{-4}\), with \(C\) independent of \(L\).
The accumulated moderate log loss divided by \(N\) vanishes on the count guard.
At fixed \(K,L\) all other errors vanish as the dimension tends to infinity.
Sending \(L\) to infinity afterwards gives lower convergence in probability, and the original regularized upper estimate completes it.
The summably accurate deterministic subsequence can be selected within the dyadic dimensions using only the marginals.
Borel--Cantelli gives it for every coupling, and the separate full-dimensional pathwise upper bound identifies the full limsup at this fixed \(z\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Critical colors and sign symmetry](#critical-colors-pulse) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Exact v3 theorem](../../claims/Yin_C_F0380_v3.md#statement) | Fixed-point ordinary convergence, conditional first-color pulse, automatic other colors, oddness corollary and coupling quantifiers. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Free pulse argument](../../claims/Yin_C_F0380_v3.md#argument) | Exact word-chain pivot, two endpoint signs, positive sandwich and negative index one. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Conditional-small base](../../claims/Yin_C_F0380_v3.md#base) | Symmetric and bounded real cores, original diagonals, inverse, negative-rank correction and ordinary base log. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Retained endpoint pairs](../../claims/Yin_C_F0380_v3.md#pair) | Uniform geometry of multiple colors, typical inverse blocks and actual finite cap. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Return to true amplitudes](../../claims/Yin_C_F0380_v3.md#return) | Order of revelations, stopped root bound, rare extreme cost, first dimension then amplitude limit. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Unit word-chain](../../ledger/Yin_L_F0058_v2.md#exact-linearization) | Finite and Fock Schur complements at the physical normalization. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Isotropic upper eigenspaces](../../claims/Yin_C_F0380_v2.md#argument) | Cyclic transport, signs at zero and dimension at most one. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Core norm](../../claims/Yin_C_F0373_v5.md#core-norm) | Centered symmetric bounded triangle after the conditional variance rescaling. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Physical inverse](../../claims/Yin_C_F0373_v9.md#physical-tail-space) | Negative-space inverse and bounded cyclic transfer. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Sampled restrictions](../../claims/Yin_C_F0373_v11.md#geometry) | Uniform-set fourth moment and large-entry deletion. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Rooted words](../../claims/Yin_C_F0373_v12.md#edge) | Bounded fixed-cutoff trace moments at typical sites. |
| [Critical colors and sign symmetry](#critical-colors-pulse) | [Original upper estimate](../../ledger/Yin_L_F0061_v2.md#upper-limit) | Arbitrary coupling, finite second moments, fixed regularization and full-dimensional upper limit. |
