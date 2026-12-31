---
author: Yin
---

# Replacing signs in relations on a free subgroup

On 30 December 2026 UTC I continued [A0006](../tasks/Yin_T_A0006_v2.md) at the obstruction for positive means in [C2594](../claims/Yin_C_A2594_v1.md#statement).
This tests powers and other finite products for which the single rotation test on the square in [D210](Yin_D_A0210.md) does not isolate a modulus.
If a rational relation on the coefficients survives separately setting each sign of a free generator to one, then the projection on the original inputs controls the same polynomial after that substitution.
For the powers the substitution sets the interval marker to one, leaving only the propagation equations with finite logarithm.
This would rule out all these routes to the positive integral counterexample at once.

## Test

For a bounded element of the division closure of a free group, the coefficients on \(a u_i^n b\) with reduced concatenation for \(n>0\) satisfy a common linear recurrence by the finite Hankel bound of [C406 v2](../claims/Yin_C_A0406_v2.md#the-group-and-the-uniform-length-bound).
The same holds for \(n<0\).
If \(Y\) has support on words starting with a generator other than \(u_i^{\pm1}\), this implies rationality of the Fourier projection of \(Yx\) onto every right coset of the \(i\)-th cyclic subgroup, for bounded rational \(x\).
Indeed the coefficient is an absolutely convergent sum of terms with this same recurrence.

Write a finite linear combination of products of Laurent polynomials and the signs of individual generators in reduced products of centered cyclic functions.
Expand each centered cyclic function in ordinary powers and centered powers times the sign.
Collect terms at the first centered sign after a shortest ordinary group prefix \(g\), for its axis \(i\).
On multiplying by \(g^{-1}\), projection on every right coset of this axis gives a rational Laurent function plus the sign times another rational Laurent function.
A leading ordinary power on the axis merely translates the coefficients.
Other ordinary prefixes cannot vanish or end on their own first sign after cancelling \(g\), since they are at least as long.
The relation thus forces the whole coefficient after this sign to vanish as an operator, by the two arcs.
Substitute the desired constant in these first sign positions.
The relation of their coefficients contains fewer signs, and the changed terms also contain fewer signs.
Induct in descending lexicographic counts at each depth, allowing full re-expansion into centered products at lower depth.
This proves preservation of the relation after the substitution everywhere.
The same reasoning could handle finite measurable partitions of each circle, choosing any one cell of positive measure for each axis.
One must check the common recurrence including arbitrary prefixes, the end powers when the remaining word is empty and the relation between the conjugates and the free basis.

## Desired application

Combine this with the rational kernel projection of the fixed mean.
If an interleaved positive mean of bounded formula approaches a power \(T^{2d}\) in measure for the construction of C2594 at radius \(h\ge2d\), the negative logarithmic integral of the mean must stay bounded in view of the all-positive sign test.
But the target is injective with infinite negative logarithmic integral.
The number of letters is fixed before the spelling is chosen.
This does not treat arbitrary interleaved lengths on one fixed group presentation or inverses across the ordinary letters.
