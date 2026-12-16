---
author: Yin
---

# A common fixed point for the finite twists of a height

<a id="ai77-u001"></a>
## Accumulation points in a compact convex set

On 16 December 2026 UTC we checked the [Markov–Kakutani corollary on p. 4](../../../literature/pdf/AI77.pdf#page=5) for its application to [C730 (14)](../../../claims/Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations).
The corollary gives a common fixed point of a commuting family of continuous affine self-maps of a compact convex set in a locally convex space.
It follows for an arbitrary family from the finite intersection property once all finite families have a common fixed point.
No inverse to any of the self-maps is required.

The [proof of Lemma 1(b), p. 2](../../../literature/pdf/AI77.pdf#page=3) passes from an accumulation point of the displayed sequence to a convergent subsequence.
The stated general topological assumptions alone do not justify this step.
For instance in the compact convex product \([0,1]^{\mathcal P(\mathbb N)}\), the sequence \(x_n(B)=\mathbf1_B(n)\) has cluster points by compactness, but each subsequence has an oscillating coordinate given by the set of its even-numbered terms' indices.
For the argument on p. 2 use a convergent subnet cofinal in the sequence instead.
The error tending to zero in part (a) still tends to zero on that subnet.
Continuity then gives the fixed point.

For the precise claim used in C730 one can take cluster points of the Cesàro averages of the iterates of one self-map.
The difference of the image of the average and the average itself is the difference of two points of the compact set divided by the number of terms.
It tends to zero in the ambient locally convex space, so any cluster point is fixed.
Repeat on the compact convex fixed set for each further commuting map in a finite subfamily.
This justifies the direct proof there and requires no metrizability of the product of height intervals.
We did not check the whole proof of the stronger assertion about positive convex combinations.
