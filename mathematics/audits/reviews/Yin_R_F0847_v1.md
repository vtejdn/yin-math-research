---
author: Yin
---

# Independent review of the variance table reduction for selfadjoint matrix quadratics

## Finding

At 2026-12-27T22:59 UTC I independently reviewed the full [candidate of 2026-12-27T22:57](../../claims/Yin_C_F0843_v1.md#decision-compact-profiles-candidate) as an isolated agent outside proof development.
I received the fixed candidate, the designated Task and input scopes and permission to inspect the necessary mathematical dependencies.
I checked the statement and all five argument sections against these inputs without development discussion, prior findings or author defenses.

**Verdict.** The proof establishes the reduction, realization and per-letter equivalence in the stated selfadjoint setting.
I found no mathematical gap requiring repair.
In both directions \(\nu\) is a compactly supported probability on the real line, as befits the spectral law in the statement.
This matters in the realization step since moments of \(x\) alone would not characterize a general planar probability.
The equivalence gives a countable hierarchy of finite tests, with no terminating decision procedure asserted.
This finding covers the quadratic part of the necessity question and makes no completion judgment on the broader Task.

### The two exchanges

For each fixed positive cutoff below one, (D-trunc) bounds the expected fraction of diagonal entries whose modulus exceeds the cutoff by a quantity tending to zero.
The rest have small norm.
In products with off-diagonal inputs one first drops their large singular directions at expected rank cost \(O(n/M^2)\) for norm bound \(M\), then sends the diagonal cutoff to zero and finally increases \(M\).
This gives singular negligibility of the output change without assuming a second moment of the diagonals.
After diagonal erasure the compact mean limit bounds the expected singular count above \(K\) by \(o(n)\).
The count bound for a signed sum at the sum of thresholds follows by intersecting the good subspaces, even for dependent copies.
Fixed channel dimension makes the change from normalization by \(mn\) to \(n\) harmless.

For a lower bound \(c\) on the mean overlap, equal column sites cost at most \(1/n\) since each entry energy is at most \(1/n\).
Three distinct sites receive the prescribed labels with probability \(1/27\).
Thus the cuts can be deterministic, with both restricted energies at least \(c/108\) on a fraction at least \(c/108\) of all sites for large \(n\).
The symmetric exchange preserves each marginal and operates separately on independent unordered pairs.
For increments \(U,V\) on the two cuts, the \(J,L\) block of \(UV\) is \(A^*B\), while that of \(VU\) is zero.
This also checks the square case, where both orders occur with the same coefficient.
Compression to a left and a right singular vector of \(B_{jk}\) recovers \(\|B_{jk}\|A^*B\) even for a nonnormal coefficient.

The row variance sum for \(B\) differs from twice the restricted row energy at cutoff \(M\) by at most \(4/(nM^2)\).
For \(A\), the sum of the large-difference probabilities is at least the restricted band energy times \((1-4/(n\alpha^2))/R^2\).
Each probability is at most \(8/(n\alpha^2)\).
With a fixed positive lower bound \(a_0\) on the sum, the disjoint groups therefore give probability at least \((1-\exp(-a_0/(2H)))^H\) of \(H\) successes for all sufficiently large sizes.
Only independence within a row is needed here.

Each repeated edge in the trace count costs \(O_r(1/n)\) by boundedness and its second moment, irrespective of orientation.
Connectivity gives the uniform bound on the doubled power.
Cauchy–Schwarz against the vanishing expected count controls the discarded tail at each fixed \(r\).
Independence gives \(\mathbb E(BB^*\mid A)=D_b\).
The two diagonal estimates use scalar convexity in an eigenbasis of the conditional mean and then in the site basis after interchanging the rectangular factors.
They need no operator convexity.
One first fixes \(H\) to beat \(K_0^2\), then \(r\) to absorb the fixed positive probability and row fraction, and takes the size limit at those fixed choices.
This proves (3).

### Removing the bands

For squares the overlap dominates the mean squared row energy of the band.
For distinct letters independence factors the normalized squared Hilbert–Schmidt expectation into the average product of the two row variance sums, each bounded by the corresponding uncentered energy.
This works in either order and after further restriction of the second factor.
The deterministic means at fixed cutoffs have normalized squared Hilbert–Schmidt norm \(O(1/n)\).
Multiplication by a factor tight in mean singular law preserves negligibility by the same rank and norm split, without a norm bound on the original letters.

When the square is absent, the restricted exchange for a linear term has entry variance bounded by \(4q+4p/n\), with band energy \(q\) and band probability \(p\le q/\alpha^2\).
Thus (3) discards both orders of every incident mixed term after cutting the other letter, with tail rank cost at most \(n/M^2\) per input.
The linear difference then inherits the count bound with slack \(K\).
The previous row event still forces large diagonal entries of \(Z^2\), contradicting that count by the even trace bound.
For letters appearing only in mixed terms the proof requires only the overlap bound.
Telescoping between two cutoffs uses it with the other letter at either cutoff, so this also handles absent letters and lower degree polynomials.

The common decreasing threshold follows by successive size cutoffs for the expected counts at levels \(1/s\).
In each fixed trace word only doubly traversed trees remain, and opposite traversals use the absolute second moment even for complex entries with arbitrary pseudovariance.
Higher even moments of the truncated output give uniform integrability at each fixed order.
The sum of the ordered off-diagonal tail energies is eventually at most \(n-1-\sum_{i,l}\mathbb E|X_{j,il}|^2=nm_j-1\).
Dividing by \(n-1\) gives (2) in the Task normalization.

### Realization and tests

The proportion error for a tree with a fixed number of vertices is \(O_k(r/n)\) by independent sampling of its vertex classes.
The distinctness error is \(O_k(1/n)\) on actual sites, uniformly even when a class becomes small.
A shared edge in two closed walks rules out a tree with every edge used twice, giving the uniform \(O_k(n^{-2})\) trace variance.
The sign net estimate depends only on the entry bound.
Hence summability and compact polynomial approximation work along the slowly increasing model indices under every coupling.

Writing \(p=n^{-5}\), the two sign magnitudes contribute \((1-p)S/n\) and \((1-(1-p)S)/n\) to the second moment.
The second contribution below threshold is at most \(p\epsilon^2\) per entry, hence at most \(np\epsilon^2\) after normalization even for varying \(S\) approaching one.
A replacement anywhere costs probability \(O(n^{-3})\), and the input norms never exceed \(n^3\).
Together with the exponential sign bound, this gives uniform integrability of every positive power of the positive log moment.
The bounded continuous centered kernel and eventual compact spectral bound give the asserted disk norm limits.
The conditional enlargement preserves the required single-size laws under arbitrary cross-size dependence, and integer disks and exponents suffice for the simultaneous almost sure assertion.

For the sampling test, the degree gives at most \(D_k=k+1\) vertices per tree, a bound that also covers the separate single-edge tree.
Only collisions of sample positions spoil independent uniform original sites.
For one and two copies the collision bounds give the stated mean square error \(4D_k^2/r_{k,e}\), so the probability of any excessive error is less than \(1/2\).
The moment error is then at most \(1/(2k)+C_k\epsilon_k\) and the deficit exceeds \(2e-\epsilon_k\).
Conversely, fixed \(e\) and feasibility at every order give a subsequence with all deficits convergent and the designated one at least \(e\).
The realized sequence violates necessity in every listed mode.
In the other direction the distributional Laplacian removes any centering constant, and bounded smooth tests give mean weak convergence since the limiting law has mass one.
This uses the mode implications of the general criterion without assuming the new equivalence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0843_v1.md#statement) | All hypotheses, both directions, subsequences, tail normalization and potential modes. |
| [Finding](#finding) | [Two changes](../../claims/Yin_C_F0843_v1.md#resampling) | Diagonal removal, cuts, marginal laws, block identity and large row events. |
| [Finding](#finding) | [Power traces](../../claims/Yin_C_F0843_v1.md#powers) | Upper and lower power bounds and the order of choices in (3). |
| [Finding](#finding) | [Removing bands](../../claims/Yin_C_F0843_v1.md#linear) | All coefficient cases, product estimates, truncation, moment transfer and (2). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0843_v1.md#realization) | Uniform profile approximation, exact variances, coupling and all stated modes. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_F0843_v1.md#finite) | Both implications, explicit sizes, error bounds and quantifiers in (5). |
| [Finding](#finding) | [Axis A.1](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity for the specified selfadjoint subclass. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, (L-off), (D-trunc) and arbitrary couplings. |
| [Finding](#finding) | [Tree moments](../../claims/Yin_C_F0840_v1.md#uniform) | Definitions, normalized traces, deficits and full-table moments. |
| [Finding](#finding) | [General criterion](../../claims/Yin_C_F0538_v1.md#statement) | Universal necessity and corresponding modes only. |
| [Finding](#finding) | [Potential implications](../../claims/Yin_C_F0538_v1.md#modes) | Passage from local convergence to weak means. |
| [Finding](#finding) | [Diagonal removal](../../claims/Yin_C_F0825_v1.md#argument) | Rank and norm comparison before coefficient restrictions. |
| [Finding](#finding) | [Moment passage](../../claims/Yin_C_F0840_v1.md#transfer) | Fixed word bounds and uniform integrability after truncation. |
| [Finding](#finding) | [Bounded signs](../../claims/Yin_C_F0824_v1.md#argument) | Tree count, variance and norm estimates uniformly in the tables. |
| [Finding](#finding) | [Variance filling](../../claims/Yin_C_F0824_v1.md#realization) | Replacement law, enlargement and logarithmic bounds. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Disk continuity, uniform boundedness and scalar correction. |
