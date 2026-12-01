---
author: Yin
---

# Ordinary planar Brown limits of the commutator cubic for real two-moment inputs

<a id="real-commutator-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T18:08 UTC a separately assigned reviewer for Yin checked the [fixed theorem](../../claims/Yin_C_F0362_v6.md#statement) and its complete chain of law substitutions.
I previously reviewed the [sign terminal proof](Yin_R_F0370_v5.md#commutator-terminal-whole-proof) and the [principal-trim proof](Yin_R_F0375_v2.md#commutator-trims-whole-proof).
I did not develop this finite-variance extension, receive its development discussion or author explanations, inspect the working draft, or consult a prior verdict on this version.
I reused the previous independent findings for the deterministic identities and the architecture of the two quantified probability arguments only after checking the required inputs at the new laws.
I find the stated limits, marginal series and two principal-trim assertions valid.

### Conditional original-law trim estimates

The expected squared Frobenius norm is \(N-1+\mathbb E\zeta^2\) for each full color, so the \(N^2\) operator norm guard fails with probability \(O(N^{-3})\), regardless of the fourth moment.
All principal compressions have smaller operator norm.
When a physical site is added to the four-channel pencil its fresh diagonal coordinates occur only in the arbitrary new corner.
The stacked cross column consists entirely of independent strict upper coordinates of two fixed real laws, independent of the old principal blocks.
Conditioning on the actual old blocks leaves both laws unchanged.
With \(K\le N^2\), the deterministic Gram estimate gives a singular-direction floor \(cN^{-4}\) at \(\eta=N^{-12}\), which lies below \(c'K^{-5}\) for large \(N\).
At deficit \(d\) at least \(\lfloor d/4\rfloor\) low directions are available in the branch requiring a border estimate.
The two-color bounded-core estimate for a complex input projection applies to the actual independent real coordinates, with a fixed cutoff for which each conditional variance is positive.
It gives projected normalized norm at least \(cN^{-4}\sqrt{d/N}\) with failure \(Ce^{-cd}\) in each fixed auxiliary direction.
Original means conditional on the bounded-core indicators only add a deterministic offset.

The squared norm of the raw column has conditional expectation \(O(N)\).
Its \(N^2\) guard therefore costs \(O(N^{-3})\) before the auxiliary-direction nets are used.
The map's \(O(N^{3/2})\) Lipschitz bound on this guard times the \(N^{-8}\) mesh is smaller than the fixed-direction floor.
The same row supports both sides of the paired-volume estimate without any product assumption between those two tests.
With \(m=\lfloor q/\log^3(q+3)\rfloor\) and \(d_0=2m+j\), each of the \(m\) steps decreases the deficit by \(6-4=2\), so the terminal deficit is exactly \(j\).
There are \(m O(N^{-3})\) raw-column failure probabilities rather than a factor of the net size multiplying that tail.
These are summable over \(N\), as are the polynomial-in-\(N\) prefactors times \(e^{-c h_q}\).
The full-input norm event is charged globally and is not imposed as an extra condition on a fresh draw.

The original normalization on the initial \(l=q-m\) principal sites corresponds to canonical Wigner coordinates with deterministic multiplier \(\sqrt{l/N}\to1\).
The full affine compact family, its scalar Schur pivot \(z^{-2}(w-s^3[x,y]x)\), and the fixed-clip upper bound have the needed nonzero-shift and trace scopes.
Row-rank concentration of the cutoff count sums over the original \(N\) even if some canonical minor dimensions repeat.
The \(O(m\log N)\) initial and accumulated log costs and the \(O(j\log N)\) omitted-factor costs are \(o(N)\).
A local choice of cube root supplies the asserted moving-point trims at \({\rm Re}\,w\ne0\).

For prescribed restrictions, clipping each restricted input spectrally at \(L\) changes it by rank bounded by the full input singular count above \(L\), by interlacing.
Telescoping the finitely many cubic factors gives the corresponding rank bound for \(P-w\), while the clipped product has norm at most \(2L^3+R\) on the disk of radius \(R\).
Integrating in \(\log L\) bounds the normalized sum of positive log singular values uniformly on the disk by the almost-sure full-input positive-log controls.
The negative part of the ordinary monic characteristic potential has uniformly bounded disk \(L^2\) norm.
The negative part of a retained logarithm is bounded by that negative part plus the normalized omitted positive-log sum.
These envelopes and Fubini give local planar \(L^1\) convergence for both trims.
Their difference bounds the adjacent logarithmic loss up to \(O(h_q\log N/N)\).
No almost-sure constant operator-norm bound on a heavy-tailed input has been used.

### First deletions, later panels and the determinant

The two-channel compression eliminates the same terms \(UV^{\mathsf T}-VU^{\mathsf T}\), for all diagonal values and all real entries.
The comparison with the scalar principal trim uses polynomial norms for the triangular factors and retains the same physical \(1/N\) normalization.
On the polynomial guard the old pencil has norm at most \(N^5\) and \(X_0[X_0,Y_0]\) has norm at most \(N^7\).
The first-component lower bound \(N^{-5}\), the interpolation loss for \(2d-1\le23\), and the sparse-vector basis extraction are therefore within \(B=1000\) at \(D_0=12\).
The real sparse-vector result applies to the nonzero highest word \((x^2y)^{2d}\) under the original fixed centered upper laws and finite-variance diagonal laws.
The fresh \(Y\) cross column has a fixed nonconstant real raw law, as required by the disjoint-basis Fourier bound for the \(r\)-column common flag.
A single raw column may serve both sides with the majority-side test at each assigned step, with the original \(O(kN^{-3})\) norm loss added once.
The rectangular lower guard for \(V\) likewise uses only second moments and is added separately when the flag is being sampled.
At a later deletion the random denominator is bounded by \(N^4\) on the current column guard, so a ratio below \(N^{-7}\) implies a raw numerator of modulus at most \(N^{-3}\).
This inclusion does not condition the new column law on its norm.

Restoration conditions on all of \(Y\), on \(X_{JJ}\), on \(X_{II}\), and then on earlier \(X\) cross columns.
All diagonal variables of both colors have been accounted for before a new restoration draw.
The geometry of \(Y\) and its rectangular lower guard are measurable in this filtration.
The algebraic residue, isolated at a node after exclusion of its conjugate and opposite-node coincidences, is unchanged for these two real laws.
The transfer of nonscalar free kernels to actual panel corners uses clipped fixed words with deterministic panel projections, small-rank comparison at uniform finite thresholds and the summable row-rank bounds.
A constant cutoff for the *difference* of two independent copies gives a symmetric bounded core of positive conditional variance even if the original upper law is asymmetric.
The remaining independent Fourier test requires positive probability that an independent difference belongs to a compact interval away from zero in modulus.
Each fixed variance-one real law satisfies that condition, including unequal-weight two-point laws.
The two-panel estimate, and then the six-panel polarized test, are conditional on the true independent panel product law.
The \(Y\) draws serve the deletions and the \(X\) draws serve restorations in separate filtrations, without replacing one law by the other.
Exceptional large values were charged outside conditional product estimates.
The degree-six scalar still has its exact \(N^{-3}\) scaling and the normal determinant lower bound is controlled by the original rectangular and polynomial \(Y\)-norm guards.

Consequently the chronological exponents are \(d/8\) and \(d/128\).
At 256 nodes the \(k^{256}n^{-2}\) restoration cost is summable, with old-corner, full-norm, rectangular and fresh-column errors charged as above.
The compact-patch and tuple-measure comparison then gives summability of positive bad-area deviations.
The two near-full principal trims and the adjacent bound control the determinant's lower estimate on the good region.
The translated log-kernel bound handles the negative parts on the region of vanishing area, and the full-size upper trim controls the upper error.
This gives the local planar ordinary limit in every coupling.
Laplacian convergence together with full mass of the limiting Brown measure yields weak convergence on one event for all bounded continuous real functions.
Convergence of the bottom integrated loss under the independent coupling implies summability of its fixed positive marginal deviations by the second Borel--Cantelli lemma.
The moving-point conclusions are for trimmed logarithms; the ordinary pointwise determinant and arbitrary complex Hermitian entries are outside this result.

The inspected fixed source and proof interfaces below supply the original-law finite-variance estimates.
The ordinary real two-color argument needs no additional density, symmetry of each entry law, or moment beyond two.
I checked the new applications at the declared scopes without re-auditing previously established external source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#real-commutator-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#real-commutator-whole-proof) | [Two-moment commutator cubic](../../claims/Yin_C_F0362_v6.md#statement) | Both original real laws, separate admissible diagonals, every coupling, terminal series and near-full principal trims. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Real-law proof](../../claims/Yin_C_F0362_v6.md#argument) | Whole proof, two filtrations, diagonal handling, probability errors and all limiting conclusions. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Principal trims](../../claims/Yin_C_F0362_v6.md#trims) | Conditional weighted projections, mesh, initialization, tail controls and physical normalization. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Initial flags](../../claims/Yin_C_F0362_v6.md#flags) | Sparse bound, raw-column and rectangular guards, normalization, arbitrary parity and separation. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Fresh panel draws](../../claims/Yin_C_F0362_v6.md#panels) | Original-law corner transfer, nonsymmetric raw laws, difference sampling and joint polarization. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Ordinary potential](../../claims/Yin_C_F0362_v6.md#area) | Chronological assignment, separated tuples, bad-area limits and summability under independent dimensions. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Algebraic detector](../../claims/Yin_C_F0362_v5.md#one-color-cubic-detector) | Real symmetric matrices of arbitrary diagonal values, residue at the fixed matrix witnesses and degree-six normalization. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Physical kernels at two moments](../../claims/Yin_C_F0351_v8.md#ratios) | Finite truncation, rank comparison, positive difference mass and conditional output spread at the expanded laws. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Gram and border extraction](../../claims/Yin_C_F0367_v2.md#argument) | Deterministic near-mode comparison and selected three-dimensional borders. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Fresh projections](../../claims/Yin_C_F0186_v41.md#flattening) | Two original real laws in a complex projection with positive weighted core variance. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Physical-scale initialization](../../claims/Yin_C_F0367_v1.md#trim) | Compact full family, polynomial window, repeated dimensions and omitted factors. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Positive logarithms](../../claims/Yin_C_F0186_v4.md#log-statistics) | Pathwise full-input control reused on restrictions by rank truncation. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Fixed-degree sparse vectors](../../claims/Yin_C_F0186_v42.md#word-spread) | Two fixed finite-variance color laws with independent allowed diagonals. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Real Fourier and truncation tests](../../claims/Yin_C_F0351_v6.md#border-tests) | Conditional new physical row before imposing a norm guard and after exposing independent panel differences. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Rectangular singular floor](../../claims/Yin_C_F0351_v8.md#cross-block) | Second-moment cross block, with the failure charged outside the deletion filtration's fresh draws. |
| [Whole-proof finding](#real-commutator-whole-proof) | [Joint-basis polarization](../../claims/Yin_C_F0363_v4.md#polarization) | Node-supported residue and exponents at the actual two- and six-panel draws. |
