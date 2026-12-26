---
author: Yin
---

# Independent review of the finite tests for Lindeberg necessity

<a id="finding"></a>
## Finding on the whole criterion

On 2026-12-26T02:57 UTC, an isolated agent reviewing for Yin found the statement and complete proof of [F0538 v1](../../claims/Yin_C_F0538_v1.md#statement) valid at their stated scope.
The reviewer took no part in development and received the fixed candidate, the applicable Task and model, and access to the mathematical inputs below.
The reviewer checked the argument directly without prior review findings or proposer discussion.
This covers the universal converse for each chosen letter of a fixed selfadjoint matrix polynomial and all the stated witness and convergence assertions.
The hierarchy gives no termination bound and settles only this part of Axis A.1.

### Pencil and walk comparison

The unit triangular chains multiply the letters in the prescribed order, with linear terms also allowed in the selfadjoint affine block \(D\).
Inverting \(J\) exchanges the two auxiliary blocks and inserts \(Q^{-*}\) above and \(Q^{-1}\) below.
Thus the two ports give the Hermitian part of \(FQ^{-1}G=D-P\).
Multiplication by the given lower triangular factor and its adjoint restores the off-diagonal blocks and adds \(D-P\) to \(P-tI_m\).
Both directions of the congruence are polynomial, and either sign contributes exactly \(qn\) negative auxiliary directions, also for singular \(P-tI_m\).
The dummy block covers constants.

For diagonal erasure, (D-trunc) makes the expected fraction above any fixed positive threshold tend to zero.
Truncating the singular values of the off-diagonal inputs at a large fixed bound first costs arbitrarily little expected rank fraction by their second moments.
On the retained parts the remaining diagonal errors cost arbitrarily little in norm by telescoping, so bounded continuous spectral tests have the same limits.
This step needs no off-diagonal Lindeberg assumption.
The tail in normalized units has the factor \((n-1)/n\) relative to (L-off), and the two bounds following (4) give exactly the claimed loss criterion.

For a singleton colored edge the absolute value of its mean after truncation is at most \(1/(nK)\) by the discarded first moment.
With the higher moment bounds this leaves a factor \(n^{v-1-b'}\) for each pattern.
Equality in \(v-1\le b'\) requires a tree with one color per edge.
Balancing crossings in both directions then gives exactly (2), regardless of phases.
Repeated labels in the unrestricted average cost \(O(1/n)\) for fixed tests, and reversal conjugates the channel coefficients while preserving weights.
The tree count at each even order survives passage to a weak limit by the next even bound.
By (6) the \(r\)-th absolute moment is at most \((C(2r+1))^r\), enough for an exponential moment at fixed cutoff.
The free trace uses the unit covariances of like semicircular letters and the ordered channel products.

### Quantifiers and finite sizes

Deleting one unordered pair in one color costs at most \(2h\) in rank, for an expected fraction at most \(d(n-1)/(nK^2)\) in total.
Hence (1), the minorant, and the closed half-line upper bound give every fixed finite list with the stated preliminary slack.
Rounding up preserves membership at every integer cutoff including equality, and the sum of the retained exponents on a tree is at most its word length.
Thus the rounding error summed over tests and loss is at most \(C_a/M_a\).
For the sampled types, internal collisions of a vertex list bound the bias, and only pairs of lists sharing an index can contribute covariance.
The resulting expected absolute error per integrand is at most \(B_0(v^2/N_a+\sqrt{2}v/\sqrt{N_a})\).
This gives the claimed simultaneous bound, including the two-variable loss.
Together the errors are at most \(5/(64a)\).
At the finitely many levels requiring a prescribed pair the extra test error is below \(1/(4a)\), still leaving slack even after the initial \(1/(4a)\).
Those levels contribute positive lower bounds \(\epsilon_0/N_a^2\), and all other levels retain at least \(\epsilon_0/2\).
The sizes are independent of \(e\), so one smaller positive rational works throughout.

Conversely the total probability spent on nonzero grid points is at most \(M_a^2/n\) at fixed level.
The remaining atom pair supplies exactly \(w_0/n\) in variance, including either endpoint \(w_0=0,1\).
Only mass originally at zero moves in the squared-mass description, so no cutoff atom is lost.
Balanced site counts and negligible site collisions recover every required finite average.
Taking starting sizes sufficiently large gives a single sequence with error at most \(2/a\) in each test inequality relative to its limiting bound and with loss liminf at least \(e\).
Thus some fixed positive threshold witnesses failure through all sufficiently large sizes.

### The limit at an atom and the convergence modes

The separation argument in (7) works because Hölder leaves an exponential moment for the annihilator, making its Fourier transform analytic near the real axis.
Gaussian convolution and approximation of the identity give uniqueness.
Weighted \(L^4\) approximation of the cut inverse square root controls \(xf^2\) in \(L^2(\gamma)\).
This yields the open negative mass from below and the reflected closed mass from above, even with an atom at zero.
Both optimizations apply along the same extraction for each fixed \(K,t,o\), since every rational test pair eventually occurs.

Uniform expected tightness for \(V^{-1}\) follows by cutting the inputs in singular value and telescoping this fixed polynomial.
For \(y\) in the indicated intersection, \(z=V^{-1}y\) satisfies \(\|z\|\le L\|y\|\) and the signed pencil form on \(z\) is at most \(-\delta\|y\|^2\).
Thus the closed pencil half-line at \(-\delta/L^2\) bounds the open output count after the stated dimension losses.
The two weak-limit inequalities have the required directions.
Using (8) leaves total error at most \(\epsilon_L+2d/K^2\) before rescaling by \(h/m\), independently of the extracted pencil law.
After the three limits, taking rational thresholds decreasing to \(x\) gives both \(\nu((-\infty,x])\le\mu((-\infty,x])\) and \(\nu((x,\infty))\le\mu((x,\infty))\).
These complementary bounds force equality.

The row groups give bounded differences of order \(1/n\) for each fixed compactly supported piecewise linear test, hence summable deviation bounds.
For the constructed laws the entry cap gives the stated variance bound and a Bernstein upper tail of order \(\exp(-c n^{3/4})\) for a unit deviation.
Neither summability argument requires independence across dimensions.
Grouping output singular values gives the \(2/k\) power estimate, so the positive log moments converge pathwise and have uniformly bounded moments of every finite order.
The bounded centered kernel and higher moment bounds give the disk conclusions by uniform integrability, with simultaneous pathwise limits by integer enlargement.
The planar Laplacian kills scalar centering and recovers smooth spectral tests, whose boundedness and the unit limiting mass give mean weak convergence.
The same witnesses have zero diagonals, so restricting their raw second moments changes no converse.
Joint necessity is the conjunction over the active letters.

### Source scope

The BMS17 excerpt supports the scalar doubling convention, and the matrix identity was checked above.
The three other cited preprints were inspected at the passages bound below.
Mal17 supplies the colored walk mechanism and BSSS22 the position-dependent even moments for a single symmetric matrix.
Neither limit theorem is used to infer (5).
In particular, Mal17 v1 Definition 2.5 literally requires fewer than \(\lfloor L/2\rfloor\) edges.
At \(L=2\) this would omit the one-edge walk and make (2.4) inconsistent with Corollary 2.9(1) for positive second moment.
The candidate includes the equality case by its own partition count.
The weighted measure in (7) satisfies the one-dimensional Carleman hypothesis of dJ03 by the exponential moment bound, with support at zero immediate separately.
The local density argument also proves the required case directly.
This review covers the cited mechanisms and local adaptations, without a full audit of the external proofs, comparison with journal versions or a new review of unrelated conclusions in the accepted inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Criterion](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Criterion](#finding) | [Statement](../../claims/Yin_C_F0538_v1.md#statement) | All quantifiers, both implications, witnesses, diagonal classes and convergence modes. |
| [Criterion](#finding) | [Argument](../../claims/Yin_C_F0538_v1.md#argument) | Whole proof, including (4)–(6) and all sections bound below. |
| [Criterion](#finding) | [Pencil](../../claims/Yin_C_F0538_v1.md#pencil) | Polynomial congruence, both signs and channel normalization. |
| [Criterion](#finding) | [Tests](../../claims/Yin_C_F0538_v1.md#system) | Ordered expansion, finite constraints, constants and sizes. |
| [Criterion](#finding) | [Walks](../../claims/Yin_C_F0538_v1.md#walks) | Diagonal removal, heterogeneous complex entries, truncation, moments and exponential bound. |
| [Criterion](#finding) | [Forward direction](../../claims/Yin_C_F0538_v1.md#forward) | Rank loss, sampling, rounding, small levels and common positive loss. |
| [Criterion](#finding) | [Realization](../../claims/Yin_C_F0538_v1.md#realization) | Grid probabilities, exact variances and all-size construction. |
| [Criterion](#finding) | [Signs](../../claims/Yin_C_F0538_v1.md#signs) | Weighted density and both one-sided tests. |
| [Criterion](#finding) | [Output limit](../../claims/Yin_C_F0538_v1.md#limit) | Tightness, inverse congruence, half-lines, atoms and concentration. |
| [Criterion](#finding) | [Modes](../../claims/Yin_C_F0538_v1.md#modes) | Pathwise bounds, moments of disk errors and converse via the Laplacian. |
| [Criterion](#finding) | [Contract](../../tasks/Yin_T_F0012_v4.md#contract) | Fixed channels, coupling and mode conventions, and limits of this partial result. |
| [Criterion](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Polynomial-specific off-diagonal necessity in the selfadjoint class. |
| [Criterion](#finding) | [Model](../../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, variance, (L-off) and diagonal conditions. |
| [Criterion](#finding) | [Quadratics](../../claims/Yin_C_F0537_v1.md#statement) | Scope comparison only. |
| [Criterion](#finding) | [Matrix chains](../../claims/Yin_C_F0394_v1.md#planar) | Final paragraph on entrywise assembly. |
| [Criterion](#finding) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Ordered monomial and unit triangular inverse. |
| [Criterion](#finding) | [Diagonal erasure](../../claims/Yin_C_F0397_v2.md#weak) | Mean spectral comparison under (D-trunc). |
| [Criterion](#finding) | [Rank and norm errors](../../claims/Yin_C_F0397_v1.md#weak) | Initial argument before off-diagonal truncation. |
| [Criterion](#finding) | [Row groups](../../claims/Yin_C_F0186_v4.md#row-concentration) | Independent blocks, variation and summability. |
| [Criterion](#finding) | [Potential theorem](../../claims/Yin_C_F0393_v1.md#statement) | Hypothesis boundary only. |
| [Criterion](#finding) | [Power estimate](../../claims/Yin_C_F0393_v1.md#proof) | Deterministic singular value grouping. |
| [Criterion](#finding) | [Sample estimate](../../claims/Yin_C_F0393_v1.md#paths) | Bounded summand argument only. |
| [Criterion](#finding) | [Kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Centering, continuity, integer enlargement and uniform integrability. |
| [Criterion](#finding) | [BMS17](../literature/BMS17/Yin_U001.md#anderson-selfadjoint-linearization) | Recorded arXiv v3 Corollary 3.5 doubling formula. |
| [Criterion](#finding) | [Mal17 source note](../literature/Mal17/readme.md#unaudited-discovery-overview) | Edition and scope of the comparison. |
| [Criterion](#finding) | [Mal17 v1](../../literature/pdf/Mal17--arxiv-v1.pdf) | Pages 3, 9–10, Definitions 1.2, 2.5–2.6, Proposition 2.8 and Corollary 2.9(1). |
| [Criterion](#finding) | [BSSS22 source note](../literature/BSSS22/readme.md#unaudited-discovery-overview) | Edition and distinction between tree labels and matrix colors. |
| [Criterion](#finding) | [BSSS22 v1](../../literature/pdf/BSSS22--arxiv-v1.pdf) | Pages 5, 30–31, (2.1), §5.5, (5.10) and Result 5.3. |
| [Criterion](#finding) | [dJ03 source note](../literature/dJ03/readme.md#unaudited-discovery-overview) | Edition and one-dimensional specialization. |
| [Criterion](#finding) | [dJ03 v2](../../literature/pdf/dJ03--arxiv-v2.pdf) | Pages 1 and 5, measure class and Theorem 2.3. |
