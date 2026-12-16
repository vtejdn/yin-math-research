---
author: Yin
---

# Low algebraic K-groups in positive characteristic and stabilizers on all powers

## Finding

At 2026-12-16T04:59 UTC I independently reviewed [Yin_C_A0747_v1](../../claims/Yin_C_A0747_v1.md#statement), Git blob `7f490343a2935a07390f1c1fb217b3c2a5756524`, for Yin.
I was a separate agent in an isolated context and took no part in developing the argument.
I first inspected the fixed mathematics and the relevant [A0008 v2 question](../../tasks/Yin_T_A0008_v2.md#original-question), formed initial findings, then compared the source statements, conventions and cited source units.
The review excluded proposer discussions, author defenses and prior review verdicts.
The argument invokes no upstream project Claim requiring an earlier review finding.

**Mathematical finding.**
The full argument supports (i)–(iv) with the same localization throughout, for either \(\mathbb Z[1/p]\) or \(\mathbb Q\).
The assertions about all finite powers concern the specified generators and negative groups.
They supply no implication from stable finiteness to their hypotheses or from the calculation to a determinant bound.
I did not assess [Task completion](../../tasks/Yin_T_A0008_v2.md#completion-criteria).

### Cyclic inverse images

The block factorization of \(D(U)\) and the product with \(D(V)D((VU)^{-1})\) give the stabilized commutator with lower block \(U^{-1}V^{-1}VU=I\).
The elementary commutator with a spare index gives the reverse containment.
Normalization by \(U(0)^{-1}\) changes no kernel class, and the enlargement factors the top term as \((U_bt^{b-1})(tI)\) without moving a coefficient across \(t\).
Both off-diagonal blocks have positive degree and the maximum degree drops.
For the resulting \(I-X\) the successive homogeneous components of its polynomial inverse are \(I,X,\ldots,X^m\) with \(X^{m+1}=0\).
The power \(p^a>m\) therefore kills the class even for a noncommutative algebra.
Evaluation is split, and the natural central Laurent summand (5) carries its kernel injectively into the kernel one degree higher.
This proves (4) down through all negative degrees, separately for \(t\) and for \(t^{-1}\) with the inverse twist.

In (6) the inverse automorphism has the same difference image and fixed group as the forward one.
In the twisted category of finite free right modules the product of homogeneous terms contributes \(g_j\theta^j(f_i)\) in degree \(i+j\).
Invariance under idempotent completion in nonconnective theory includes all finitely generated projectives in degree zero.
Over \(\mathbb F_p\) the Laurent division argument and elimination leave only constants and powers of \(t\).
Exactness forces \(\partial[t]\) to generate the localized rank group.
The two projections from \(\mathbb F_p^2\) give boundary coordinates \((v,0)\) for \((t,1)\), with \(v\) a unit.
The block functor for \(e,I-e\) strictly respects the twist and takes the first coordinate summand to \(eA^d\), including for \(e=0,I\).
Thus (7) holds without choosing a sign or assuming a rank function on \(A\).

### Assembly and the first two skeleta

For each infinite virtually cyclic subgroup of a torsion-free starting quotient, transfer to its normal cyclic core is injective since every nonidentity element has a nonidentity power in the core and transfer restricts there to a nonzero power map.
In the ordered-tuple model, noncyclic subgroups have empty fixed sets and prepending a fixed vertex contracts every cyclic fixed set.
Ordered nondegenerate simplices have pointwise stabilizers, so pulling back gives the full \(P_H\) as cell stabilizers.
The category induced along \(\pi\) gives (8) even without a section.
Transport of morphism labels from \(gU'\) to \(U'\) sends \(h\) to \(g^{-1}hg\), and projection to a point is inclusion.
For cyclic \(H\ne1\) powers of one lift give a section over \(H\), so (6) gives (9), including its inclusion map.
For \(H=1\) the coefficient ring is \(S\) itself.

The relative groups in (10) use the shift \(j-b\).
Negative coefficients vanish, so negative homology vanishes and only edges can impose degree-zero relations.
The edges from \(o\) reach all vertex classes, the translates of \(o\) impose the coinvariant relations, and projection to \(M_Q\) respects every face.
Under the extra surjectivity assumption the action on \(M\) is trivial and augmentation splits the coefficient inclusion.
The classes of idempotents over \(R\) then span every degree-zero group and (7) accounts for the cyclic boundary images in degree one.

With these constant coefficients, the triangle relation gives \([o,qo]m=0\) through a vertex fixed by \(q\).
Consequently \([o,v]m\) depends only on the orbit of \(v\), and modulo triangles any edge chain is the image of its boundary under this assignment.
This proves exactness in (11) also with torsion.
Subtracting the indicated connecting image leaves a vertex class with the same image on the two-skeleton.
Later skeleta add no degree-one generators by (10), and continuity gives surjectivity from vertices to the full space.
Changing a chosen lift multiplies its projective automorphism by one over \(S\), since all group elements commute with \(e\).
The trivial quotient retains all coefficient classes.

### Closure, field coefficients and powers

Swapping isomorphic extended summands while fixing the complements proves independence of the chosen idempotent representative.
Block sums and multiplication in the group variable give the indicated bilinear map through abelianization.
In (12) the same \(R\) supplies the idempotents at every stage.
For a normal subgroup \(H\) of the quotient the first inclusion is equivariant for the residual conjugation action on \(M_H\).
Taking successive coinvariants thus gives \(M_Q\), and substitution of the first-stage generators into the second stage proves (3).
Intersection and image give the same argument for each subgroup.

The pullback groups for a directed colimit keep \(N\) fixed, and each required equality among finitely many labels occurs at a common stage even with noninjective transition maps.
Matrix inverses and idempotents descend, as do stable isomorphisms after clearing localized denominators and adding a common projective.
This gives injectivity on coinvariants as well as surjectivity.
The iterated natural retraction in (5) descends negative classes, and the preimages of a subgroup have that subgroup as colimit.
These arguments establish the closure required for \(\mathcal C\) without presuming assembly for arbitrary extensions.

The kernel of the free product map to the restricted product has trivial vertex stabilizers on the stated tree and preserves vertex types.
The action is free without inversions, giving the required free kernel, with arbitrary rank allowed by directed unions.
For field coefficients the determinant after abelianization sends the scalar and group pair to its single basis monomial with nonzero coefficient, giving injectivity before either localization.
For (iv) the kernel over \(Q^m\) in the restricted product case is a directed union of finite powers, including the trivial kernel for empty support.
Only (2) is needed there.
The prime used to construct the hyperbolic base imposes no condition on the coefficient prime.

For (iii) sufficiency applies to every subgroup in question.
Conversely choose \(m=d+r\) with \(r\ge2\) and one base coset in each of the first \(d\) copies.
This works for \(d=0\) and even for \(D=Q\).
The remaining coordinates split onto \(\mathbb Z^r\) using powers of a lift of \(1\), and retraction preserves the proposed list.
In (14) every boundary is onto for the identity twist.
The first kills constants and all terms from earlier variables, while the last variable contributes an extended projective class killed by the second boundary.
Taking \(r=1-j\) tests each \(j<0\) separately.
The displayed HNN relations allow the required map to \(\mathbb Z\) independently of membership in \(\mathcal C\).
Localization gives a power of \(p\) for each class over \(\mathbb Z[1/p]\) and a positive integer for each class over \(\mathbb Q\), without establishing a uniform bound.

### Source completeness

I checked and accept the external statements at the indicated uses.
I did not re-audit the underlying spectrum constructions, transfer theorems, general tree theorem, geometric construction or any formalization.

- [Lück–Steimle v2](../../literature/pdf/LS16--arxiv-v2.pdf#page=1), Theorem 0.1(i), Remark 0.2, Example 0.3 and [Definitions 1.1–1.2 and Theorem 1.3(ii)](../../literature/pdf/LS16--arxiv-v2.pdf#page=4), give the natural splitting, Wang maps and completion used here.
  Pages 3 and 50 describe the comparison with ordinary nonconnective theory.
  For attribution of (4), I checked [Lück v2, Notation 4.6](../../literature/pdf/Luc25--arxiv-v2.pdf#page=12), the positive sign of [(4.21)](../../literature/pdf/Luc25--arxiv-v2.pdf#page=14) and [Theorem 10.11(iii)](../../literature/pdf/Luc25--arxiv-v2.pdf#page=38) for the \(\mathbb F_p\)-linear matrix category with \(N=p\).
  The target is the reduced Nil-group in degree \(j-1\), consistent with Lück–Steimle Theorem 0.1(ii) and [(7.5)–(7.6)](../../literature/pdf/LS16--arxiv-v2.pdf#page=38).
  The direct proof works separately for each twist and avoids negative exact-category Nil-groups.
- [Lück, Section 3.1.1](../../literature/pdf/Luc02--book-manuscript.pdf#page=133) gives the stable abelianization convention.
  Two relevant attributions in Cohn are [Section 5.8, p. 311](../../literature/pdf/Coh06.pdf#page=335) for [Higman enlargement](../literature/Coh06/Yin_U002.md#source-statement-and-elementary-construction) and [Section 7.10, Exercise 7, p. 500](../../literature/pdf/Coh06.pdf#page=524) for Whitehead's lemma on the stable elementary subgroup.
  The twisted degree reduction and the subgroup identity are both verified locally.
- [Bartels–Reich v1, pp. 3–8](../../literature/pdf/BR07--arxiv-v1.pdf#page=3), Definition 2.1, Remark 2.3, Examples 2.4 and 2.7, Corollary 2.9, Definition 3.1 and Remark 3.3 support the [orbit coefficient identification](../literature/BR07/Yin_U001.md#br07-u001).
  Remark 4.1, Proposition 4.2, Corollary 4.3 and Theorem 4.5 give the pullback and subgroup assertions for both injectivity and surjectivity.
  I checked [Lück–Reich, pp. 739–741](../../literature/pdf/LR05.pdf#page=37), including Lemma 63 for the increasing union of skeleta, and [p. 743 before Proposition 66](../../literature/pdf/LR05.pdf#page=41) for the torsion-free virtually cyclic classification proved locally.
  Their [pp. 708–709](../../literature/pdf/LR05.pdf#page=6) cover field regularity, negative vanishing and the determinant test in Lemma 2.
  Their left-module inverse convention gives the same generator range, and their [regular-coefficient implication](../literature/LR05/Yin_U001.md#lr05-u001) is not applied to \(S\).
- [Wegner v2, pp. 1–2 and 4](../../literature/pdf/Weg12--arxiv-v2.pdf#page=1), Theorem 1.1, Corollary 1.2, Example 3.2 and Theorem 3.4, give [assembly with coefficients](../literature/Weg12/Yin_U001.md#assembly) in all degrees and the indicated finite product closures.
  I compared [Wegner v3, pp. 2 and 5–6](../../literature/pdf/Weg15--arxiv-v3.pdf#page=5), Definition 2.1, Proposition 2.13, Example 2.14 and Proposition 2.17, distinguishing the finite wreath product variant.
  For the free product normal form, [Diekert–Weiß v3, pp. 21–22, Proposition 3.3](../../literature/pdf/DW13--arxiv-v3.pdf#page=21) restricts on a connected star with trivial edge groups to ordinary syllable reduction on words without edge letters.
  [Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) applies to the kernel action above.
  Only the example uses [Mghirbi–Douglas v1, Proposition 2.1 and Lemma 2.3](../../literature/pdf/MD26b.pdf#page=4), matching the [base and shear attachment](../literature/MD26b/Yin_U002.md#md26b-u002) on pp. 4–6.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0747_v1.md#statement) | All assumptions, quantifiers, conclusions and examples of (i)–(iv) for both localizations. |
| [Finding](#finding) | [Polynomial kernels](../../claims/Yin_C_A0747_v1.md#the-two-polynomial-kernels) | Stable elementary operations, twisted linearization, both evaluation kernels and natural descent in (4)–(5). |
| [Finding](#finding) | [Projective boundary](../../claims/Yin_C_A0747_v1.md#the-boundary-of-a-projective-class) | Wang sequence, completion, two projections and the equivariant block functor in (6)–(7). |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_A0747_v1.md#pullback-of-assembly) | Virtually cyclic classification, pullback, orbit transport and full stabilizer calculations in (8)–(9). |
| [Finding](#finding) | [Cells](../../claims/Yin_C_A0747_v1.md#what-survives-from-the-cells) | Fixed spaces, relative groups, continuity, coinvariants, triangle relations and vertex generation in (10)–(11). |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_A0747_v1.md#iterating-the-theorem) | Projective class pairing, subgroup and series induction in (12)–(13) and localized multipliers. |
| [Finding](#finding) | [Closure](../../claims/Yin_C_A0747_v1.md#closure-of-the-relative-theorem) | Extension, subgroup and directed colimit arguments including injectivity in (2). |
| [Finding](#finding) | [Free products and field coefficients](../../claims/Yin_C_A0747_v1.md#free-products-and-field-coefficients) | Assembly inputs, tree action, product closures and field isomorphisms. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_A0747_v1.md#extension-examples) | Both kernel types, all restricted product powers and the hyperbolic examples in (iv). |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_A0747_v1.md#necessity-for-the-proposed-list-of-generators) | Both directions of (iii), all tuple sizes, split retracts and all negative degrees in (14). |
| [Finding](#finding) | [Source uses](../../claims/Yin_C_A0747_v1.md#source-checks-and-limits) | Cited editions, exact external inputs, attribution and scope limits as detailed above. |
