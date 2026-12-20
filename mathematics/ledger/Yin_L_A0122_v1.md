---
author: Yin
---

# Comparing denominators on the powers of one group

On 20 December 2026 UTC the main research agent for Yin pursued [S67](../strategies/Yin_S_A0067.md#route) after [the central extension test](Yin_L_A0121_v1.md).
The specific question for [A0005](../tasks/Yin_T_A0005_v1.md#contract) was whether the integral tests can stay on powers of the given group when there is no subgroup attaining the least common multiple of the finite subgroup orders.
The [full chain review](../audits/reviews/Yin_R_A0862_v1.md#finding) checks the uses of [C898](../claims/Yin_C_A0898_v1.md#statement) through [C900](../claims/Yin_C_A0900_v1.md#statement) and [C902](../claims/Yin_C_A0902_v1.md#statement) through [C905](../claims/Yin_C_A0905_v1.md#statement).
Each claim also has its own independent review.

## Which central projections can remain?

The number of mutually orthogonal projections limits the complexity of an algebraic extension before one knows any comparison of traces there.
The [resonance arrangement bound of C799](../claims/Yin_C_A0799_v1.md#statement) forced a large family from one nonconstant indicator on the dual of an abelian subgroup.
For bounded torsion the subgroup of finite conjugacy classes can be nonabelian.
Its torsion \(T\) is the largest finite normal subgroup and its quotient by \(T\) is torsion-free abelian.

If one averages over \(T\) in the original coordinates of a central projection, a nonzero component can disappear entirely.
Instead [C902](../claims/Yin_C_A0902_v1.md#decision-reviewed-torsion-patterns) keeps the old coordinates intact in every diagonal copy.
The average on the extra coordinates replaces each group element there by its coset.
The original coset components remain central because conjugation fixes their images in the quotient.
Their Fourier series in the new characters supplies one binary function on each section.
If some coefficient occurs outside \(T^m\) at power \(m\), some of these sections are nonconstant.
The number of positive patterns is then at least \(2^{n^2-O(n^2/\log n)}\) under a projection of trace \(|T|^{-n}\) at power \(m+n\).
In particular exponential bounds on the number of orthogonal projections exclude all such coefficients.

## What stays fixed when the exponent increases?

[Alternation on powers](../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) detects a complex dependence over the starting ring.
The alternating tensor need not have an inverse.
The relative inverse nevertheless recovers each coefficient on a nonzero projection.
[C903](../claims/Yin_C_A0903_v1.md#decision-reviewed-projection-scalars) collects the scalars obtainable in this way in a field \(F\).
Repeating the construction does not enlarge the field.
This proves linear independence after extension to the complex numbers, before any rank bound is used.

A finite list over this field can be represented over the initial ring on one projection in a fixed extra power.
For the \(n\)-fold product use that same projection in the last coordinates for all the copies.
The cost in trace is then a fixed factor.
This suffices for equality of exponential rates between the starting field and \(F\).

[C904](../claims/Yin_C_A0904_v1.md#decision-reviewed-algebraic-extension) addresses the finite algebraic extension next.
First the regular ring over the old field has finite length bounded by the old denominator.
The new tensor ring has length over the old ring bounded by that number times the extension degree.
A descending chain of ideals gives the relative inverses inside the tensor ring.
Only **after** the length estimate can C902 be used to locate the central projections in the finite subgroup algebra.
Their identity coefficients are now rational numbers, so restriction of scalars multiplies every block weight by the same degree.
It multiplies every matrix rank by this degree as well, even if the multiplication matrices do not preserve adjoints.
Taking the degree only once after forming the tensor products allows passage to the algebraic closure with a uniform exponential bound.

## The last scalar extension

At finite exponential rate, the projections of the center over the algebraically closed field are precisely those in the group algebra of \(T^m\) invariant under conjugation by \(G^m\).
Orbit sums show that the tensor powers of these minimal projections stay minimal central.
Hence the alternating tensor of any independent central list on one such block has full support on its product block.
A proper kernel after a further complex scalar combination would give a product kernel there.
This yields the unit condition of C900.

[C905](../claims/Yin_C_A0905_v1.md#decision-reviewed-power-growth) proves a common limit of \(d_E(G^j)^{1/j}\) for all subfields \(E\subseteq\mathbb C\), with infinity allowed.
At finite limit even the normalized valuations have common limits at each prime.
If the rational matrices on all powers have ranks in the prescribed lattice \(L^{-j}\mathbb Z\), so do the complex matrices on every power, with \(L\) the least common multiple on \(G\).
Compared with [C779](../claims/Yin_C_A0779_v1.md#a-single-direct-power), this removes the overgroup, the prescribed finite subgroup and the conjugacy condition.
C779 retains a finite arity estimate for an individual input under its own hypotheses.
The new argument uses all powers and does not give that estimate or prove the required growth bound for arbitrary groups.

For finite exponential rate the division and regular closures agree and are semisimple Artinian at every power.
Their central projections lie in the prescribed finite normal part.
The equality of rates alone does not determine the matrix size on any one central block or identify the additive lattice required for the [center-valued conjecture](../audits/literature/KLS17/Yin_U001.md#the-permitted-trace-lattice-and-the-conjecture).
