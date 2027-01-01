---
author: Yin
---

# Independent review of the Euler obstruction for three placements

## Finding

At 2027-01-01T05:56 UTC an isolated agent for Yin independently checked the full statement and argument of [C2882 v1](../../claims/Yin_C_A2882_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics and contract listed below without prior findings, assessments or development discussion.
The three earlier Claims were supplied as inputs for an applicability check.

**Conclusion.** The necessary parity condition, both exclusions and the dimensions in the free product example follow under the stated assumptions.
The test leaves general placements and both lower-bound questions of A0006 v2 undecided.

**The kernel on finitely supported columns.** In C2532 v2 the equality conditions at \(\Lambda=a\mu(a)>1\) require membership in the intersection of all three \(a\)-eigenspaces because both entries of \(D(a)u_*\) are nonzero.
They require no coincidence assumption.
The map using \(U(u_*\otimes -)\) has the finite-support left inverse \((u_*^{\mathsf T}\otimes I)U^*\), and both maps commute with the right action.
The placed top spaces use the same seven and eight coordinates, with zero elsewhere.
Positivity of \(S_8\) identifies the seven-coordinate kernels by zero extension, including after intersection.
Splitting finite columns over the cosets \(Dg\) therefore gives exactly the induced module in C2882 (3).

**Parity.** A predecessor preserves this module since it commutes with its own square and hence with \(C\).
Restricting a free left \(\mathbb RG\)-resolution to \(A\) works because each coset summand is free over \(A\).
Tensor associativity transfers the induced maps on homology even if the predecessor has coefficients outside \(A\).
Their squares are \((1-\Lambda)I\), which rules out an odd finite dimension in any degree separately.
The augmented double complex in the argument has exact strips and finite diagonals, so eliminating components terminates and the two resolution calculations agree naturally.
The long exact sequence for \(V_0,V,I_0\) gives finiteness for \(V_0\) under the two stated finiteness hypotheses and yields \(2\chi(V)-\chi(I_0)\) for the Euler characteristic tested by parity.

**At most two choices per position.** The change of basis before congruence in C2013 gives the specified \(d\) and identity augmentation of \(S\).
The finite kernel calculation in C2532 uses finite differences along infinite \(x\)-orbits and applies to one copy before extension by cosets.
The faithful increasing action in C0560 gives the required order after inversion.
Reversing the second copy's order selects opposite extremes of the same distinct triple \(1,x,y\).
Right invariance forces a maximal product to use the maximal first label, and cancellation then determines its second label uniquely.
Thus no cancellation removes the leading coefficient, and the two different coefficient lines force zero intersection.

The resulting real splittings simultaneously describe all three kernels by subsets of a tensor basis.
Choosing distinct positions for the three placements ensures at least one consistent prescription, even if some marks recur.
For the kernel sum the conflicting intersections vanish, whereas in the last coordinate both marks can occur in an intersection because their \(\beta\)-ideals lie in independent group factors.
Every nonempty subfamily of projected ideals therefore has a free rank-one intersection.
The alternating inclusion complexes are right linear and exact on the underlying real spaces by the augmented simplex contraction on each basis vector.
They give finite free resolutions of both sums and the binomial alternating sum for \(I_0\) is one.

**A common direct factor.** Stacking on the remaining coordinates commutes with tensoring the common maps up to row order.
The kernel of that tensor product and its coordinate image give the quotient modules (4) and (5), since the unrestricted coordinate projections are onto.
Splitting the real complexes proves the homology product formula even for infinite free resolutions.
The assumed finiteness for \(V',I'\) passes to both remaining quotients by exactness, and a single separated \(\beta\)-quotient contributes Euler characteristic zero to (5).
This gives \(\chi(I_0)=1\).
For a free pair of remaining images one can first restrict to each coset of their free product.
At maximal syllable length the other factor's coset meets the support only at the selected word, including the case of length zero.
Identity augmentation precludes annihilation of this single vector, giving \(V'=I'=0\) regardless of the third placement.

**Positive degree.** With two separated positions and \(V'=0\), the coordinate projection between the separated resolutions is the identity in degree one because the second entry of \(d_i\) is \(\beta_i\).
After trivial coefficients the differentials vanish and the tensor map is onto in each degree.
The kernel of the quotient projection is \(A^7/V_0\), since a last coordinate in \(I_0\) can be removed by subtracting an element of \(V\).
Its homology polynomial is therefore \(2(2+t)^2-(1+t)^2=7+6t+t^2\).
The quotient maps from \(A^8\) and \(A^7\) induce isomorphisms in degree zero, giving \(8+2t\) for \(V\) and \(6+t\) for \(V_0\) by the two long exact sequences.
The sum has dimensions fourteen and three in degrees zero and one.

**Sources and limits.** The cited project passages supply the interfaces used above.
This review did not re-audit the earlier Claims' underlying sources or their other conclusions.
The local resolution arguments suffice mathematically.
The inspected text gives no bibliographic locators for the standard homological results it proves locally, in particular Shapiro's lemma and the Künneth formula over a field.
Their attribution remains to be checked against suitable references separately from this proof finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2882 v1 statement](../../claims/Yin_C_A2882_v1.md#statement) | All hypotheses, parity assertions, exclusions and example dimensions. |
| [Finding](#finding) | [C2882 v1 argument](../../claims/Yin_C_A2882_v1.md#argument) | Entire proof and applicability of the cited mathematical inputs. |
| [Finding](#finding) | [C2532 v2 statement](../../claims/Yin_C_A2532_v2.md#statement) | Specific matrices, embeddings, commutation condition and predecessor equation. |
| [Finding](#finding) | [C2532 v2 argument](../../claims/Yin_C_A2532_v2.md#argument) | Construction of the two blocks, equations (2) and (3), and single-copy finite kernel. |
| [Finding](#finding) | [C2013 v1 group](../../claims/Yin_C_A2013_v1.md#a-perfect-direct-product-on-two-generators) | Group and marked generators. |
| [Finding](#finding) | [C2013 v1 construction](../../claims/Yin_C_A2013_v1.md#integral-rows-with-a-gap-on-the-complement-of-the-kernel) | Matrix before congruence, kernel, injectivity and augmentation. |
| [Finding](#finding) | [C0560 v1 action](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Faithful increasing line action for the same lifted triangle group. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope with the two lower-bound questions only. |
