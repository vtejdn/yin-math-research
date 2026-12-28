---
author: Yin
---

# Independent review of C2178 on abelian denominators and integer ranks

## Finding

At 2026-12-28T09:47 UTC an isolated reviewing agent for Yin checked the full statement and argument of the [initial decision of C2178 v1](../../claims/Yin_C_A2178_v1.md#decision-initial), dated 2026-12-28T09:43 UTC.
The reviewer had no part in developing the proof and received the fixed proposal and its mathematical inputs without development discussion, author defenses or prior review conclusions.
The argument establishes all three parts within their stated hypotheses.
The following checks use the cited results at their indicated interfaces.

**Separation and the rank gap.**
After moving the right labels to the left, the commuting differences in [C2041 (5)](../../claims/Yin_C_A2041_v1.md#isolating-one-summand) kill every other summand and increase rank by at most \(2^{m-1}\).
The remaining expression involves only the action of the tested subgroup on the indicated lamp orbits.
Restricting to countably many labels preserves rank by the coset decomposition.
The assignments to the commuting lamps are equivariant for that action, including the two constant assignments on disjoint orbits.
Thus [C1905 (4)](../../claims/Yin_C_A1905_v1.md#cyclic-letters) bounds the specialized rank of the bordered matrix from above by its original rank.
The diagonal pivots have the same full rank on both sides because each acting subgroup retains its regular trace.
A specialized remainder of rank less than one vanishes in the abelian fraction field.
Only that individual subgroup needs to be torsion-free here.
The characters therefore give C2041 (6) for every choice, including the characters of finite quotients.
The [compatible retractions](../../claims/Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) apply inside the one ordered abelian group, so the resulting intersection pieces can be absorbed in the other \(m-1\) fields.
The rank stays below the next induction threshold.
This includes the trivial subgroup and ends at rank one for a single nonzero fraction.

Taking the product over the finite quotient characters preserves the full rank of the support differences of every denominator factor.
A contrary factor in the smaller lattice stays a nonunit in the larger one and has width zero there along the extended functional.
Additivity of width would produce a factor of width zero in a twist of the original denominator.
After collection, a lattice of maximal rank meets every lattice from another class in lower rank, and its own distinct cosets are disjoint.
For each nonempty subset of intersecting cosets, varying one character on the quotient by the corresponding saturation avoids association with a prescribed irreducible factor outside a null set.
Indeed matching finite supports fixes the translation and a coefficient ratio fixes the character on a nonzero quotient label.
The finite union leaves the empty-subset term as the only possible pole in C2041 (6).
This proves polynomiality class by class, also when the set of intersecting cosets is empty.

**The module and its evaluation.**
Conjugating whole blocks preserves the group-ring numerator and both hypotheses.
For a fixed orbit the left subgroups from \(x A_{bx} F_b v_b\) have class \(x[H_b]x^{-1}\), since the labels in \(A_{bx}\) belong to \(N_b\).
Equality of classes within that orbit means equality of the cosets \(xN_b\).
Different orbits cannot give equal classes.
Separation therefore gives (4), with polynomial contributions harmless.
The chosen \(K_b\) contains the group labels of the \(A_{bx}\) and all the needed subgroup generators.
For a finite family of affiliated coefficients the multiplier \(c=(1+\sum aa^*)^{-1/2}\) has affiliated inverse and satisfies \(caa^*c\le 1\) for each coefficient.
Orthogonality on distinct right cosets then gives (5) with the indicated right module convention.

Finite-index intersection and the product of twists move denominators past group elements in either direction.
The common multiples in \(\mathbb CH_b\) give both unions in (6) and put all entries of \(F_b\) in them.
The left modules \(R_b s^{-1}\) are free and directed, giving the required flatness.
Clearing on the left identifies \(J_b\) with the finite free map kernel because all auxiliary columns are unique.
Clearing on the right puts a common multiple of every basis column in \(J_b\), giving surjectivity after localization, while flatness gives injectivity.
The localized resolution splits from its free end and hence survives tensoring with \(U\).
This step requires no flatness of \(U\) over the group ring.

Induction along the free left \(R_b\)-module \(R\) now gives the resolution of \(J\) and its evaluation through the actual inclusion.
Idempotence preserves \(J\).
The pullback of the two surjections from projective modules gives the stated stable isomorphism of their kernels, so induction on resolution length applies to each summand.
Additivity of higher Tor and the inclusion identify the evaluation of \(PJ\) with \(PU^n\) and justify the alternating class in (1).
For a group-ring idempotent \(e\) on columns, its range projection \(p\) satisfies \(pe=e\) and \(ep=p\).
Thus the summed traces coincide, and [C2041's integer trace argument](../../claims/Yin_C_A2041_v1.md#the-integer-trace) applies directly to the torsion-free group and extends to differences of projective classes.
Conjugation by the invertible block matrix also preserves the image class for the reversed product.

**The sufficient group condition.**
At an infinite cyclic step a power of a lift preserves the selected finite-index subgroup of the finitely generated kernel, giving the required finite-index iterated extension.
In the skew polynomial ring, surjectivity of \(\alpha^j\) gives the right ideal property at degree \(j\), and right multiplication by \(t\) gives the increasing chain.
Stabilization yields finite generation by degree reduction, which survives passage to Laurent powers and then the finite module extension.
In the induced module sequence the displayed difference is balanced by \(bt^{-1}=t^{-1}\alpha(b)\).
Its highest shifted component detects injectivity and the quotient reduces to degree zero, giving exactly the multiplication kernel.
The cone thus increases the projective dimension bound by at most one.
The finite-index average is independent of representatives by balancing and equivariant by permutation of the cosets, even without normality.
Successive finite free covers consequently give the asserted finite resolutions.

**Applications.**
In (2), \(WAVD^{-1}\) fixes \(W\operatorname{im}A\), has range there and gives an isomorphic image via \(W\) with inverse \(AVD^{-1}\) on that range.
Omitting zero summands leaves invertible diagonal entries, and the empty case forces \(A=0\).
For [C2067's row test](../../claims/Yin_C_A2067_v1.md#consequences-for-the-original-problems), its thresholds apply with \(L=AA^*\) and right side \(A^*\).
The exact row uses the same cyclic cosets, so the stated commensurator hypotheses still apply.
The map \(CA\) fixes \(\operatorname{im}A^*\) and kills \(\ker A\), giving \(ACA=A\).
The spectral and determinant conclusions retain the restrictions of C2067.

For \(Q=YD^{-1}\), the operators \(1-Q\) and \(Q\) split \(\ker Q(Q-1)\) into the two indicated kernels.
Right multiplication by a unit preserves rank, giving the equality preceding (3).
Zero rank there would force an idempotent of scalar rank zero or one by (1), hence \(Y=0\) or \(Y=D\).
The remaining expression has at most \(ab\) translated fractions.
For two nonzero plane values, \(ab\le m^2\) makes their proposed strict lower bounds sum to more than the upper bound in (3).
A zero value leaves the other a unit since the difference is a nonzero Laurent polynomial in an infinite-order element.

**Sources and limits.**
The trace input is [Ope26g, Corollary 1.2(i)](../literature/Ope26g/Yin_U001.md#ope26g-u001) as used by C2041.
The comparisons with [C656](../../claims/Yin_C_A0656_v1.md#statement) and [C2177](../../claims/Yin_C_A2177_v1.md#the-four-point-bound) agree with their statements.
The classical Noetherian result for virtually polycyclic group rings is proved locally here, but the proposal lacks a checked bibliographic attribution for it.
That source identification remains a follow-up independent of the mathematical conclusion.
This review does not independently audit the external proof, the full proofs of the cited Claims or any Task completion.
It establishes no general existence of the stated relative inverse.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2178_v1.md#statement) | All hypotheses and conclusions, including both product orders, evaluated classes and the sufficient group condition. |
| [Finding](#finding) | [Relative inverses](../../claims/Yin_C_A2178_v1.md#relative-inverses) | Rectangular images, cyclic cosets and the row test under the stated thresholds. |
| [Finding](#finding) | [Two kernels and a rank gap](../../claims/Yin_C_A2178_v1.md#two-kernels-and-a-rank-gap) | The torsion allowance for the rank gap, (3) and the strict plane exclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2178_v1.md#argument) | Whole proof, from separation through the module construction, resolutions, evaluation and both applications. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Lamp differences, pivot comparison, intersections, pole separation and integer trace as used here. |
| [Finding](#finding) | [C1905](../../claims/Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Rank direction in (4) for equivariant commuting substitutions with the tested subgroup acting. |
| [Finding](#finding) | [C2067](../../claims/Yin_C_A2067_v1.md#decision-reviewed-uniform-row-gap) | Exact cyclic row recovery, spectral mass and determinant scopes. |
