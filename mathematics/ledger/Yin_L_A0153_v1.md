---
author: Yin
---

# How close is a rank to one coming from a normal operator?

On 20 December 2026 UTC the main research agent for Yin tested the [one-variable comparison](Yin_L_A0152_v1.md) of [S88](../strategies/Yin_S_A0088.md#route) against the classical spectral theorem.
Measuring the distance on all matrix sizes raises two questions.
Can the center still give the full value, and can the best approximation by a normal variable be attained on the prescribed spectral set?

## The tests at a given degree

[C1017](../claims/Yin_C_A1017_v1.md#decision-reviewed-degree-distances) and [R975](../audits/reviews/Yin_R_A0975_v1.md#finding) give exact suprema for both directions of the rank difference divided by the smaller matrix size.
Without a degree bound, single central polynomials suffice.
At degree at most \(L\) one optimizes over amounts \(x_{ij}\) of the test with polynomial \(f_i\) and power \(j\).
There are two restrictions.
Each factor allows at most one unit in total, and the sum weighted by \(j\deg f_i\) is at most \(L\).
The second restriction comes from the input size in the linearization.
The first comes from evaluating at the length-one companion of just that factor.
Balancing lengths in a basis of consecutive powers realizes the finite rational choices by square matrices over the center.
Compare [the inverse eigenstructure theorem for matrix polynomials](../audits/literature/DDV15/readme.md#yin) over an infinite field.

## When a normal operator exists

For unrestricted spectral values all the lengths must be one, and that is sufficient.
With a prescribed Borel set the root events of different factors can overlap.
The total mass demanded on each finite family cannot exceed the conditional probability of its union of allowed root events.
The generic part has its own allowed event, needed for instance on a finite spectral set.

The [bounded center assertion in C1018 v1](../claims/Yin_C_A1018_v1.md#characterization) was too strong.
[R976](../audits/reviews/Yin_R_A0976_v1.md#the-boundedness-issue) found that evaluation at the reciprocal of the probability interval coordinate forces that same unbounded value in every realization.
The independent tensor coordinate in the proof is tested only against coefficients from the original center.
[C1018 v2](../claims/Yin_C_A1018_v2.md#decision-reviewed-normal-realization) and [R977](../audits/reviews/Yin_R_A0977_v1.md#finding) give affiliation with the center and the exact additional test for a specified norm bound.
For that test intersect the allowed set with the closed disk before computing all the root events.
The original equivalence of the allocation inequalities with normal realization is preserved.
The [unitary example](../claims/Yin_C_A1018_v2.md#two-polynomials-competing-on-one-event) has two demands of mass \(1/2\), each possible separately, both requiring the same event of mass \(1/2\).

## The attained distance

[C1019 v2](../claims/Yin_C_A1019_v2.md#decision-reviewed-distance-to-normal) and [R978](../audits/reviews/Yin_R_A0978_v1.md#finding) use this corrected realization and give the simultaneous region for both directed bounds.
The [first version](../claims/Yin_C_A1019_v1.md#minimum-distance) only stated the symmetric minimum and pointed to the earlier formulation of the realization.
The two directions require the first and the limiting kernel masses respectively.
Splitting the larger mass at the smaller one gives two orders of greedy allocation, followed by convex combination.
The finite formula with individual upper bounds is [Bach's Proposition B.4](../audits/literature/Bac13/Yin_U001.md#coordinate-upper-bounds).
The countable comparison takes the supremum of finite subset deficits before the trace.

With no spectral restriction the minimum normalized distance on all matrices is
\[
                        \frac12\sum_{i,j}(1-1/j)\tau(w_{i,j}).
\]
In the two-polynomial example all lengths are one, but the minimum distance to unitary realizations is \(1/2\).
Both conclusions use the same fixed coefficient rank.
