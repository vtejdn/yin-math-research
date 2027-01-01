---
author: Yin
---

# Primitive Laurent denominators and reduction at every prime

For A0006 v2 on S49, the two-label argument in the strategy search D365 can be applied to multirow residuals when one must eliminate a cycle of arbitrary integer weights.
The new denominator is \(a-bh\) with arbitrary coefficients.
C2333 deals with the special factors \(1-h\).
In fact the integral assertion for the finite part should hold for any primitive integral Laurent denominators on finitely generated free abelian subgroups of any ambient group.

Use C2062 (3) and its mixed difference (1) to isolate one abelian coset in an additive relation and see that its formal series in any total lattice order is supported on the actual intersections, as in C2041.
Retract the pieces to rational functions over the rationals using C1419.
The sum to be decomposed has integral numerator and primitive denominator.
After obtaining any rational decomposition on the smaller cosets, multiply by a common integer \(m\) making all numerators integral and denominators primitive.
For a prime \(p\mid m\), reduction gives a zero sum of fractions over the field of \(p\) elements in the original lattice.
The compatible series retractions of C1419 work unchanged in characteristic \(p\) inside this single lattice.
Decompose the zero sum into transfers on pairwise intersections.
Lift each transfer on the intersection with primitive integer denominator.
A nonzero modular denominator has such a lift by adding a coefficient \(p\) at an unused monomial when the rank is positive.
Subtract the lifted transfers.
Every numerator is now divisible by \(p\), making all the pieces integral after division.
Repeat to remove \(m\).
Apply componentwise to a basis of the finitely generated additive group of numerator coefficients.
This proves transfer generation with primitive denominators and subgroup descent of all integral sums of fractions, including to a nonabelian subgroup.
It also gives in every characteristic an embedding of the group algebra in the vector space of formal fractions modulo additive transfers, by reduction of the integral presentation.
Check that passage to each subgroup commutes with reduction and distinguish the additive assertion from a universal localization of rings.
