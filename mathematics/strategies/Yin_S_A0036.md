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
| priority | Pursue the cyclic kernel dimensions one character at a time using C770 and the limits on comparing twists in C777. Test the small integral kernels of C779 on groups containing a cyclic subgroup of the full allowed order. |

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

## Which traces can be compared

On the determinant component of C765, [C777](../claims/Yin_C_A0777_v1.md#decision-reviewed-common-traces) and [R730](../audits/reviews/Yin_R_A0730_v1.md#finding) rule out a finite-dimensional projective representation of any nontrivial twist, even on a finite-index subgroup.
For a fixed bounded section the orders of the ratio subgroups allowing a common tracial state, or a faithful one, form two finite divisor-closed sets.
Every nested pair of such sets containing one can occur upon changing the section.
The individual twisted kernel dimensions are unchanged by the corresponding change of gauge and coefficients.
In every tracial comparison the two different systems stay apart by the Kazhdan estimate C777 (1).
There is also a rank estimate for arbitrary intertwiners.
Take a Kazhdan pair \((F,\kappa)\) for the central extension at the level with the compression, as in [C765](../claims/Yin_C_A0765_v1.md#property-t-and-finite-covers).
Write \(\pi_1,\pi_2\) for the two representations of the extension in a common finite tracial algebra.
Their central scalars are distinct, so the rank of \(\pi_1(z)T-T\pi_2(z)\) equals the rank of \(T\).
Applying [C797 (2)](../claims/Yin_C_A0797_v1.md#a-bound-from-a-spectral-gap) and [R749](../audits/reviews/Yin_R_A0749_v1.md#finding) to the direct sum and the upper right block gives
\[
          \max_{s\in F}\operatorname{rk}(\pi_1(s)T-T\pi_2(s))
                     \ge\frac{\kappa^2}{4}\operatorname{rk}T
\]
even for singular unbounded \(T\).
The normalization on two copies cancels on the two sides.
This bound does not require a bounded section or closeness to a scalar multiple of a unitary.
The weak closure of their concrete joint representation contains a rectangular unitary even when the norm closure has a common faithful trace.
These distinctions rule out inferring the individual rank lattice merely from the availability of a joint trace.

## The integral gap in a cyclic corner

By [C779](../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) and [R731](../audits/reviews/Yin_R_A0731_v1.md#finding), it suffices throughout the bounded torsion class to exclude an integral Gram matrix with kernel dimension strictly between zero and \(1/\ell(G)\).
One can restrict further to two-generator groups with infinite nontrivial conjugacy classes, no nontrivial finite-dimensional linear representation over any field and a cyclic subgroup of order \(\ell(G)\).
If \(e\) averages that subgroup, the equivalent test asks whether every nonzero element in \(eD_{\mathbb Q}(G)e\) is injective there.
It suffices to check the positive contractions obtained from a single off-diagonal entry of an inverse Gram matrix as in C779 (4).
The reduction can replace the least common multiple \(L\) by \(L^N\) and therefore does not transfer coefficients under a hypothesis confined to one prescribed \(L>1\).

## One group for each factorial

The fixed two-generator group \(J_M\) of [C781](../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) and [R732](../audits/reviews/Yin_R_A0732_v1.md#finding) has \(\ell(J_M)=M\) for \(M>0\).
Use \(M=n!\) and the integral pencils of C781 (1) with at most three terms per row and column.
To prove A0005 it suffices to find one open interval inside \((0,1)\) omitted by their scaled nullities \(M\nu\) for infinitely many \(n\).
If a violation exists, every such interval is met for all sufficiently large \(n\).
The normalization uses both tensor powers and a final cyclic group, so the same implication for a fixed finite torsion bound has not been proved by this argument.

## A fixed integral matrix as the group varies

Apply the integral gap in C779 before the [cyclic construction of C780](../claims/Yin_C_A0780_v1.md#one-fixed-matrix-on-two-generators), checked in [R733](../audits/reviews/Yin_R_A0733_v1.md#finding).
If A0005 fails, a single integral word matrix \(T\) in two variables has \(\ell(V_m)\nu_{V_m}(T^*T)=\beta^m\) with \(0<\beta<1\) and \(\ell(V_m)=m l^m\) for a fixed \(l\ge2\).
Thus (1) in C780 for integral matrices already implies A0005 over the complex numbers.
The matrices in this test are fixed as \(m\) varies, while a hypothesis bounded in \(\ell\) need not see this sequence.
For a prescribed finite central subgroup the [other construction in C780](../claims/Yin_C_A0780_v1.md#a-prescribed-finite-central-subgroup) keeps the central order fixed and changes one scalar in a Hermitian pencil.
Within a single twisted algebra of a mixed identity free group the [substitution argument](../claims/Yin_C_A0780_v1.md#what-substitutions-can-do-in-a-single-group) leaves open a discrete nonintegral lattice.

## One measure independent of the witness

In [C784](../claims/Yin_C_A0784_v1.md#decision-reviewed-single-measure) and [R736](../audits/reviews/Yin_R_A0736_v1.md#finding) the fixed matrix in the preceding test is encoded by a single rational probability measure on two letters, independent even of the original witness.
A failure forces \(L\nu=c'\beta^m\) for this measure on generating pairs with \(L=c m l^m\), where \(l\ge2\) and \(0<\beta<1\) are fixed.
The open estimate is a lower bound \(L^{-1-\varepsilon}\) for all sufficiently large \(L\), separately for each \(\varepsilon>0\).
The [finite permutation tests in S3](Yin_S_A0003.md#a-single-symmetric-probability-measure) use the same measure but different quantifiers on groups and pairs.

## Keeping the order of a finite normal subgroup

Suppose \(K\) is a finite normal subgroup of order \(k\).
By [C794](../claims/Yin_C_A0794_v1.md#decision-reviewed-normal-kernel) and [R746](../audits/reviews/Yin_R_A0746_v1.md#finding) a failure transfers to a central cyclic extension of a finite-index subgroup of \(G/K\).
One can take a cyclic kernel of order \(k\), or choose its order so that the new least common multiple is exactly \(\ell(G)\).
The determinant of an implementing unitary is corrected using an intertwiner for the first power of the determinant character fixing the irreducible representation.
For one particular \(G\) keep the degree of that representation in the lattice test.

If \(G/K\) is torsion-free, the full assertion on the class at order \(k\) is equivalent to the integral test on central cyclic extensions at the same order.
By [C793](../claims/Yin_C_A0793_v1.md#decision-reviewed-central-integral) and [R745](../audits/reviews/Yin_R_A0745_v1.md#finding) this integral reduction also works for each fixed finite abelian central subgroup.
A rational projection on some central product has a nontrivial cut at a failing character.
Multiplying copies of the projection and its complement suppresses cancellation across different characters.
A second product with different power identifications on the center gives one common fractional nullity on a whole orbit after adjoining free letters.

The [periodic test of C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic), checked in [R748](../audits/reviews/Yin_R_A0748_v1.md#finding), detects that failure by exponential decay for fixed entries on odd cycles, with \(\ell\) growing only linearly in the cycle length.
This last test uses larger groups than the fixed-order integral reduction.
For general bounded torsion the same measure still gives (4) of C796.
For the determinant levels in C765 the first test needs only integral matrices on products with one common central subgroup, before adjoining any free letters.

## Three character projections

Take projections \(P,Q,R\) for one-dimensional characters on finite subgroups \(H,F,K\) with \(f=|F|=\ell(G)\).
If \(PQ,QR\ne0\) but \(PQR=0\), then the positive group-ring element \(QPQ+1-Q\) has nullity strictly between zero and \(1/f\) by [C800](../claims/Yin_C_A0800_v1.md#decision-reviewed-three-projections) and [R752](../audits/reviews/Yin_R_A0752_v1.md#finding).
This would settle A0005 negatively with a finite certificate of the operator identities, once the subgroup orders were bounded in the realizing group.
The test excludes prime \(f\) and \(f=4\).
At order four the two-projection rank is at least \(1/7\), and a four-cycle in the coset graph forces the full \(1/4\).
For general \(f\), one of the two coset graphs must have a four-cycle and, for characters of order a power of the same prime \(p\), both outer subgroups must have index over their intersection with \(F\) greater than \(p\).
A presentation realizing the cancellations has to keep the three subgroups embedded and prevent finite subgroups of order not dividing \(f\).

Two restrictions narrow the search for such a presentation.
Form triangles for *all* paths from an \(H\)-coset through an \(F\)-coset to a \(K\)-coset, identifying the edges with the same endpoints.
By [C804](../claims/Yin_C_A0804_v1.md#decision-reviewed-angle-obstruction) and [R756](../audits/reviews/Yin_R_A0756_v1.md#finding), cancellation precludes invariant positive angles with triangle sums at most \(\pi\) and link circuits of length at least \(2\pi\).
This rules out using a nonpositively curved triangle metric on that complex to certify the finite subgroup bound.
A different complex or an algebraic certificate remains possible.

If all finite subgroups are elementary abelian \(2\)-groups, [C806](../claims/Yin_C_A0806_v1.md#decision-reviewed-affine-covers) and [R758](../audits/reviews/Yin_R_A0758_v1.md#finding) express cancellation as a cover of \(F\) by affine subspaces with negative signs.
Splitting along subspaces where the dimension inequality is sharp and excluding four disjoint affine lines of distinct directions settle this test at \(f=8\) under that hypothesis.
For other groups of order eight the comparison of centralizers must account for noncommuting involutions.
For larger elementary abelian groups test whether the signed cover forces a subspace where the dimension inequality becomes an equality.

## Testing the same denominator inside the group

For a fixed group \(G\) write \(\mathcal F(G)\) for its finitely generated subgroups with finite abelianization.
By [C821 v2](../claims/Yin_C_A0821_v2.md#decision-reviewed-common-denominator) and [R775](../audits/reviews/Yin_R_A0775_v1.md#finding),
\[
               d(G)=\operatorname{lcm}_{P\in\mathcal F(G)}d(P).
\]
In particular a violation in \(G\) gives a complex matrix on such a \(P\) violating even the larger allowed denominator \(\ell(G)\).
The proof uses the greatest extension of compatible Sylvester ranks from [C820](../claims/Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) and [R773](../audits/reviews/Yin_R_A0773_v1.md#finding).
Adjoining a free factor supplies a minimal corner while the crossed product in that corner is indexed by the original group.
The denominator assertion follows on returning to \(G\).

The family \(\mathcal F(G)\) is directed since the images of two subgroups in the abelianization of their join generate a finite abelian group.
For a bounded torsion example one can thus include finitely many finite subgroups whose orders already have least common multiple \(\ell(G)\).
In particular look for an obstruction with the same allowed denominator and with finite abelianization throughout the search.
The reduction alone gives no bound on the size of a violating matrix.

Under bounded scalar nilpotence in \(R_G\), [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent) and [R776](../audits/reviews/Yin_R_A0776_v1.md#finding) also give
\[
                       \Lambda(G)=\bigcup_{P\in\mathcal F(G)}\Lambda(P).
\]
This equality retains individual values in the additive group even if there is no common denominator.
In fact every matrix projection over \(R_G\) is equivalent over that ring to one of the same size over some \(R_P\).
For extensions with locally indicable quotient, use (1) there to test the nilpotence bound entirely on the normal subgroup, taking central supports with respect to the ambient group.

## Next step and decision conditions

1. **Finite-order cyclic-character kernel dimensions on property-(T) central quotients.**
   Compare complex kernel dimensions at nontrivial finite-order characters of the central cyclic kernel in [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) and [C765](../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) against the trivial-character conical leading ranks of [C766](../claims/Yin_C_A0766_v1.md#setting-and-conclusions), either controlling the same minors at a finite-order character or isolating a fractional rank denominator exceeding \(\ell(G)=l\).
2. **Three-tree cyclic-permutation lifting and prime-power homogeneous sections.**
   Test whether a cyclically permuted three-tree action with equal \(3\)-parts of \(\ell(G_{\mathcal F})\) and \(\ell(G)\) ([C689](../claims/Yin_C_A0689_v1.md#combining-different-chains), [D088](../drafts/Yin_D_A0088.md#a-prime-cyclic-permutation-and-compatible-matrices)) or a prime-power quotient outside elementary-amenable kernel quotients ([C639](../claims/Yin_C_A0639_v1.md#finite-extensions)) admits a homogeneous unit section or projective class outside \(I(G)\), distinguishing the fixed-group coefficient problem in [S24](Yin_S_A0024.md#route) from the class reduction in C779.
