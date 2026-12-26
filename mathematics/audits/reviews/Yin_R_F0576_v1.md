---
author: Yin
---

# Sharp diagonal bounds for ordinary matrix polynomial potentials

## Finding

At 2026-12-26T08:47 UTC I independently reviewed the full [candidate of 2026-12-26T08:42](../../claims/Yin_C_F0573_v1.md#decision-offset-candidate) for Yin.
I was a separate agent outside proof development and received the fixed claim, its specified mathematical inputs and the review instructions.
I checked the statement, proof, law quantifiers and example without development correspondence, author defenses or prior review findings.

**The argument supports all three statements at the indicated scope.**
I found no gap requiring repair.
The guarantee quantifies over each admissible sequence of upper laws with the diagonal laws fixed.
It supplies no common rate over such sequences.
The general pathwise conclusion assumes weak convergence on the path in question.
This review makes no Task completion finding.

### Centering and the diagonal hypothesis

With \(r(v)=\min(1,\|v\|^2)\), resampling a single coordinate gives
\[
 \|\pi e_j\|^2\,\mathbb E r(y_{ij}-y'_{ij})
 \le \mathbb E r(\pi(y_i-y'_i))\le 4\mathbb E r(\pi y_i).
\]
The copy has the same vector law by independence.
Averaging supplies the deterministic centers on visible coordinates, also when the expectation is zero.
Discarding invisible coordinates and subtracting the invisible part of the center leave all noisy diagonal blocks of the flag unchanged.
The finite characteristic polynomial agrees first on the regular levels and then identically.
The remaining vector is \((y_i^0-c_i)+\pi c_i\), whose expected truncated square is controlled by a constant times \(\mathbb E r(\pi y_i)\).
Independence survives, so the hypotheses of the weak probability theorem hold and bounded concentration gives summable fixed-tolerance deviations for the exceptional site fractions.

The word chains have a unit triangular pivot with determinant one at every size and free logarithmic determinant zero.
Thus every size is exact.
The free measure has no mass outside the norm disk.
Indeed, for \(T=P(s)\) and \(|z|>\|T\|\), applying the Wirtinger derivative \(\partial_z\) to the normalized trace of \(\frac12\log((z-T)^*(z-T))\) gives \(\frac12(\operatorname{tr}_m\otimes\tau)((z-T)^{-1})\) by local power series and cyclicity.
This is holomorphic, so the Brown potential has zero Laplacian there.
The modified centered kernel is continuous into each disk \(L^q\) and tends to the constant \(\log R\) at infinity.
Consequently weak convergence on any path gives (3) on every indicated disk and exponent, while convergence in probability gives all the asserted moments by boundedness.
The almost-sure consequences of the all-index comparison use only the sizes and hypotheses giving its weak limit.

### The upper estimate

The row factor is the continuous matrix function \(f(A_iA_i^*)\) with \(f(t)=1/\max(1,\sqrt t)\).
It has determinant \(\exp(-J(A_i))\) even at deficient rank.
On the compact arcs, a change requires \(\|y_i\|\) above a fixed positive threshold after the preceding translation.
Hence the total rank change is \(o(n)\) almost surely.
At each fixed regular level the singular law therefore has the same weak limit as before scaling.

Write \(Z_j\) for the zero-diagonal inputs.
The small and large entry estimates bound \(n^{-1}\sum_k s_k(Z_j)^{1/2}\) almost surely uniformly in \(n\), without using any diagonal moments.
Tensoring with bounded channel matrices repeats each input singular value at most \(b_\alpha\) times up to a bounded factor.
Left contractions preserve these bounds, and for a sum of \(d\) terms the singular value at decreasing index \(d(k-1)+1\) is at most the sum at index \(k\).
Including the bounded scaled drift and diagonal proves a uniform normalized half-power bound for the scaled block on the arcs.
Since \(\log t=o(\sqrt t)\) at infinity, this gives vanishing positive logarithmic tails and a uniform upper bound for the scaled log determinant per site.
Clipping from below and then removing the clip yields (9) with weight \(b_\alpha\) for normalization by \(n\).

The regular arcs admit measurable sheet choices.
The matrix function above also ensures measurability for Fubini, which gives (9) at almost every angle on a common event.
Finite separation controls every minor uniformly on the arcs, so the additive cost in replacing \(J(A_i)\) by its upper estimate is bounded and confined to the exceptional sites.
The basis and noiseless terms cancel, leaving the sum of the site terms divided by \(mn\).
This also covers an empty noisy flag, with \(F=0\).
The resulting majorant for \(U_{\nu_n}-S_n\) is uniform in \(n\) and integrable in angle on each such path.
The circle mean formula includes roots on the circle by domination near equality of the radii using \(|1-te^{i\theta}|^2\ge 2\sin^2(\theta/2)\) for \(1/2\le t\le1\).
Reverse Fatou gives the estimate at \(R'\), and increasing the radius to \(R\) can only decrease the centering term.
For moments, Hadamard's inequality after scaling uses row energies of expectation \(g(n-1)/n\).
The logarithm of one plus this energy has bounded moments of every finite order, so Jensen at any order greater than \(\max(1,p)\) supplies uniform integrability of \((c_n-S_n)_+^p\).

### Sharpness and the law quantifiers

Strict expansion excludes a common noise kernel by the line test and likewise for the adjoint, with activity sufficient in dimension one.
For circular Gaussian entries the truncated difference variance summed in a column tends to two since the raw cutoff is \(\sqrt{n/d_n}\to\infty\).
The real coordinate standard deviations \(1/\sqrt{2n}\) and perpendicular directions give weight one and \(a_n=O(\log n)\).
The projected polynomial formula therefore applies.
Weak convergence absorbs the bounded continuous difference of the two log centerings, proving (4).

On a disk \(D\) the norm of the constant \(c_n\) is \(|D|^{1/q}c_n\).
The Laplace product for independent \(u_i\) gives (5) exactly for convergence of their sum in probability.
Under (5) the small terms and the count of terms above one have bounded exponential moments, and the large terms give the additional test (6) by independence and restriction to disjoint single exceedances.
Together with (2) and (3) these sum tests give sufficiency, including \(0<p<1\).
For Gaussian uppers, (3) and (4) force (5) whenever the ordinary potential converges in probability.
To verify necessity of (6), I checked the one-site replacement estimate for \(\ell(\nu_n)-\ell(\mu)\).
Convergence of the ordinary potentials in the indicated moment forces this scalar error to vanish in that moment by subtracting the bounded centered kernel error on one disk.
A deterministic replacement costs at most \(1/n\) in the averaged truncation, so convergence along every such sequence bounds the conditional probability of \(|\ell(\nu_n)-\ell(\mu)-S_n|>1/2\) by \(o(1)\) uniformly over sites and replacements.
Excluding any other exceedance costs \(o(1)\) by (5).
Thus the \(p\)-th moment of the scalar log error dominates \(2^{-p-1}\) times the sum in (6) eventually, even for arbitrarily rare large terms.

Summability gives \(S_n\to0\) almost surely in every coupling.
On every path satisfying this limit and (2), the deterministic kernel argument works along any weakly convergent subsequence with limit \(\mu\).
If (7) fails, independent sizes and Gaussian uppers give weak convergence almost surely and infinitely many offset exceedances almost surely.
For a prescribed diagonal coupling, in the Gaussian extension the event of ordinary potential convergence agrees up to null sets with \(\{S_n\to0\}\).
The projected norm comparison changes the two sums by multiplicative bounds and an additive error controlled by the exceptional fraction.
Its fixed-tolerance probabilities are summable and its moments vanish, so all vanishing tests transfer.

### Fixed diagonal laws in the product example

Each exceptional normalized upper entry has variance \(n^4 n^{-5}=1/n\).
The fraction of such entries is \(O(h_n/n)\), and the probability that any is nonzero is \(O(nh_n n^{-5})\), summable.
Eventually the second input vanishes on the selected rows and columns, giving a block triangular product with \(h_n\) zero roots and the indicated principal product.
Before imposing this event the two remaining inputs divided by \(\rho_n\) have Gaussian upper variance \(1/N\) and \(o(N)\) exceptional diagonal sites.
The two occurrence lists suffice since increments of \(h_n\) occur only at isolated squares.
Applying (4) on each list respects the original coupling.
The one-site product error contributes \(O(k_n/N)\), and \((k_n-h_n)/k_n\to\lambda\) includes both endpoints.
The root weight \(N/n\to1\) and the dilation error is bounded by \(|\log\rho_n^2|\).
Thus \(c_n\to\lambda c\) for each fixed \(\lambda\).
Bounded \(S_n\), the positive excess moments and the bounded centered kernel give uniform integrability of every finite power of the norm errors.

### Source scope

I checked the fixed project inputs at their uses and the linked free determinant and trace conventions.
I found no unresolved source or applicability issue in this argument.
This finding uses the established input theorems at the indicated scopes without a new audit of all their antecedents or of the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Offset theorem](../../claims/Yin_C_F0573_v1.md#statement) | All matrix polynomials, projected truncation, (2)–(4) and all stated modes. |
| [Finding](#finding) | [Guarantees](../../claims/Yin_C_F0573_v1.md#criteria) | Universal law quantifiers, (5)–(7), prescribed coupling, subsequences and projected replacement. |
| [Finding](#finding) | [Product example](../../claims/Yin_C_F0573_v1.md#example) | Full statement and proof, including both endpoints and norm moments. |
| [Finding](#finding) | [Whole argument](../../claims/Yin_C_F0573_v1.md#argument) | Translation, centering, all subsequent estimates, equivalences and example. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_F0573_v1.md#upper) | Scaling, singular logarithms, angular integration and excess moments. |
| [Finding](#finding) | [Attainment](../../claims/Yin_C_F0573_v1.md#attain) | Gaussian equality and both directions of all guarantees. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg condition and diagonal truncation. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the diagonal and coupling questions. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Disk norms and their absolute moments. |
| [Finding](#finding) | [Matrix word chains](../../claims/Yin_C_F0394_v1.md#planar) | Exact matrix realization at every dimension. |
| [Finding](#finding) | [Word order](../../claims/Yin_C_F0385_v15.md#linearization) | Unit pivots and ordered scalar terms used entrywise. |
| [Finding](#finding) | [Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Brown potential and free normalization. |
| [Finding](#finding) | [Block traces](../literature/HS07/Yin_U001.md#block-trace-weights) | Bounded triangular determinant weights. |
| [Finding](#finding) | [One-site function](../../claims/Yin_C_F0520_v1.md#statement) | Separating sets, growth comparison for the product and block sum. |
| [Finding](#finding) | [Invisible space](../../claims/Yin_C_F0520_v1.md#invisible) | Invariance for site changes at all characteristic levels. |
| [Finding](#finding) | [All-index comparison](../../claims/Yin_C_F0571_v1.md#assembly) | Weak limit only in its qualifying exact cases. |
| [Finding](#finding) | [Projection and product](../../claims/Yin_C_F0521_v1.md#remove) | Independence after translation, norm comparison and product growth. |
| [Finding](#finding) | [Probability theorem](../../claims/Yin_C_F0418_v6.md#statement) | Exact everywhere with invertible unit triangular denominator. |
| [Finding](#finding) | [Numerator flag](../../claims/Yin_C_F0418_v6.md#generic) | Regular sheets, basis term and free block identity. |
| [Finding](#finding) | [Strict decomposition](../../claims/Yin_C_F0424_v1.md#flag) | Finite exclusions and strict specialization. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0424_v1.md#pairs) | Two joint kernels for active noise. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Bounded continuity after adjusting the radius. |
| [Finding](#finding) | [Weak singular laws](../../claims/Yin_C_F0397_v1.md#weak) | Almost-sure convergence for fixed block coefficients. |
| [Finding](#finding) | [Input tails](../../claims/Yin_C_F0393_v1.md#paths) | Half-power estimate with zero diagonals only. |
| [Finding](#finding) | [Block identities](../../claims/Yin_C_F0510_v1.md#comparison) | Finite and free normalizations and cancellation. |
| [Finding](#finding) | [Row and moment estimates](../../claims/Yin_C_F0521_v1.md#moments) | Hadamard bound without direction assumptions and one-site necessity in the Gaussian case. |
| [Finding](#finding) | [Column assumptions](../../claims/Yin_C_F0518_v1.md#strict) | Joint kernels and column truncation in every noisy block. |
| [Finding](#finding) | [Direction test](../../claims/Yin_C_F0515_v1.md#examples) | Independent perpendicular Gaussian coordinates. |
| [Finding](#finding) | [Polynomial formula](../../claims/Yin_C_F0521_v1.md#polynomial) | Gaussian equality and necessity for positive moments. |
| [Finding](#finding) | [Projected assumption](../../claims/Yin_C_F0521_v1.md#projection) | Exact scope of diagonal relaxation. |
| [Finding](#finding) | [Independent sums](../../claims/Yin_C_F0465_v1.md#modes) | Laplace, large summands and every positive finite moment. |
