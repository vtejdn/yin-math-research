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
