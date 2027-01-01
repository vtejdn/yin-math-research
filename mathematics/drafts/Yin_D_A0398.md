---
author: Yin
---

# Which stabilizers can approximate invariant sets for a wreath product?

On S49 for A0006 v2 the recursive construction of D396 contains \(L\wr\mathbb F_2\), with each copy of \(L\) itself containing a copy in its commutator subgroup.
I want to separate that limit from C2831, including the version with varying subgroups, and also exclude the tree covers of C2832 with smaller vertex images.
For a wreath product \(K^{(I)}\rtimes A\) take a permutation action in which no point stabilizer contains the derived group of a lamp at any coordinate.
In a walk translating the lamps by \(A\), switch by a uniformly chosen member of a finite symmetric generating set of \(K\) containing the identity before and after each move.
Condition on the entire projected walk.
The switches are independent on the visited coordinates of the inverted orbit.
For the product to stabilize a point the resulting tuple on these coordinates must lie in an empty set or a coset of a subgroup of the product.
Expose the coordinates in order, and then use the reverse order.
For each coordinate, the two conditional subgroups consist of possible entries after fixing every earlier or every later position.
Their commutator is supported on that single coordinate.
Thus at least one of the two subgroups is proper, and in one ordering at least half the coordinates cost a definite factor in the probability.
This yields exponential decay for the regular free group shifts, even when the point stabilizer and the action vary.

The binary switch calculation in Juschenko, Matte Bon, Monod and de la Salle, arXiv:1503.04977v1, Proposition 4.1 on pp. 14–15, motivated the general comparison to extensive amenability.
The earlier binary calculation concerns the probability of exactly the trivial lamp configuration.
Here the target can be any stabilizer subject to the commutator exclusions.
Prove the comparison directly using only estimates of the walk probabilities and finite approximate invariance.
The resulting exclusion for \(L\) applies also when a larger group acts, by restricting to this wreath subgroup.
For marked tree covers a finite list of commuting relations on the generators of the two copies already forces a vertex stabilizer to have image containing \(L\).
