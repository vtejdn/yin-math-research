---
author: Yin
---

# Finite moment comparison and exact-variance realizations

## Finding

On 2026-12-27T21:09 UTC an isolated agent acting for Yin independently reviewed the full [candidate](../../claims/Yin_C_F0824_v1.md#decision-profile-order-candidate) dated 2026-12-27T21:06.
The reviewer had no part in developing the proof and received the fixed claim, its specified inputs and the review instructions, without development discussions or earlier verdicts.

**Verdict.** The argument proves all assertions at the stated finite-profile scope.
I found no mathematical gap or unresolved source requirement for this use.
A match with the free law refutes necessity on an active letter with positive deficit for that polynomial.
The test neither classifies all possible witnesses nor completes the Task.

### Bounded model

A walk of \(b\) steps with nonzero expectation has at most \(b/2\) distinct colored edges by independence and centering.
Equality in the leading vertex count forces the underlying simple graph to be a tree, with no second color on an edge.
Each bridge must be crossed both ways.
Successive first visits and returns thus give exactly the color-respecting noncrossing pairings.
A class used at \(h\) vertices contributes the falling factorial of its size divided by \(n^h\), tending to \(\alpha_a^h\).
Different vertices can have the same class.
Each edge then contributes its variance parameter, including zero.
The one-class unit choice gives the free semicircular rule, and expansion with normalized channel traces gives the asserted polynomial dependence.

Disjoint sets of colored edges give zero covariance even when the walks share vertices.
A shared edge would require at least four crossings in a leading tree for two walks of length \(b\).
The remaining connected contributions have at most \(b\) vertices, hence size \(O(n^b n^{-b-2})\) for the normalized covariance, including the product of means.
This suffices for summability over sizes for each word.
For a real unit vector the squared coefficients of the independent signs sum to at most \(4\sum_{i<l}u_i^2u_l^2/n\le 2/n\).
The net error is at most half the norm, and \(R^2/4>\log 9\) makes the union bound summable.
These arguments require only the prescribed laws within each size.
On the common event for all words and letters, eventual compact support and polynomial approximation give a unique weak limit.

### Order of contact

Every return to the base completes a word, including the empty word via its loop.
Between edges carrying \(t\), a path follows only a bounded chain of internal edges.
Pairing the first colored step when it starts the path leaves an interior at the new class and a suffix at the original class.
This gives (3) in the displayed order of matrix multiplication, including pairs spanning word boundaries.
The base block trace is divided by \(m\), with the initial class averaged once.
At zero each differentiated term on the right uses entries of the increment with strictly larger row index than the output, across all classes in the same state ordering.
The two systems together therefore have invertible Jacobian for the residual equations, also for constant polynomials.

The variables of the two systems are separate even when some data agree.
Over \(\mathbb C((t))\) the \(d\) first differentials in the translated variables are a basis.
At the least total exponent in the equations, their monomials separate the multi-indices in any finite relation.
For each such index the orders \(a+kb\) are distinct because \(0\le a<k\).
This gives independence over \(\mathbb C\), which is precisely what the dimension comparison needs.
There are at most two edge weights linear in \(t\) and two unknown factors in a term of (3).
Consequently the weighted count has leading coefficient \(k/(4^d(d+1)!)\) against \(1/(d+1)!\) for the ambient polynomial space with fixed \(k\).
The first discrepancy, if present, must occur at or before \(4^d\).
The cutoff includes this endpoint and increases weakly on enlarging either word set.
The resulting equalities with the profile constraints give a finite feasibility problem for exact data.

### Realization and potentials

Writing \(p=n^{-5}\), the two contributions to the second moment are \((1-p)v/n\) and \((1-v+pv)/n\).
For \(v<1\) only the latter contributes to a fixed positive tail eventually, also when \(v=0\).
For \(v=1\) both magnitudes are \(n^{-1/2}\).
Counting ordered distinct pairs gives (2), whose left side is \((n-1)/n\) times the Task's off-diagonal average for \(n>1\).
The diagonal and within-size independence conditions hold.

The conditional construction is available on finite spaces even when the two magnitudes coincide.
Sampling given the arrays at each size restores the required joint law at that size.
The total replacement probabilities are summable, so the weak limit and eventual bound transfer for every cross-size coupling.
Bounded tests also give convergence of mean measures.
On the same event, eventual compact support controls the scalar \(\int\log^+|y|\,d\mu_n(y)\), while the centered kernel gives convergence in every finite disk norm.
Indeed local translation continuity and uniform decay at infinity give the bounded continuous kernel in [the underlying argument](../../claims/Yin_C_F0393_v1.md#kernel).
Off the fixed spectral bound the scalar is still \(O(1+\log n)\) since each input entry has magnitude at most \(n^2\) and the polynomial has fixed degree.
The exceptional probability is \(O(n^{-3})+O(e^{-cn})\) for some \(c>0\).
This bounds arbitrarily high moments and gives uniform integrability of every required positive power of the norm error.

### Source scope

The recorded SS15 source check covers the stated comparison for a selfadjoint matrix polynomial with normalized trace at free semicirculars.
I used that inspection for attribution only and did not re-audit the external proof.
The two methodological comparisons concern the use of powers of equations and the passage to moments of disk norms.
Both arguments are supplied locally here.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0824_v1.md#statement) | Both finite profiles, inclusive cutoff, exact realizations, tails and convergence modes. |
| [Finding](#finding) | [Bounded inputs](../../claims/Yin_C_F0824_v1.md#argument) | Tree weights, covariance, norm estimate and deterministic compact law. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_F0824_v1.md#paths) | Formal coefficients, base trace and Jacobian. |
| [Finding](#finding) | [Order](../../claims/Yin_C_F0824_v1.md#order) | Independence, total degree and two-system count. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0824_v1.md#realization) | Second moments, tails, all couplings, weak means and ordinary potentials. |
| [Finding](#finding) | [Converse](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Active-letter necessity and cross-size scope only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, diagonals and normalization of the tail. |
| [Finding](#finding) | [Tree comparison](../../claims/Yin_C_F0397_v1.md#weak) | Unit variances and free semicircular moments. |
| [Finding](#finding) | [SS15](../literature/SS15/Yin_U001.md#matrix-algebraicity-and-puiseux) | Theorem 1.1(5) on the free transform, for comparison. |
| [Finding](#finding) | [Powers of equations](../../claims/Yin_C_F0715_v1.md#rank) | Lowest homogeneous part method only. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Bounded continuity and scalar correction only. |
| [Finding](#finding) | [Kernel proof](../../claims/Yin_C_F0393_v1.md#kernel) | Translation continuity, decay and weak-to-norm passage. |
| [Finding](#finding) | [Rare entries](../../claims/Yin_C_F0535_v1.md#modes) | Comparison for coupling and uniform integrability only. |
