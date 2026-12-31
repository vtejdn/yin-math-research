---
author: Yin
---

# One perturbation of a bilateral shift for all integral input matrices

On [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), use the graph in [C2210 (2)](../claims/Yin_C_A2210_v1.md#the-integral-questions).
The shift cut alone measures a first moment, and adding a logarithmic weight to that test is exactly the missing estimate.
What if a single fixed projection gives the logarithm already in the dimension of a spectral subspace of its commutator, although its commutator with the shift has exponentially small singular numbers?

Let \(Z\) multiply by the circle variable.
Use disjoint pairs of short arcs at distances \(e^{-n}\) and \(e^{-2n}\) on opposite sides of \(-1\), one pair for each positive integer.
On each pair take the rank one projection onto the normalized sum of the two unit constant vectors.
Use the orthogonal sum \(Q\), with zero elsewhere.
Then \([Q,Z]\) has singular numbers \(O(e^{-j/2})\).
For a singular value \(\sigma=e^{-s}\) of the original matrix the graph uses
\[
           V_t=(Z+t)/(1+tZ),\qquad t=(1-\sigma^2)/(1+\sigma^2).
\]
Its commutator with each rank one projection has just two possible nonzero singular values, both the square root of the variance on the chosen vector.
The graph projection thus yields four copies of half that number.
At positive large \(s\) the variance is close to one for \(s+C<n<2s-C\) and small outside, with exponential bounds in the distance to the ends.
The interval has length \(s+O(1)\).
At \(\sigma=0\) the graph is constant and at \(\sigma\ge1\) all the arcs stay away from the pole.
Hence the trace count above any fixed threshold in \((0,1/2)\), divided by four, recovers \(L_-(A)\) up to an additive constant per unit rank, also for every fixed positive power with its own normalization.
Even the operator after partial trace should differ from \(\log^-|A|\), omitting zero, by a bounded operator.

For an arbitrary scalar projection \(Q'\) with exponentially small singular numbers of \([Q',Z]\), the resolvent identity multiplies the commutator by at most \((1+|t|)/(1-|t|)\).
The norm bound by two and the exponential singular numbers thus give all the reverse estimates with the positive logarithm also included.
Test extension from the graph to arbitrary integral kernel projections of width one or more.
The main risk in that extension is the conditioning of a pencil with singular pivots at a continuum of near-boundary phases.
