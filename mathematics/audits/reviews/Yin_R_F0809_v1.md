---
author: Yin
---

# Single-disk criteria and uniform test estimates for nested inverses

## Finding

At 2026-12-27T19:13 UTC an independent agent for Yin reviewed the complete [candidate of 2026-12-27T19:08](../../claims/Yin_C_F0805_v1.md#decision-universal-moments-candidate).
The reviewer took no part in development and received the fixed candidate, the indicated mathematical inputs and the applicable rules in isolation, without prior findings or proposer discussion.
I checked the argument throughout, including the use of the fixed theorems and the witness and tail arguments identified below.
I used the underlying spectral limit theorems at their stated scopes without reauditing their proofs.

**Verdict.** The equivalences, growth conclusions and uniform estimates are justified at the stated scope.
I found no gap requiring repair.
The pathwise conclusion on arrays is conditional on weak convergence, and the sharpness comparisons concern classes of expressions of a given exponent.
This finding covers an intermediate result for Axis C.

### One disk and one prescribed test

The finite test preserves individual eigenvalues by compression, with three child equations at each inverse and the larger size bound when a commuting part must be retained.
Thus a failed bound supplies witnesses at one size even when the offending inputs are singular.
The least exponent uses the nonnegative convention of the finite test, including exponent zero for uniformly bounded radii.
The array theorem uses the same finite evaluations, affiliated free inverses, and probability normalizations as the candidate.
In the second class the diagonal truncation is at most \(n^{-1}\sum_i\mathbb E|W_{j,ii}|^2=O(n^{-1})\).
In the third class it is imposed separately.
Hence the weak premise for the disk and growth results holds through all sizes, with the fixed-law theorem supplying almost sure convergence in the first class.

The crucial converse is the existence, for each prescribed envelope \(b\), of one sequence for which **every** triple fails.
For the first two classes the [atomic construction](../../claims/Yin_C_F0616_v1.md#atoms) uses exact hits on zero-padded tuples, so continuity at a singular node is unnecessary.
For each fixed sufficiently large \(n\), the probability cost is at most linear in the witness index \(l\) on the negative log scale.
The log moment and the \(b\)-integral are each at least \(e^{l^2}/(mn)\) on that hit.
The symmetric raw laws have the required moments and give an admissible sequence in both classes.
For the third class diagonalizing the commuting part leaves bounded strict upper entries in normalized units and only a fixed number of exceptional diagonal sites, each within bounded distance of \(\mathcal A\).
Both diagonal averages therefore tend to zero.
Here the fixed upper law meets (L-off), and the hit costs at most \(Cn^3\) on the negative log scale against a lower bound \(e^{n^5}/(mn)\) for both integrals.

On any fixed disk the centered kernels are bounded in \(L^q\), and the remaining constant contributes the positive log integral times \(|D_a|^{1/q}>0\), up to a fixed error from the target.
For each fixed \(r>0\), multiplying the \(r\)-th power of the resulting lower bound by the hit probability gives a divergent lower bound on the moment.
These bounds require neither a common disk chosen in advance nor an exchange of the sequence and parameter quantifiers.
For the prescribed \(b\), subtracting a finite target value leaves at least half the empirical integral on sufficiently large hits, while an infinite value already violates the required finiteness.
Nonnegativity identifies the expectation with the integral against the mean probability.
In the forward direction each allowed logarithmic envelope meets the growth condition for every fixed positive moment.

### Growth on each sequence

For \(\gamma>0\) the mean tail estimate at power \(2/\gamma\) handles the endpoint itself.
Jensen's inequality on each empirical probability gives the required tail control for \(r\ge1\) at power \(2/(\gamma r)\).
For \(0<r<1\) absolute mean convergence suffices by concavity.
When \(\gamma=0\) one compact disk contains the target and all finite spectra, giving the stated unrestricted case.

The residual diagonal approximation depends only on each site and preserves independence within each color and from the strict uppers.
The singular-value tail events are obtained before imposing weak convergence and so can be intersected with that event even if it has probability less than one.
For each fixed admissible envelope the same event works for every dominated test by truncation.
Integer log powers suffice for simultaneous coverage of all positive log powers.
The centered kernel and scalar log integral then yield the disk limits, with restriction and Hölder extending integer radii and norm exponents to all finite choices.
Conversely local norm convergence on all disks yields vague convergence by the distributional Laplacian, hence weak convergence since the limit has mass one.
Thus a full-probability conclusion for every coupling also requires full-probability weak convergence for every coupling.
This argument leaves open whether the qualitative array assumptions alone always give that property.
The sharpness examples apply by exponent to the first two classes and to the unrestricted third class with at least two colors.

### Suprema over tests and laws

The common bound in (4) means \(|f(z)|\le C h(z)\) for all tests and all \(z\), with \(h\) as in the uniform proof.
Individual asymptotic bounds with thresholds depending on \(f\) would allow arbitrarily large bumps on successive disjoint annuli escaping to infinity, despite equicontinuity on every compact set.
With \(L\) beyond the target support, the discarded errors are bounded simultaneously by \(C\int(1-\chi_L)h\,d\mu_n\), whose \(r\)-th moment tends to zero by the single-test result.
For \(\gamma=0\) one compact disk contains all supports.
On the cutoff disk uniform boundedness and equicontinuity give finite nets, with at most twice the net error in the signed integral.
The sum of the \(r\)-th moments controls the \(r\)-th moment of the finite maximum even for \(r<1\).
Keeping the original tests producing the net representatives over integer radii and arbitrarily fine meshes gives a countable dense subfamily for convergence on compact sets.
Each realized empirical support and the target support fit in some such disk, so the supremum equals the countable supremum and is measurable.

A positive lower bound along a subsequence of suprema gives laws with errors above a smaller positive bound, even for unattained or infinite suprema.
The selected sizes inherit the deterministic controls, and monotonicity extends (L-off) from the thresholds \(1/k\) to every positive threshold.
Fair raw signs and zero diagonals fill the other sizes because the contradiction only needs an admissible sequence in the qualitative class.
This proves uniformity over the specified sets of laws for fixed parameters and a fixed test family.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0805_v1.md#statement) | All three input classes, finite test, all four assertions and the prescribed-envelope variants. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_F0805_v1.md#growth) | Endpoint powers, all positive error moments, pathwise event and scope of sharpness. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0805_v1.md#uniform) | Fixed deterministic bounds, suprema over laws and equicontinuous families. |
| [Finding](#finding) | [Weak premise](../../claims/Yin_C_F0805_v1.md#argument) | Whole argument for sufficiency, simultaneous failure, test errors and pathwise implications. |
| [Finding](#finding) | [Uniform errors](../../claims/Yin_C_F0805_v1.md#uniform-proof) | Whole cutoff, net, measurability and subsequence argument. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk moments and unbounded planar tests only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, off-diagonal Lindeberg condition and diagonal truncation. |
| [Finding](#finding) | [Input classes and disk theorem](../../claims/Yin_C_F0620_v1.md#statement) | Match of hypotheses and weak premise in each class. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0619_v1.md#statement) | Nested evaluation, free logarithmic integrability and almost sure weak limit. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_F0615_v1.md#statement) | Both size bounds and least nonnegative exponent. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0615_v1.md#argument) | Preservation of individual eigenvalues including singular strata. |
| [Finding](#finding) | [Array limit](../../claims/Yin_C_F0799_v1.md#statement) | All-size weak convergence in probability at actual singular evaluations. |
| [Finding](#finding) | [Failure constructions](../../claims/Yin_C_F0620_v1.md#necessity) | Fixed atoms and deterministic diagonal witnesses for simultaneous failure. |
| [Finding](#finding) | [Atomic witnesses](../../claims/Yin_C_F0616_v1.md#atoms) | Exact hit probabilities and simultaneous moment divergence. |
| [Finding](#finding) | [Continuous tests](../../claims/Yin_C_F0620_v1.md#tests) | Compact support and sufficient growth exponents. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0620_v1.md#transfer) | Tail events, centered kernel and distributional converse. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0620_v1.md#sharpness) | Applicability and class restrictions of the exponent comparisons. |
