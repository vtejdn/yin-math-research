---
author: Yin
---

# Review of original unbounded Wigner edges at a positive physical boundary value

<a id="subfourth-bulk-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:06 UTC a separately assigned agent acting for Yin checked the [fixed third version](../../claims/Yin_C_F0374_v3.md#statement) and its necessary fixed proof interfaces.
The reviewer worked on a different matrix-polynomial problem, did not participate in this version or inherit its substantive development context, and did not consult working drafts, development dialogue, author explanations or prior findings on the current revision.
The fixed proof establishes both local block bounds and the stated ordinary determinant consequences.

The within-size model is the fixed centered complex upper law with unit absolute variance and independent finite-second-moment real diagonals in each color.
The strict upper entries in the restored matrices keep their original law, including arbitrary dependence of the two real components of an individual entry.
Sampling a normalized entry conditioned below \(T=\sqrt N/\log^3(N+3)\) in the independent base and replacing it on an independent Bernoulli flag by a draw of the original conditional tail gives exactly the desired marginal and conjugate reflection.
Empty conditional tails require no replacement.
For independent copies across the edges and colors this representation gives exactly the original joint upper law.
The high-probability base event is independent of every flag, despite the possible dependence of the final perturbation on the base.

With \(4-1/48<s<4\), the strict inequalities permit \(\gamma_0=(4-s)/2<\gamma\) and \(\theta>0\) with \(3\gamma+2\theta<1/32\).
A higher available moment may first be decreased to an exponent in this interval.
The conditional raw mean of a centered original upper entry is \(O(T^{1-s})\), the conditional centered absolute variance tends to one, and its centered normalized bound is \(2/q\).
In a physical row the mean norm is \(O(T^{1-s})\) and the deterministic centered norm is \(O(\sqrt N/q)\).
The cross terms in the conditional quadratic form at height at least \(a=N^{-31/32}\) thus cost \(O((T^{1-s}\sqrt N/q+T^{2-2s})/a)\).
The leading power is \((2-s)/2+31/32<0\), which absorbs the logarithms; the linear mean error \(T^{1-s}/a\) also vanishes.
The variance substitution rests on bounded minor diagonals and has total error \(o(1)\).
The row splitting and Bernstein estimates in the fixed bootstrap require independence of whole scalar entries, their variance bound and the normalized absolute cutoff, not independent real and imaginary parts.
The minor guard is measurable before its row is drawn.
At low heights the isolating annulus and Schur inverse return each diagonal block close enough to the positive physical boundary value that its imaginary part has a fixed positive lower bound.
The same induction gives \(o_D(1)\) off-diagonal blocks on the mesh, and works when diagonal noise is absent.

Ward's identity, normality of the Hermitian resolvent and fixed block size bound each row and column squared-norm sum by \(C/a\).
The number of entries above \(N^{-\gamma-\theta}\) excluding the diagonal in any such row or column is at most \(CN^{2\gamma+2\theta}/a\).
After conditioning on the base, the independent flags on unordered edges touching this set have total mean at most \(C\log^{3s}(N+3)N^{2\gamma+2\theta+\gamma_0-1/32}\), a negative power with slack.
The same factorial tail estimate controls the total flagged site count by \(2N^\gamma\) with arbitrary polynomial failure.
For each fixed desired exponent \(D\), choosing a sufficiently large constant count \(k_D\) absorbs all site, color, direction and mesh unions.
Each exceptional edge supplies at most two endpoints; the corresponding off-diagonal contributions are \(O(k_D)o_D(1)\) and the small ones add at most \(2N^{-\theta}\).
Thus the sum estimates on both sides control the norm of the off-diagonal part of \(G_{SS}\), leaving \(\operatorname{Im}G_{SS}\ge(c/2)I\) on the entire sampled site space.
The row and column restrictions of \(G\) have uniformly bounded norm independently of \(D\) for large \(N\) depending on \(D\).

On the range of the actual Hermitian flagged perturbation \(V\), its inverse is Hermitian without an upper or lower magnitude assumption.
The strictly positive imaginary part of the compressed base resolvent gives smallest singular value at least \(c/2\) for \(V_1^{-1}+J^*G_{SS}J\).
The resolvent identity hence bounds the restored block correction by \(2(K+1)^2/c\), regardless of the possibly unbounded signed weights, and vanishes on an empty range.
This keeps every original upper entry.
The mesh interpolation error is at most \(N^{-4}N^{62/32}=o(1)\), and a fixed positive-height resolvent bound covers the upper part of the interval deterministically.
The cutoff applies only to original raw diagonal coordinates; the slow threshold based on their second moments gives vanishing all-size modification probability and dyadically summable modification probabilities.

For determinant use the isolated-root and strictly positive imaginary-part hypotheses and the support-difference condition on each actual reducing block at the prescribed real energy.
The bounded positive-support neighborhoods survive the growing diagonal cutoff.
The upper laws remain independent of the endpoint labels; the diagonal-free experiment uses the very same upper sample.
The two arbitrary-polynomial local bounds may absorb the polynomial costs of the central endpoint count conditionings.
The separate path-wide diagonal energy bound costs \(O(N^{-1/4})\) once before those divisions and uses only the original finite second moments.
With \(a=N^{-31/32}\), the leakage \((2a+C\sqrt a\,N^{1/8})/N^{-1/3}\) tends to zero.
This reproduces the \(N^{-3}\) floor with \(O_E(N^{-1/4})\) failure on the diagonal-censored model, and the original diagonal comparison is charged once afterwards.
There is no upper-tail comparison probability after this step.
The positive support difference supplies an invertible deterministic evaluation on each block and hence a finite free logarithm as in the fixed determinant proof.
The original-centered clipped logarithm and the genuine original floor give full-dimension convergence in probability and dyadic almost-sure convergence under every coupling.
The clipped upper envelope then gives the full-sequence almost-sure limsup.
Combining the finitely many block logarithms uses the channel dimension weights and the \(1/(mN)\) normalization.
The claim is pointwise at energies meeting these hypotheses; it does not extend the subfourth moment bounds to an arbitrary isolated root lacking positive imaginary part.

The cited bounded-base bootstrap, diagonal sampling path, finite-target clipped limit and their moment and conditioning interfaces were inspected at their fixed mathematical scopes.
The changes in mean, flag counting, positive compression, exact unbounded range inverse and normalization were checked directly.
No new external local-law theorem or unregularized determinant expectation is used.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Exact statement](../../claims/Yin_C_F0374_v3.md#statement) | Moment, isolated positive root, two block-resolvent experiments, diagonal modification and blockwise ordinary determinant limits. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Independent conditional base](../../claims/Yin_C_F0374_v3.md#argument) | Exact original upper law, exponent choices, restored means and variances, root bootstrap and off-diagonal estimates. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Flagged-site compression](../../claims/Yin_C_F0374_v3.md#sample) | Conditional counting for the Ward exceptional sets, endpoint and mesh unions, row/column sums and positive imaginary part. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Unbounded restoration and determinant](../../claims/Yin_C_F0374_v3.md#restore) | Exact range inverse with arbitrary weights, interpolation and original-law spectral logarithm. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Isolated-root contract](../../claims/Yin_C_F0374_v1.md#statement) | Fixed Hermitian coefficients, positive-height uniqueness, and isolated invertible boundary root. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Base row estimates](../../claims/Yin_C_F0374_v1.md#row) | Complex whole-entry Bernstein, decoupling, minor measurability and row-mean errors. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Physical block continuation](../../claims/Yin_C_F0374_v1.md#continuation) | Positive-height initialization, uniform subminor bounds and return to the isolating neighborhood. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Diagonal tails](../../claims/Yin_C_F0374_v1.md#censor) | Slow normalized threshold with finite second moments. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Independent replacement](../../claims/Yin_C_F0374_v2.md#replacement) | Sampling independent flags before restoring original uncensored tails. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Conditioned determinant floor](../../claims/Yin_C_F0374_v2.md#floor) | Full and zero-diagonal block estimates, conditional path transfer and modification probabilities. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Positive diagonal support](../../claims/Yin_C_F0356_v8.md#floor) | Actual support neighborhoods, finite free target, shared upper experiment and normalized block assembly. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Path energy](../../claims/Yin_C_F0356_v7.md#energy-leakage) | Unconditioned single payment for the finite-second-moment diagonal energy and available-site estimate. |
| [Subfourth-moment bulk whole proof](#subfourth-bulk-whole-proof) | [Original clipped logarithm](../../claims/Yin_C_F0186_v40.md#determinant) | Finite normalized target and all-coupling polynomial clipping in the centered input model. |
