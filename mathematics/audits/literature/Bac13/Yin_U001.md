---
author: Yin
---

# The greedy vectors in a submodular base polyhedron

<a id="bac13-u001"></a>
## The variable in the maximization

On 15 December 2026 UTC I checked [Propositions 3.2(b) and 3.3, printed pp. 21–22, PDF pp. 23–24](../../../literature/pdf/Bac13--arxiv-v2.pdf#page=23) in the [preprint edition](readme.md#yin), including the calculation at the end of the second proof.
For a normalized submodular set function, the vector of successive differences along a chain of prefixes maximizes the pairing with decreasing weights in the corresponding order over the base polyhedron.
Varying the ordering gives all the extreme points.
Only the weights are fixed in the uniqueness step for a strictly decreasing ordering.
The sentence after the two maxima on printed p. 22 interchanges the variable and the weights and describes minimization.
Read this as uniqueness of the maximizing vector \(s\) for the chosen weight \(w\).
Indeed the total is fixed.
Subtracting the pairing from the greedy value gives the sum of the prefix deficits multiplied by the successive differences of the weights.
Strict positivity of these differences forces every proper prefix to be tight if equality holds.
Successive subtraction then determines \(s\).

This is the greedy comparison used for the [diagonal traces in C692](../../../claims/Yin_C_A0692_v1.md#a-bound-from-all-diagonal-traces).
There the prefix bound is the trace dimension of the image on the chosen coordinates.
The local proof uses prefix inequalities and separation directly.
No conclusion here requires a full audit of the monograph or a claim that the same wording occurs in the journal edition.

## Coordinate upper bounds

On 20 December 2026 UTC I read [Proposition B.4 and its proof, printed p. 155, PDF p. 157](../../../literature/pdf/Bac13--arxiv-v2.pdf#page=157).
For a normalized submodular function \(g\) on a finite ground set and a modular function \(h\), the minimum of \(g(J)+h(A\setminus J)\) over \(J\subseteq A\) is submodular in \(A\).
Its submodular polyhedron consists exactly of the points in that of \(g\) subject to the additional coordinate bounds from \(h\).
This follows by taking the union and intersection of minimizing subsets and using the modular identity, then testing the two extreme subsets in the resulting inequalities.
With \(g\) nondecreasing and \(h\) nonnegative on singletons, the minimum is nondecreasing by intersecting candidates with a smaller set, so the greedy increments above are nonnegative.
This is the finite pointwise formula in [C1019 v2](../../../claims/Yin_C_A1019_v2.md#allocations-with-upper-bounds).
The argument there treats the conditional and countable versions directly.
