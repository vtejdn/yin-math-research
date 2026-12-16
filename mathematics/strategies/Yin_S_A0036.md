---
author: Yin
---

# Semisimple Artinian regular closures, finite-subgroup K0-induction, and virtual-torsion splitting tests

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Decide complex strong Atiyah on discrete groups with bounded finite-subgroup orders ($\ell(G)<\infty$) by testing semisimple Artinian structure of $\mathcal R_{\mathbb C,G}$, finite-subgroup $K_0$-induction surjectivity across finite and graph-of-groups extensions, and virtual-torsion splitting counterexample constructions. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare the rank lattice with individual determinant-class finiteness without assuming a nonnegative logarithm. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test finite-order cyclic-character complex kernel dimensions against trivial-character conical leading ranks on the property-(T) determinant level (C765 and C766), alongside prime-power section obstructions and three-tree tuple-stabilizer projective lifting. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0002](Yin_S_A0002.md#route) | Carries bounded-torsion graph-of-groups permanence, finite-extension $K_0$-induction surjectivity, and virtual-torsion splitting obligations separated from torsion-free Bass–Serre localization. |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Carries semisimple Artinian regular-closure structure, scalar equality $D_{\mathbb C,G}=\mathcal R_{\mathbb C,G}$, and external $M_{\ell(G)}(\mathcal D)$ inner-rank comparison obligations separated from torsion-free right-commutator analysis. |

## Current question and mechanism

A torsion-free normal subgroup \(K\) of index \(m\) satisfying complex strong Atiyah gives a rank denominator dividing \(m\).
For \(G\) the target is \(d(G)=\ell(G)\), the least common multiple of the orders of the finite subgroups.
The [finite-index calculation of C399 v4](../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) leads to right dimensions over \(D_K\) of the simple modules of the actual crossed product \(D_G\).
It need not be simple.
The [prime-power calculation of C639](../claims/Yin_C_A0639_v1.md#homogeneous-units) gives a direct test of the smaller denominator.
If \(G/K\) is a \(p\)-group and \(\ell(G)<m\), look for a group section in homogeneous units of matrices of size \(m/(p\ell(G))\) over \(D_K\).
Such a section would give an actual kernel dimension \(1/(p\ell(G))\) over \(\mathbb CG\).
For a minimal failure with quotient \(C_p\times C_p\) and \(\ell(G)=p\), every line must lift in \(G\) and the whole quotient must fail to lift in \(G\).

## Inputs and obstruction

The [projective condition of KLS17](../audits/literature/KLS17/Yin_U001.md#the-projective-formulation-with-its-full-hypothesis) requires enough classes in the actual semisimple division closure.
An ordinary induction theorem for the group algebra still needs a passage to this closure.
For finite stabilizers in tree actions the [lifting argument in C640](../claims/Yin_C_A0640_v1.md#lifting-through-trees) uses projective summands and two counts with stabilizer weights.
The [assembly argument](../claims/Yin_C_A0640_v1.md#two-tree-assembly) allows noncocompact actions on a product of two trees by passing to covering spaces of invariant subcomplexes with finite quotient.
It gives no lifting theorem for an unrestricted CAT(0) action.

The determinant bound and the rank lattice require separate tests.
The wreath product in [C462](../claims/Yin_C_A0462_v1.md#statement) contains finite lamp groups of unbounded order.
The lamplighter examples in [C634](../claims/Yin_C_A0634_v1.md#statement) and [C635](../claims/Yin_C_A0635_v1.md#statement) also have unbounded finite subgroups and use complex coefficients for divergence.
Already [C463](../claims/Yin_C_A0463_v1.md#statement) and [C434](../claims/Yin_C_A0434_v1.md#statement) give negative finite logarithms on torsion-free groups under their stated group existence inputs.
None of these values disproves the rank lattice.

## Two-tree sharpness and three-tree support comparison

The initial counterexample probe on 15 December 2026 tested all three lines of a quotient of order four via [C639](../claims/Yin_C_A0639_v1.md#a-two-tree-test-with-all-three-lines-lifting), and the geometric lifting proof of [C640](../claims/Yin_C_A0640_v1.md#finite-subgroup-induction) established the sharp denominator two while excluding a simultaneous homogeneous section ([R590](../audits/reviews/Yin_R_A0590_v1.md#finding), [R591](../audits/reviews/Yin_R_A0591_v1.md#finding)).
The [localization route through S1](Yin_S_A0001.md#localization-at-many-free-subgroups) then yielded [surjectivity on projective classes](../claims/Yin_C_A0657_v1.md#rings-and-rank-denominators) without assuming preservation of the vertex classes, with ordinary assembly supplied in all three [geometric cases](../claims/Yin_C_A0657_v1.md#geometric-consequences) by [C640](../claims/Yin_C_A0640_v1.md#two-tree-assembly) ([R607](../audits/reviews/Yin_R_A0607_v1.md#finding)).
That settles the three-tree lifting test whenever pairwise stabilizers are uniformly bounded and finite, whereas under a bound only on triple stabilizers the working [three-localization dual-relation-module draft](../drafts/Yin_D_A0088.md#duals-of-the-actual-relation-modules) exhibits infinite generation of the full three-dual intersection and formulates [a prime-index compatible-matrix criterion](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices) whose coefficient system over a product of two free groups remains open.

## The index of a stabilizer of classes

Let \(I(G)\) denote the image of the sum of the projective class groups of the finite subgroups in \(K_0(D_G)\).
For the chains in [C689 (3)](../claims/Yin_C_A0689_v1.md#combining-different-chains) let \(G_{\mathcal F}\) be the stabilizer of the commensurability classes of the chain, \(m_{\mathcal F}\) its index and \(c\) the gcd of these indices.
Then
\[
 c K_0(D_G)\subseteq I(G),\qquad
 \ell(G)\mid d(G)\mid\gcd_{\mathcal F} m_{\mathcal F}\ell(G_{\mathcal F}).
\]
The [central idempotent argument](../claims/Yin_C_A0689_v1.md#the-central-idempotents-and-the-index) checks induction component by component even for a nonnormal subgroup.
[R640](../audits/reviews/Yin_R_A0640_v1.md#finding) covers the projective and numerical differences.
The [chain construction in S1](Yin_S_A0001.md#a-chain-fixed-up-to-commensurability) and the [localization question in S2](Yin_S_A0002.md#taking-more-than-two-successive-trees) leave at most an extra factor of three on a product of three locally finite trees with uniformly bounded finite tuple stabilizers.
For a transitive cyclic action the remaining case requires equal 3-parts of the finite subgroup denominators on the class stabilizer and the overgroup.

A separate consequence of [C694](../claims/Yin_C_A0694_v1.md#consequences-for-complete-deletion) under the tail test there is that every finite-denominator group in the selected class has equal actual division and regular closures.
Its central projections come from the torsion subgroup of the elements with finite conjugacy class.
This comparison requires no determinant sign, but gives no bound on a matrix size inside a simple factor.
The possible excess of \(d(G)\) over \(\ell(G)\) within such a factor remains a separate test.

## Projective induction along virtually abelian edges

For vertices \(V\) satisfying \(D(V)\), the [comparison in C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion) and [C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges) give the two surjections from vertex classes through the graph of regular rings to the regular closure of the graph group whenever each edge is virtually abelian with its own bound on torsion.
Consequently generation by finite subgroup classes passes from the vertices.
Even without this generation hypothesis the actual additive rank groups add, so for a graph with \(\ell(G)<\infty\), sharpness at all vertices implies sharpness for \(G\).
The [independent review](../audits/reviews/Yin_R_A0667_v1.md#finding) separates the unbounded edge case from the assertion about the actual regular rings.

For an edge group with torsion the passage to a finite-index abelian subgroup needs no normality.
The column of inverse coset representatives extracts the original maximizing projection as a direct summand of the larger one.
There is no conclusion about finite **overgroups of the graph** from this compression alone.

## Testing the intersection at each incidence

The [graph criterion in C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) allows the incident subgroup to be larger if its image in the quotient by the common kernel of all maps to sofic groups is amenable.
It suffices to check equality at the intersection with that kernel in the original vertex.
For instance every amenable edge qualifies on the finite products of [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks).
At a rank-closed edge use [C398 (4)](../claims/Yin_C_A0398_v1.md#conclusions) after [C417 (5)](../claims/Yin_C_A0417_v1.md#conclusions) to transfer generation of projective classes from the actual regular rings of the vertices.
This leaves the question of classes from the subsequent finite extension.

## Finite products inside the enlarged group

The [one-group construction in S47](Yin_S_A0047.md#the-comparison-on-the-original-subgroup) transfers generation by finite subgroup classes to a finitely presented overgroup of any recursively presented group of finite denominator.
It keeps the actual denominator and the least common multiple of finite subgroup orders, so a discrepancy between the two also persists exactly.

A different comparison in [C749](../claims/Yin_C_A0749_v1.md#a-finite-product-suffices-at-finite-denominator) starts with all finite products of a family, allowing repetitions, each multiplied by the same \(Y\).
If these groups have a common denominator then there exists a finite product \(L_0\) in that family such that every allowed overgroup \(H\) of \(L_0\) gives
\[
                    K_0(R_{Y\times L_0})\simeq K_0(R_{Y\times H}).
\]
The class and [the argument for iteration](Yin_S_A0047.md#mixed-products-and-changes-of-the-coefficient-group) concern graph products and extensions with free quotient, not arbitrary overgroups.
Each initial group must itself have integral ranks, since a single rational rank with nontrivial reduced denominator would give unbounded denominators by external tensor powers, and an irrational rank already contradicts the hypothesis.
Torsion may remain in \(Y\), leaving open when the empty list suffices for \(L_0\) on individual primitive classes over \(Y\).

## Central cyclic kernels over a torsion-free group

The [line systems in S48](Yin_S_A0048.md#the-central-quotients) admit a test outside the positive determinant hypotheses.
If the quotient by the central cyclic group is torsion-free, every finite subgroup lies in that central group.
For central order \(l\), the bound in A0005 then asks for the sum of the \(l\) twisted regular ranks to be integral.
With complex coefficients one may multiply by an individual central character projection.
Thus each twist must separately have integral ranks, so the individual finite-order twists should be compared directly with the ordinary group ring of the quotient rather than passed to an order limit.

## Positive characteristic versus the complex rank lattice

For [the one group and its finite central quotients in C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center), the entire localized algebraic class group over a field of positive characteristic comes from the cyclic kernel.
Even a nontrivial character summand with the unit as a free generator can have every negative multiple of that class represented by projectives.
These group calculations cannot be substituted for an induction theorem on the actual complex regular closure, where fixed finite-order twists contrast with the varying infinite cyclic parameter in [S48](Yin_S_A0048.md#the-central-quotients).

## The complex calculation on one determinant level

For the group at the [selected determinant level](../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression), the full and punctured groups have property (T), as do the indicated central quotients.
For the full and punctured complexes on that level every finite connected cover has zero real first cohomology.
On the full complex there are independent classes of the free kernel that the rational tests miss and the residue-field tests detect at the indicated finite levels.
[R717](../audits/reviews/Yin_R_A0717_v1.md#finding) separates the conclusions over the rationals and the residue field.

Keep the test of complex kernel dimensions on the characters of a finite cyclic kernel separate from both homology calculations.
The [conical estimate of C766](../claims/Yin_C_A0766_v1.md#setting-and-conclusions) concerns the infinite central extension and the leading term at the trivial character.
It supplies no upper bound for rank at a particular finite-order character.
A useful comparison would control in that character the same minors that have a nonzero leading term, or find a specific rank missing from the lattice.
No group in this component calculation has been shown to violate the complex denominator.

## A derivative detecting the finite characters

For a central extension \(H\) by \(\mathbb Z^r\) with bounded section cocycle, let \(G=H/\langle z_i^{l_i}:1\le i\le r\rangle\).
For a lift \(L\) of a complex matrix \(B\) over \(G\), [C770](../claims/Yin_C_A0770_v1.md#decision-reviewed-central-derivative) and [R722](../audits/reviews/Yin_R_A0722_v1.md#finding) give the injective positive matrix
\[
 A=\left((L^*L)^2+\sum_i |z_i^{l_i}-1|^2 I\right)^r,\qquad
 \left.\frac{d}{ds}\right|_{0+}\mathcal P_H(A+s^2I)
   =\frac{\pi\,\operatorname{vol}(B^r_1)}{(2\pi)^r}\dim_G\ker B .
\]
Here \(B^r_1\) is the real Euclidean unit ball.
The factor is one for a cyclic kernel.
The logarithm at \(s=0\) is finite and nonnegative even before any rank assertion.
The remaining question is whether the derivative divided by the displayed factor lies in \(\ell(G)^{-1}\mathbb Z\) when \(\ell(G)\) is finite.
Finite jets away from the selected characters can be fixed independently of the kernels, so estimating those jets alone cannot resolve this question.

## Next step and decision conditions

1. **Finite-order cyclic-character kernel dimensions on property-(T) central quotients.**
   Compare complex kernel dimensions at nontrivial finite-order characters of the central cyclic kernel in [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) and [C765](../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) against the trivial-character conical leading ranks of [C766](../claims/Yin_C_A0766_v1.md#setting-and-conclusions), either controlling the same minors at a finite-order character or isolating a fractional rank denominator exceeding \(\ell(G)=l\).
2. **Three-tree cyclic-permutation lifting and prime-power homogeneous sections.**
   Test whether a cyclically permuted three-tree action with equal \(3\)-parts of \(\ell(G_{\mathcal F})\) and \(\ell(G)\) ([C689](../claims/Yin_C_A0689_v1.md#combining-different-chains), [D088](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices)) or a prime-power quotient outside elementary-amenable kernel quotients ([C639](../claims/Yin_C_A0639_v1.md#finite-extensions)) admits a homogeneous unit section or projective class outside \(I(G)\), keeping algebraic-to-complex scalar lifting in [S24](Yin_S_A0024.md#route) tied to actual determinant-class hypotheses.
