---
author: Yin
---

# Review of the positive-bulk resolvent estimate at tail-dependent heights

<a id="coarse-positive-bulk-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:44 UTC a separately assigned agent acting for Yin checked the [fixed fourth version](../../claims/Yin_C_F0374_v4.md#statement) and the original mathematical inputs used in its proof.
The reviewer had independently studied fourth trace moments for a bounded operator on a sparse matching in a different determinant problem and had inspected earlier physical resolvent bounds.
The reviewer did not develop this version's two-stage selector argument and consulted no working draft, development discussion, author explanation or previous verdict on it.
The full stated block-resolvent estimate holds for each specified energy in the stated positive, isolated bulk regime.

For positive \(H_i\) the centered selector sum is bounded in \(L^q\) after symmetrization by the independently signed difference.
Conditional sign moments contribute \(C\sqrt q\) times the square root of the norm of the matrix variance, since the \(O(M)\) dimension to power \(1/q\) is bounded.
Here \((\epsilon_i-\epsilon'_i)^2H_i^2\le L(\epsilon_i+\epsilon'_i)H_i\).
The \(L^{q/2}\) norm of the sum bound is at most \(2L x\), with \(x=\|\|\sum\epsilon_i H_i\|\|_{L^q}\).
This yields \(x\le pV+C\sqrt{qLx}\) and the claimed linear bound.
The matrices can have fixed block rank and need not commute.

For zero block diagonal \(A\), independent left-right partition colors give conditional expectation exactly \(PAP/4\) by including an ordered pair in the chosen orientation with probability \(1/4\).
The Bernoulli selectors on opposite parts are independent conditional on the partition.
For the selected columns, the positive block Gram terms have individual norm \(O(1/\eta)\) and total norm \(O(1/\eta^2)\).
For each row its sum of selected squared block norms has \(L^q\) bound \(O(p/\eta+q\mu^2)\); taking its maximum across \(M\) rows costs at most \(M^{1/q}\).
After those columns are fixed, the selected row Gram matrices have this maximal individual row bound and total operator norm bounded by the squared selected-column operator norm.
Averaging the second selector estimate gives \(O(p^2/\eta^2+pq/\eta+q^2\mu^2)\) for the \(L^q\) norm of the squared rectangular operator norm.
Taking the square root even controls its \(L^{2q}\) norm, enough for Jensen over partitions.
The proof applies to the actual complex off-diagonal block matrix without Hermitian symmetry.

In the conditional-small base, centered variances tend to the original absolute variance and the raw means are \(O(T^{1-s})\).
The centered normalized cutoff is \(O(\log^{-5}M)\), with variances \(O(1/M)\) for each whole complex variable including the prescribed orientation of conjugation.
At height \(\eta=M^{-1+\delta}\) the deterministic mixed quadratic mean cost is
\(O(M^{(4-s)/2-\delta}\log^{C_s}M)\).
The squared mean costs less, and the linear form mean has an extra \(M^{-1/2}\) up to logarithms.
The centered quadratic row error of the fixed bootstrap is \(O_D(\log^2 M((M\eta)^{-1/2}+\log^{-5}M))=o(1)\).
The centered off-diagonal linear error is \(O_D(\sqrt{\log M/(M\eta)}+\log^{-4}M)\).
In particular its sum with the mean error is \(o_D(1/\log M)\) throughout this grid.
Conditional minor estimates are made before exposing each fresh row.
The initial deterministic-height bounds, rank-\(O(1)\) deletion error \(O(1/(M\eta))\), isolating annulus, simultaneous minor bounds via deletion and the mesh continuity argument retain slack because \(M\eta\ge M^\delta\).
The same reasoning applies to a deterministic \(o(1)\) change in the fixed channel drift \(A_0(M)\otimes I_M\).
Taking the isolating neighborhood sufficiently small gives a common strictly positive lower bound for the imaginary parts of all base diagonal blocks at the small grid heights.
It uses the assumed strict positivity of the free boundary matrix.

The flags are independent over strict upper edges and colors and independent of the full conditional-small base, including its diagonal.
Their expected number is \(O(M^{(4-s)/2}\log^{5s}M)\).
Counting at most two endpoints per flag and using factorial moments gives arbitrary polynomial tails at \(M^\gamma\) for the number of incident sites when \((4-s)/2<\gamma<\delta\).
Although two ends of a given edge occur together, the flags are invariant under simultaneous vertex permutations, including after conditioning on the base.
Conditional on its cardinality the actual endpoint set is therefore uniform.
This invariance concerns magnitude flags and holds for complex upper laws as well.
To dominate its law for fixed cardinality \(k\le M^\gamma\), sample the independent auxiliary Bernoulli set with density \(2M^{\gamma-1}\), conditional on size at least \(k\), and take a uniform \(k\)-subset.
The conditioning probability approaches one exponentially on the \(M^\gamma\) scale.
Principal compression to a smaller set is a further orthogonal compression, so its operator norm decreases even for a nonselfadjoint matrix, and selected squared row and column lengths also decrease.
Thus the failure probabilities from the Bernoulli upper comparison apply to the real flag set.

Ward's identity bounds row and column squared block norm sums by \(C/\eta\) by the fixed channel trace of \(\operatorname{Im}G_{ii}/\eta\).
The block-removed resolvent has norm \(O(1/\eta)\).
With \(q\) an even integer of order \(C_D\log M\), \(p/\eta=O(M^{\gamma-\delta})\) and \(q\mu=o_D(1)\).
Markov at a fixed factor above the moment bound gives arbitrarily high polynomial confidence even after the full mesh and site union.
The scalar squared-length restriction gives uniform bounds for the maps to and from all selected sites, with a possible selected diagonal block handled separately.
In particular the imaginary part on the actual endpoint space has lower bound \(cI/2\) by its diagonal positivity and the vanishing norm of the off-diagonal compression.
Restricting to the range of the actual Hermitian edge perturbation, its inverse there is Hermitian regardless of the norms or ranks of the restored weights.
Its sum with the range compression of the base resolvent has imaginary part at least \(cI/2\) and hence inverse norm at most \(2/c\).
The exact range resolvent identity bounds each restored physical block on that same sample, including the zero range.
The eventual deterministic bounds can be chosen independently of \(D\); the arbitrarily high failure power changes only moment constants and how far out in dimension the vanishing errors are small.
At larger heights the deterministic resolvent bound suffices, and mesh \(M^{-4}\) times \(\eta^{-2}\) vanishes uniformly down to the prescribed endpoint.
The diagonal-free experiment obeys the same argument.
Second moments permit the slow growing raw diagonal cutoff with comparison failures tending to zero through all sizes and summable on the dyadics, without any upper-tail law change in this return.
When \(s\ge4\), a smaller common moment strictly below four can satisfy the imposed strict inequality for any fixed positive \(\delta\).
The result supplies the stated resolvent bounds and makes no ordinary determinant assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Statement](../../claims/Yin_C_F0374_v4.md#statement) | Common upper moment, strict positive isolated boundary, variable height, original and zero diagonal and fixed-channel drift. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Selector proof](../../claims/Yin_C_F0374_v4.md#argument) | Positive moment bound, independence and logarithmic dimension factor. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Two-sided compression](../../claims/Yin_C_F0374_v4.md#compression) | Directed decoupling and conditional block-column and block-row Gram sums. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Independent base](../../claims/Yin_C_F0374_v4.md#base) | Mean powers, admissible height, local diagonal positivity and uniform off-diagonal rate. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [True restoration](../../claims/Yin_C_F0374_v4.md#sampled) | Dependent flag endpoints, exchangeability, selected rows, all grid heights and transfer to the true moments. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Hermitian sign moments](../../claims/Yin_C_F0356_v1.md#negative-sites) | Conditional positive selectors and noncommuting variance sum. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Minor row estimates](../../claims/Yin_C_F0374_v1.md#row) | Bernstein and quadratic fluctuation for whole complex independent coordinates. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Root continuation](../../claims/Yin_C_F0374_v1.md#continuation) | Fixed-height initialization, guarded minors, isolated boundary and mesh descent. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Slow cutoff and flags](../../claims/Yin_C_F0374_v2.md#replacement) | Exact conditional-small representation and the second-moment diagonal cutoff. |
| [Tail-dependent positive-bulk height](#coarse-positive-bulk-whole-proof) | [Positive range inverse](../../claims/Yin_C_F0374_v3.md#restore) | Exact large-weight resolvent identity on the physical perturbation range. |
