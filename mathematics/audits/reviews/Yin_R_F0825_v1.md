---
author: Yin
---

# Independent review of Brown convergence for the weighted eight-channel denominator

## Finding

At 2026-12-27T20:38 UTC, an isolated agent for Yin independently checked the complete [candidate of 2026-12-27T20:35](../../claims/Yin_C_F0821_v1.md#decision-row-weights-candidate).
The reviewer took no part in development and received the fixed candidate, its specified mathematical inputs and the scope of the assignment.
The inspection used the linked definitions of the physical equations and the applicable rules, with no development discussion, author defense or prior review of the candidate.
I checked the uses of the established inputs below and the quantitative estimates needed from their proofs.
This finding does not re-audit the entire proof of each input or any external source.

**Verdict.** The argument proves the statement, the fixed-weight test and the claimed obstruction to full first matching.
I found no gap requiring repair.
For each fixed positive weight outside the deterministic exceptional set, each coupling gives probability one to both limits through all sizes.
The exceptional set is common to the couplings.
The probability-one event may depend on the weight and the coupling.
Convergence in probability and the ordinary potential moment limits include weight one.
Almost sure convergence at weight one remains subject to the stated summability test.

### Reference and determinant

The prescribed letters have off-diagonal variance \(1/n\), a maximal possible entry modulus tending to zero and zero diagonal.
The lower bound for \(\Gamma(s)^*\Gamma(s)\) is \(2I\), so elimination of the identity slots gives the required bounded free inverses.
For the finite denominator, substitution in the two kernel equations yields \(K\) and \(L_1\) as in the candidate.
Since \(S_t^{-2}L_1=L_t\), the normal equation for the least-squares problem and the constraint \(K^*y=0\) give exactly \(T_t\).
The correction to \(b\) is \(-L_t(I_k+tV^*V)^{-1}L_1^*b\), also well defined at zero.

For the enlarged \(N\) with source \((0,b,0)\), the first variable is \(E_0Uc\), and solvability of the middle equation fixes \(c=-L_1^*b\).
The last equation imposes \(K^*y=0\), hence uniquely determines the middle solution even when the last variable has a kernel component.
With zero source only that last kernel remains, and the first copy of \(\ker A\) exhausts the left kernel by dimension.
This verifies the Moore–Penrose realization on every sample.

The full numerator has the three diagonal groups \(A,M_z,A\).
The outer groups are constant and admit an invertible scalar substitution.
Adding noises five and six isolates the \(Y\) slot, so the noise span contains all first row and column units, including the first diagonal unit.
These give strict expansion together with an invertible denominator substitution on the denominator inputs.
They force the stabilizer of the noises to be inverse scalars, leaving the level dependence in the drift.
An all-positive transpose equivalence would send a family of units with a common image line to units with distinct image lines.
A negative sign on an active noise instead gives a separation contribution at least \(1-2/n\).
Noise twenty-four occurs only in the single nonconstant group and its denominator coefficient and adjoint vanish on the respective outer kernel components at every site.
This checks the rank equality and gives all \(n\) sites in (38) of the joint convergence theorem, proving (8) under every coupling.

In the complementary square of \(\mathcal A_0(z)\), elimination leaves the identity exchange between the added space and \(E_0\ker\Gamma\), and the Schur determinant on the orthogonal complement gives the product of the positive squared singular values.
The difference \(L_t-K(I_k+tV^*V)\) is orthogonal to \(\operatorname{ran}L_1\).
Each column therefore equals \(Qy\) for a \(y\) with \(K^*y=0\), which justifies the determinant multiplier without a residual bottom row.
The inverse on denominator sources has leading block \(T_t\).
This gives (9), including the empty border and the case \(\Gamma=0\).
Only the last \(k\) columns vary, giving (11) off the finite reference spectrum.

### Potentials and the weight test

After padding \(M_z\), interlacing costs \(O(k/n)\) for any fixed lower truncation of the log on the eventual bounded singular range.
This includes the padded zeros and is uniform for bounded complex weights.
The weak singular limit uses nine channels with trace divided by \(n\), so the free Schur identity gives \(h+U_\mu\) with coefficient one on each term.
Removing the truncation after taking the upper limit proves the required upper estimate, also on the complex unit circle before division by the complementary determinant.

For any bounded sequence of nonnegative weights along which the empirical measures tend weakly to \(\mu\), continuity of the centered kernel gives local norm convergence after subtracting \(\ell\).
Along a further subsequence of each subsequence there is a common point of centered convergence, finite limiting potential and the upper estimate (10).
Subtracting the centered values there bounds the upper limit of \(\ell\) by \(\ell(\mu)\), and lower semicontinuity supplies the other bound.
This applies first to the reference.
Without weak convergence, integration of the uniform upper estimate on the unit disk against normalized area and the centered norm bound still bound \(\ell\).
Hence higher local powers are uniformly bounded on the path.

The circle mean of the log ratio in (11) is nonnegative, including when a factor has an integrable logarithmic singularity on the circle.
Its normalized upper bound tends to zero along a further subsequence with almost everywhere convergence of the normalized reference log, proving (12) in area measure.
If \(A_n,B_n\) are the normalized sums of positive and negative parts of \(\log|1+t\eta_j|\), respectively, then \(A_n\to0\) in area measure and
\[
  U_{\nu_t}-U_{\nu_0}
    = A_n-B_n-n^{-1}\log\det(I_k+tV^*V)
\]
away from the finite spectra.
The last term vanishes uniformly on bounded positive weights.
Thus vanishing of \(B_n\) is equivalent to ordinary convergence in area measure, and \(B_n\le A_n+n^{-1}\log^-|P_t/P_0|\).
Higher disk norms upgrade area convergence to every finite local power.
The distributional Laplacian gives vague convergence, which is weak convergence since \(\mu\) has mass one.
Integer disks and integer norm exponents suffice for the simultaneous local assertions.

At weight one the discarded terms cost at most \(2n^{-\delta/2}\) eventually.
A common rational tolerance for the value and the area suffices by taking it smaller than both desired tolerances.
Summability implies the almost sure conclusion for every coupling.
If a series diverges, independent sizes give infinitely many violations almost surely, which contradict the necessary area condition on that coupling.

### Exceptional set and moments

For fixed data with \(P_0(z)\ne0\) and \(k>0\), a violation requires at least one factor of modulus less than \(e^{-\epsilon n/k}\).
On the indicated dimension event, each such factor restricts the real weight to an interval of radius at most the proposed mesh length.
At most four mesh intervals per factor suffice, also at the endpoints.
The event of a violation somewhere in a mesh interval is measurable by continuity and a countable dense subset.
Integrating this event before summing over intervals bounds the number with supremum of \(b_n\) above \(n^{-3}\) by \(8n^{4-\delta}\operatorname{area}(D_m)\).
This avoids replacing an integral by an unjustified interchange of supremum and expectation.
Every positive power of the mesh length beats that polynomial count summably.
Outside the countable union of limsup sets the expected restricted areas are summable for every required disk and tolerance.
The eventual dimension bound removes the restriction pathwise, and the inequality for \(B_n\) proves (13).

At each fixed \(t>0\) the scaled affine blocks satisfy the hypotheses for weak convergence in probability.
The preceding pathwise implication applies to an almost surely converging further subsequence of each subsequence.
The moment estimate gives a bound \(n(C/M)^{2\lceil\log n\rceil}\) on the probability that a letter has norm exceeding \(M\), and the upper binomial estimate also admits arbitrarily large polynomial decay by increasing its constant.
The lower degree exception count has exponential decay in \(n^{1-\delta}\), and the collision estimate sums to \(O(n^{-4})\).
The row count and tail net estimates have strictly negative exponential rates after choosing the small fraction and then the net tolerance.
On their intersection, (7) of the product estimate costs \(O(n)\) in the negative log, and the removed columns cost \(O(n^{1-\delta}\log\log n)\).
This verifies (14) with the claimed failure bound.
Even outside this event, the integer minor bound and the polynomial norm bound give \(O(\log n)\) as an upper bound on the potential on any fixed disk.
Applying the centered bound first on the unit disk and then on the requested disk gives the corresponding norm bounds.
The second moments of every fixed positive power of the error norm are therefore bounded, which proves uniform integrability.
Unit disk centering is continuous in the local norms, and weak convergence in probability implies convergence of the means against bounded continuous tests.

### Original full matching

On (20) the [ordinary exterior test](../../claims/Yin_C_F0502_v1.md#ordinary) excludes the isolated coordinates by using opposite inputs in the first two letters.
The [unprojected middle forcing](../../claims/Yin_C_F0659_v1.md#slots) can be arbitrary on the ordinary nonreserved sites, and the extra last source in the [original equation order](../../claims/Yin_C_F0621_v1.md#border) is perpendicular to the right kernel there.
The sixth row block of \(D_t\) at such a site is \(\sqrt t\,ap\,\mathbf1_k^*\).
The single-site force therefore gives the stated nonzero limit at infinity by positive definiteness of \(D_t^*D_t\).
Off the finite exceptional levels the Gaussian functional is nonzero almost surely, giving the asserted almost-every-level conclusion by integration.

The [common equations](../../claims/Yin_C_F0636_v1.md#statement) identify the response source with the full coefficient variation applied to the original column and force the response to vanish at the primary centers.
The variation in the first six channels of the first equation vanishes because the axes avoid the isolated sites.
Projection onto the right kernel thus eliminates the transverse border.
The sixth component of \(S_t r'\) on an ordinary site is \(ap\,\mathbf1_k^*u'\), which must vanish by any primary center.
The seventh marked row of the [matching equations](../../claims/Yin_C_F0643_v1.md#matching) then requires \(\xi_0Y_*ap\,\mathbf1_k^*u=0\), forcing \(\xi_0=0\).
The obstruction has the stated high-probability and dyadic almost sure qualifications for each fixed weight.
It concerns the full physical equations and gives no spectral counterexample.
The elementary polynomial example in the scope discussion correctly illustrates the possible loss at a specified weight.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0821_v1.md#statement) | Homogeneous model, all fixed positive weights, probabilities, ordinary and centered potentials, moments and coupling quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0821_v1.md#argument) | Whole argument beginning with the reference, its free value and application of the joint test. |
| [Finding](#finding) | [Polynomial](../../claims/Yin_C_F0821_v1.md#polynomial) | Complementary determinant, upper estimate and ordinary potential implications. |
| [Finding](#finding) | [Weight test](../../claims/Yin_C_F0821_v1.md#resonance) | Both implications, reduction at one and necessity of summability under independent sizes. |
| [Finding](#finding) | [Exceptional set](../../claims/Yin_C_F0821_v1.md#exceptional) | Integrated covers, Hausdorff dimension and almost sure convergence. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_F0821_v1.md#moments) | Estimates in probability and uniform integrability for every exponent. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_F0821_v1.md#obstruction) | Scaled forces and original full first matching with ordinary axes. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_F0821_v1.md#scope) | Weight one and the illustrative polynomial. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free inverse and singular finite evaluations for this family only. |
| [Finding](#finding) | [Long chain](../../claims/Yin_C_F0804_v1.md#statement) | Coefficients, expansion and nonconstancy. |
| [Finding](#finding) | [Free bound](../../claims/Yin_C_F0740_v1.md#pencil) | Four normalized differences and invertibility. |
| [Finding](#finding) | [Kernel and volume](../../claims/Yin_C_F0820_v1.md#statement) | Same letters, size bounds and normalized log product. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0649_v1.md#stable) | Fixed kernel constraints for the enlarged denominator. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0647_v1.md#statement) | Rank and sign conditions for one nonconstant type. |
| [Finding](#finding) | [Singular limit](../../claims/Yin_C_F0477_v1.md#arrays) | Affine numerator, all fixed levels and arbitrary couplings. |
| [Finding](#finding) | [Free Schur identity](../../claims/Yin_C_F0394_v1.md#proof) | Free trace normalization and elimination of the denominator. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Local norm continuity and the Laplacian implication. |
| [Finding](#finding) | [Probability theorem](../../claims/Yin_C_F0797_v1.md#statement) | Fixed scaled affine realization with the actual pseudoinverse. |
| [Finding](#finding) | [Norm and graph estimates](../../claims/Yin_C_F0820_v1.md#volume) | Failure rates through the tail net estimate. |
| [Finding](#finding) | [Product estimate](../../claims/Yin_C_F0820_v1.md#singular) | Order statistics and integer minors in the lower bounds. |
| [Finding](#finding) | [Isolation](../../claims/Yin_C_F0804_v1.md#parity) | Event (20) and its probability qualifications. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0804_v1.md#homogeneous) | Exclusion of isolated sites and the constant sixth component. |
| [Finding](#finding) | [Original forces](../../claims/Yin_C_F0803_v1.md#obstruction) | Gaussian probe, transverse border and matching equations under rescaling. |
