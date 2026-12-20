---
author: Yin
---

# Free Haar tests, coefficient orbits and the order on tracial lifts

On 20 December 2026 UTC the main research agent for Yin followed [S95](../strategies/Yin_S_A0095.md#route) from [the central measure](Yin_L_A0158_v1.md).
The first question was which scalar relations survive agreement of matrix ranks over a rational algebra.
The second was how to test the whole collection of complex matrices if the same scalar must act in different free copies.

## Moving a comparison to the completed ring

[C1040](../claims/Yin_C_A1040_v1.md#decision-reviewed-base-change) and [R999](../audits/reviews/Yin_R_A0999_v1.md#finding) characterize the image of pullback along a ring epimorphism by finite projected equations.
They extend the comparison to a coproduct with an arbitrary second ring, including after passage to a ring with dense original image for a prescribed rank.
For tensor products the map from the original ring to its tensor product is canonical.
At a fixed base rank, restriction is an affine order isomorphism.
One changes each finite rank test involving the epic coefficients to a test on the original extension, subtracting a fixed matrix rank.
This gives a uniform approximation for coefficients in the completion.

The [injectivity and extended map criterion of Li](../audits/literature/Li21/readme.md#yin-on-ring-epimorphisms) and [the regular case of the difference formula of Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) are earlier results.
The difference here is the fixed scalar term under arbitrary change of the second factor and the order comparison for the rank closure.
Local and external searches on epimorphisms, amalgamation and Sylvester ranks provided those interfaces, with no external comparison theorem used in place of the argument.

## The order itself recovers the integral rank

[C1041](../claims/Yin_C_A1041_v1.md#decision-reviewed-minimal-elements) and [R1000](../audits/reviews/Yin_R_A1000_v1.md#finding) work on countably generated commutative parameter algebras over an uncountable algebraically closed field.
They specialize any regular probability simultaneously to closed points, preserving the mass of each fixed clopen eventually.
The choices are compatible on countably many positive mass restrictions and define regular couplings by clopen tests.
All ranks given by their measure are limits of sequences of minimal ranks below them.
The integral rank below any rank is precisely the least upper bound of all minimal elements beneath it.

[C1042](../claims/Yin_C_A1042_v1.md#decision-reviewed-minimal-lifts) and [R1001](../audits/reviews/Yin_R_A1001_v1.md#finding) identify the tracial comparison when the center of the original completed regular ring \(E\) is a field \(F\) of actual scalars.
The parameter ring for formal complexification is
\[
                            F\otimes_{\mathbb Q}\mathbb C .
\]
All ranks with the prescribed rational restriction correspond to ranks over this central parameter algebra with coefficients in \(E\).
The closed face recovered by integration is the closed convex hull of all coefficient conjugates of the original rank.
At **each** prime, a single automorphism matches any countable list of matrices exactly.
For a countable \(F\), every minimal extreme lift is a coefficient conjugate and every extreme lift dominates one.
For countable ICC groups this applies to the canonical rational rank.
It complements [the maximal boundary](Yin_L_A0157_v1.md#the-canonical-rank-of-one-icc-group).
In particular the canonical complex rank is always minimal in the fixed fiber, although its maximality requires that \(F\) be algebraic in the ICC case.

## Comparing two free copies

[C1043](../claims/Yin_C_A1043_v1.md#decision-reviewed-free-orbit-test) and [R1002](../audits/reviews/Yin_R_A1002_v1.md#finding) test an arbitrary normalized complex rank on the group algebra of a countable group.
Adjoin one free cyclic generator by the greatest complex extension with its regular rank.
The resulting rank agrees with the canonical rank on all **integral** matrices exactly when the original candidate differs from the canonical rank by one coefficient automorphism.
This gives equality of the sets of ranks at any fixed shape and support.
Two copies suffice for the mixed comparison on an ICC group.
If both rational restrictions are prescribed, even the one-sided upper bound by the canonical rank on rational matrices of their free product forces a single common automorphism.
For arbitrary groups four copies give the equality test, with the automorphism chosen on each countable subgroup when necessary.
Keeping the second rank canonical tests equality without an automorphism ambiguity.
Finite presentations combine in these free products and torsion-freeness is preserved by reduced words as in [C1025](../claims/Yin_C_A1025_v1.md#rank-preserving-automorphisms-before-identifying-their-field).

[C1044](../claims/Yin_C_A1044_v1.md#decision-reviewed-free-haar) and [R1003](../audits/reviews/Yin_R_A1003_v1.md#finding) give the corresponding one-unitary theorem for any countable rational star algebra with a bounded tracial representation.
The reduced tracial free product realizes the greatest extension by [the two-vertex calculation](../claims/Yin_C_A0981_v1.md#incidence-matrices).
An extra free Haar unitary makes countably many independent copies available.
The factor assertion for these copies only needs a nonzero centered element in a fresh copy and the two orthogonal products with an approximation to a centered central element.
This covers also nondiffuse inputs.
For two representations both generating factors, agreement on rational matrices already gives a common change of coefficients, without adjoining a unitary.
The automorphism may fail to preserve conjugation outside the specified scalar field.

## What a second tracial representation sees

[C1045](../claims/Yin_C_A1045_v1.md#decision-reviewed-tracial-variables) and [R1004](../audits/reviews/Yin_R_A1004_v1.md#finding) treat another tracial representation sharing the rational ranks under the scalar center assumption on the first and countability of \(F\).
Members of \(F\) become central affiliated operators in the second.
Their ordinary joint law lives on embeddings of \(F\) respecting the involution.
The center-valued rank of each matrix is the function given by the corresponding coefficient conjugate of the original rank.
The algebra of central projections seen by ranks is generated by the zero sets of the scalar relations in the parameter ring.
This proves an exact distinction.

- Extremality requires each such zero projection to be zero or the identity.
- Minimality requires each central coordinate to have pure point law.
- Their conjunction gives a single embedding as the full joint law.

For a real transcendental scalar and a diffuse coordinate on an interval, the rational ranks agree but the diffuse law gives an extreme rank which is not minimal.
This illustrates why even a full measure statement for ordinary embeddings cannot simply be transferred to the constructible Borel structure on all sets.

These tests do not establish the rank lattice for the canonical representation.
[S96](../strategies/Yin_S_A0096.md#route) examines the difference between such a rank and its maximal lift by differentiating the coefficients.
