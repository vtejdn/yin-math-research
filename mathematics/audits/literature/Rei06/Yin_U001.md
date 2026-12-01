---
author: Yin
---

# Actual group closures and universal matrix localization

<a id="rei06-u001"></a>
## Inspected edition and fixed ambient rings

Use the [complete published chapter and selected edition comparison](readme.md#localization-input).
The needed source is the 2006 chapter, rather than the earlier author preprint.
The scoped inspection covers Definition 4.6, Definition 4.8, the relevant part of Section 5, and Theorem 6.3/Addendum 6.4 with the free-group discussion.

The general notions of [division closure, rational closure and universal matrix localization](../Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) are already retained.
Rei06, Definition 4.6, printed p. 120/PDF p. 130, uses right modules: a map \(R\to S\) inverts a matrix when scalar extension to \(S\) makes that matrix invertible.
Its universal localization is initial among such maps.
For an inclusion \(R\subset S\), \(\Sigma(R\subset S)\) is the set of all square matrices over \(R\) invertible in this particular ambient ring \(S\).
Definition 4.8, printed pp. 121--122/PDF pp. 131--132, defines the actual division and rational closures as the least inverse-closed intermediate rings for scalar elements and square matrices, respectively.

In Section 5, printed pp. 123--124/PDF pp. 133--134, the source fixes
\[
 D\Gamma=D(\mathbb C\Gamma\subset U\Gamma),\qquad
 R\Gamma=R(\mathbb C\Gamma\subset U\Gamma),\qquad
 \mathbb C\Gamma_\Sigma
   =\mathbb C\Gamma_{\Sigma(\mathbb C\Gamma\subset U\Gamma)}.
\]
Thus \(\mathbb C\Gamma_\Sigma\) is initially an abstract universal ring, whereas both closures are subrings of the actual affiliated algebra \(U\Gamma\).
Proposition 4.10(iii), printed p. 123/PDF p. 133, gives a canonical surjection from the former to the rational closure and explicitly warns that this map need not be injective in general.
Note 5.2, printed pp. 124--125/PDF pp. 134--135, says the two closures coincide if either is a skew field.
Its proof uses Proposition 4.9: a von Neumann regular ring is rationally closed in every overring.

<a id="actual-localization-theorem"></a>
## Theorem 6.3 and Addendum 6.4(U)

The source's class \(\mathcal C\), Definition 6.1 on printed pp. 125--126, is the [Linnell class already retained from Lin93](../Lin93/Yin_U001.md#group-class-and-exact-theorems): it contains free groups and is closed under the specified finite or finitely generated abelian extensions and directed unions.
Theorem 6.3 and Addendum 6.4(U) are both on printed p. 126/PDF p. 136.
Assume \(\Gamma\in\mathcal C\) and that orders of finite subgroups of \(\Gamma\) have a common finite bound.
Then \(D\Gamma\) is semisimple, \(D\Gamma=R\Gamma\), and the canonical map
\[
                   \mathbb C\Gamma_\Sigma\longrightarrow R\Gamma
\]
is an isomorphism.
Theorem 6.3 also states surjectivity of the finite-subgroup \(K_0\) colimit map through \(K_0(\mathbb C\Gamma)\) to \(K_0(D\Gamma)\); that assertion is not needed for the present localization input.

For free groups the additional discussion on printed p. 127/PDF p. 137 explicitly identifies \(D\Gamma=R\Gamma\) as a skew field and states the universal-localization identification for that actual field.
This is stronger than merely embedding the group ring in some abstract skew field.
It supplies, for an actual free group \(F\),
\[
            \mathbb C F_{\Sigma(\mathbb CF\subset U(F))}
                      \cong D(F)\subset U(F).
\]
The hypotheses are satisfied: free groups belong to \(\mathcal C\) and have no nontrivial finite subgroups.

<a id="proof-and-comparison-limits"></a>
## Proof interfaces and limits

The statements, ambient notation and hypotheses above were checked in the complete published chapter.
Its proof discussion invokes Linnell and other sources for the group-class theorem and the free-group universal-field input; it is not itself a full proof of all those results.
The [retained Lin93 inspection](../Lin93/Yin_U001.md#hughes-lewin-and-universality) separately checks the distinction and cited Hughes--Lewin interface for the actual free field.
The exact published localization statement is accepted as an established external input at this scope.
Neither the full chapter nor its reference proofs were independently audited in this unit.

The inspected statements and relevant proof interfaces agree with the corresponding 2003 author-preprint passages listed in the [edition correspondence](readme.md#localization-input).
That comparison does not extend to unselected pages.
Addendum 6.4(O), on printed p. 127, has the smaller elementary-amenable hypothesis for the scalar Ore assertion.
It is not a scalar Ore statement for free groups.
No assertion for arbitrary torsion-free groups, no general injectivity of the canonical map to a rational closure, and no new Atiyah group coverage is inferred from this source inspection.
