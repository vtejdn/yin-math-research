---
author: Yin
---

# Direct-power determinant permanence, p-adic completed rational evaluations, and same-group modular stable finiteness

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Settle mixed direct-product permanence and its implication \(D(G)\Longrightarrow D^\infty(G)\) and single-group modular stable finiteness and \(p\)-adic rational evaluation faithfulness (Branch 1 of the intrinsic characterization contract). |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Determine whether the integral determinant bound on a single group \(G\) transfers to all finite direct powers \(G^b\) and mixed direct products, and characterize injectivity of the \(p\)-adic-to-analytic rational evaluation homomorphism. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Test whether integral rank and determinant bounds on a torsion-free group persist on finite direct powers and force positive-characteristic matrix stable finiteness on \(G\) itself. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Decide direct-power determinant and rank stability on finitely presented torsion-free groups where positive-characteristic one-sided inverse lifts would obstruct direct-power closure. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Prioritize the C766 central-extension algebraic tensor filling test and original-extension inverse test (separating EF_p(Q) and localization-kernel idempotence from growing-complexity C762 approximations), alongside single-group compatible-rank exclusions beyond local hypercentral p-kernels and four-term supports (C752) and separate split-word direct-product tests. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0017](Yin_S_A0017.md#route) | Absorbs same-group modular direct-finiteness Schur elimination (C464, C469, C473, and C474) and rational determinant-majorant separation (C466). |
| predecessor | [Yin_S_A0025](Yin_S_A0025.md#comparing-the-two-evaluations) | Carries the \(p\)-adic completed rational evaluation homomorphism, modular inverse error powers, and radical character bounds separated from multi-prime circuit compression. |
| predecessor | [Yin_S_A0032](Yin_S_A0032.md#finite-presentations-and-the-remaining-product-question) | Carries the unfinished direct-power and mixed-product determinant and rank permanence questions after completion of the finitely presented nonsofic separation in C590. |

## Current question and mechanism

Three previously separate investigations reduce to one shared algebraic-analytic problem on a discrete group \(G\):

1. **Single-group versus direct-power determinant bound (\(D(G)\stackrel{?}{\Longrightarrow}D(G^b)\)) and modular stable finiteness.**
   By [C473](../claims/Yin_C_A0473_v1.md#decision-reviewed-coset-coefficients) and [C591 v2](../claims/Yin_C_A0591_v2.md#statement), if \(G\) satisfies Lück's integral determinant bound \(\mathcal P_{G^b}(X)\ge 0\) on **all finite direct powers** \(G^b\) (\(b\ge 1\)), then \(\mathbb F_p G\) is stably finite for every prime \(p\) (no matrices \(A_0,B_0\in M_r(\mathbb ZG)\) can satisfy \(A_0 B_0\equiv I_r\not\equiv B_0 A_0\pmod p\)).
   Conversely, any group satisfying \(D(G)\) on a single copy while failing matrix stable finiteness over some \(\mathbb F_p\) would refute direct-power permanence of \(D(-)\).
   On \(G\) itself without passing to \(G^b\), the block Schur elimination of [C474](../claims/Yin_C_A0474_v1.md#decision-reviewed-schur-realization) and [C591 v2](../claims/Yin_C_A0591_v2.md#a-bound-for-one-group) bounds the extra nullity of a weakly invertible lift and forces \(\det_{\mathcal N(G)}(h)\ge p\) for every affiliated-invertible \(h\in\mathbb ZG\) whose mod-\(p\) reduction lies in the two-sided defect ideal \(\mathcal I=(I_r-B_0 A_0)\triangleleft\mathbb F_p G\).
2. **Injectivity of the \(p\)-adic completed rational evaluation homomorphism.**
   Let \(\mathcal E_p(G)\) be the closure of \(\mathbb ZG\) inside the \(p\)-adic completion \(\widehat{\mathbb ZG}_{(p)}=\varprojlim_m(\mathbb Z/p^m\mathbb Z)G\) under matrix inversions whose mod-\(p\) reduction is invertible.
   Under \(D(G)\), [C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) constructs a surjective homomorphism \(\mathrm{ev}_p:\mathcal E_p(G)\rightarrow\mathrm{ev}_\infty(\mathcal E_p(G))\subseteq U_G\), and [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) proves that \(\mathrm{ev}_p\) is injective at **every** prime \(p\) whenever \(D(G^b)\) holds for all \(b\ge 1\) (including groups with arbitrary torsion, discharging condition (3) of [C582](../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) in [Yin_S_A0013](Yin_S_A0013.md#rational-coefficients-and-subgroup-cosets)).
   If \(\mathrm{ev}_p\) failed injectivity at finite precision on some group satisfying \(D(G)\), some finite power \(G^b\) would already violate \(D(G^b)\).

## Verified inputs and current obstructions

- **Modular inverse error powers and Witt-carry growth:**
  For a lifted one-sided inverse \(A U_0\equiv I_k\pmod p\) with defect \(R_1=p^{-1}(I_k-A U_0)\), the powers of the forward error cannot stay inside any virtually cyclic ([C581](../claims/Yin_C_A0581_v1.md#reduction-modulo-an-integer)) or virtually nilpotent ([C583](../claims/Yin_C_A0583_v1.md#decision-reviewed-coset-equations)) subgroup, and at least one coset support count in [C584](../claims/Yin_C_A0584_v1.md#one-sided-inverses-at-increasing-precision) grows linearly with precision \(m\), corresponding to the super-carry regime \(\|R_1\|_{\ell^1}\ge 1\) in the dual-weight Witt filtration of [L109](../ledger/Yin_L_A0109_v1.md#dual-weight-witt-vector-carry-filtration-for-p-adic-modular-inverses).
  On a single group \(G\), [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) restricts any two-term residue in \(\ker\mathrm{ev}_p\) to \(p=2\) with relative order two.
- **Radical structure and single-copy sufficiency classes:**
  Any nonzero element of \(\ker\mathrm{ev}_p\) with nonzero mod-\(p\) residue must have at least two support elements in each occupied fiber over \(G/R_{\mathrm{sof}}(G)\) ([C587](../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations)), and restriction to \(R_{\mathrm{sof}}(G)\) retains \(D(-)\) ([C604](../claims/Yin_C_A0604_v1.md#decision-reviewed-higher-precision)).
  Character and commutator bounds handle finite conjugacy classes ([C592](../claims/Yin_C_A0592_v1.md#decision-reviewed-finite-orbits)), nonnormal finite subgroups of locally finite normal subgroups ([C594](../claims/Yin_C_A0594_v1.md#decision-reviewed-arbitrary-action), [C595](../claims/Yin_C_A0595_v1.md#decision-reviewed-finite-lattices)), two Prüfer factors ([C597](../claims/Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier)), perfect locally finite subgroups via twisted traces ([C600](../claims/Yin_C_A0600_v1.md#decision-reviewed-diagonal-products), [C601](../claims/Yin_C_A0601_v1.md#decision-reviewed-twisted-traces)), slow-growth involutions ([C614](../claims/Yin_C_A0614_v1.md#the-two-projections-for-an-involution)), solvable-quotient separation ([C612](../claims/Yin_C_A0612_v1.md#decision-reviewed-one-copy-lattices)), large abelian-section commutator images ([C615](../claims/Yin_C_A0615_v1.md#decision-reviewed-commutator-images)), and finitary permutation or prime-to-\(p\) linear actions ([C618](../claims/Yin_C_A0618_v1.md#decision-reviewed-finitary-traces), [C619](../claims/Yin_C_A0619_v1.md#decision-reviewed-finitary-permutation-quotients)).
- **Remaining barriers:**
  1. For a prescribed support envelope, [C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap) and [C606](../claims/Yin_C_A0606_v1.md#decision-reviewed-sharp-completed-tests) reduce testing to a single computable power \(G^b\), but unbounded word-length products in [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) have no uniform power exponent \(b\), and unrestricted integer families on two Prüfer groups outside \(\mathcal E_p(G)\) evade character-fiber sums.
  2. On a finitary linear action in characteristic \(p\) the vector permutation trace can lose arbitrarily many powers of \(p\) in normalization.
     The [centralizer restriction of C638](../claims/Yin_C_A0638_v1.md#decision-reviewed-centralizer-restriction) avoids that normalization when a locally finite normal subgroup has infinite nontrivial conjugacy classes and zero Jacobson radical over \(\mathbb F_p\).
     It does not apply directly to a nontrivial locally finite \(p\)-group.
     In the unreviewed [minimal-support locally finite \(p\)-group draft](../drafts/Yin_D_A0090.md#the-remaining-central-obstruction), idempotent-ultrafilter retractions force finite conjugacy orbits in bounded-exponent normal nilpotent subgroups and isolate a central element of order \(p\) in the restricted subgroup killed by all finitary complex linear representations, pending comparison with the local series conditions of C688.

## Single-group restriction by conjugation

On 15 December 2026 the proposed test on \(\operatorname{SL}_{\infty}(\mathbb F_{p^h})\) led to a restriction valid even if the group containing this normal subgroup is not locally finite.
Instead of adjoining independent copies of \(G\), [C638 (4)](../claims/Yin_C_A0638_v1.md#obtaining-one-nonzero-coefficient-modulo-the-prime) uses the positions of conjugated labels in one finite subgroup to isolate a centralizer coefficient with an integral multiplier nonzero modulo \(p\).
An ordered product of conjugates can be injective on the chosen finite sets even when the conjugates do not commute.
The [dimension estimate (5)](../claims/Yin_C_A0638_v1.md#large-images-for-arbitrarily-high-powers-in-one-finite-subgroup) is uniform in the power once that finite subgroup has been fixed.
The resulting [determinant estimate](../claims/Yin_C_A0638_v1.md#the-logarithm-on-the-centralizer) transfers the full bound without a loss at the prime.
Restrictions may be repeated along descending chains, starting with \(G\) itself or with its sofic radical.

Thus the single-group bound suffices at the indicated prime for the stable special linear group as radical, and more generally when the centralizer reached this way passes the coefficient test.
The normalization problem remains for arbitrary subgroups of a finitary linear group.
The [augmentation ideal calculation](../claims/Yin_C_A0638_v1.md#scope-of-the-algebraic-input) shows exactly why one cannot assume (5) for locally finite \(p\)-groups.
This separates the two characteristic-\(p\) examples in the original proposal.

## Next step and decision conditions

1. Test whether the coefficient bound of [C615](../claims/Yin_C_A0615_v1.md#statement) rules out a nonzero family in the remaining locally finite \(p\)-groups.
   A useful step must control all precisions with the same support envelope or exhibit a family that defeats the bound.
2. Seek analogues of [C638](../claims/Yin_C_A0638_v1.md#statement) for infinite-order normal subgroups.
   In particular test products of differences whose logarithm is zero, keeping the contribution on the actual support of a singular matrix.
3. For the two-term obstruction of [C604](../claims/Yin_C_A0604_v1.md#the-case-of-an-involution), try to separate the two character components without higher direct powers, including a central involution over a radical of exponential growth.
4. For the converse question, distinguish a modular factorization through too few columns from a one-sided inverse over the same group.
   Test stable finiteness on the original incidence group of [JZ26](../audits/literature/JZ26/Yin_U001.md#jz26-u001) before adding stable letters, and keep the requirement on all direct powers in [A0008](../tasks/Yin_T_A0008_v2.md#contract).

## Restrictions for infinite-order groups

[C646](../claims/Yin_C_A0646_v1.md#decision-reviewed-multipliers) replaces a finite subgroup in the isolation step by a Følner set.
For torsion-free elementary amenable groups the induction removes a multiplier that is nonzero modulo the prime even if the group has exponential growth.
The [action argument](../claims/Yin_C_A0646_v1.md#actions-on-hausdorff-spaces) uses disjoint open sets to obtain internal commuting factors from rigid stabilizers.
[R597](../audits/reviews/Yin_R_A0597_v1.md#finding) independently checked both mechanisms.
In particular \(D(G)\) suffices for all the primewise implications if the intersection of kernels of maps to sofic groups is torsion-free elementary amenable.
The [incidence image criterion](../claims/Yin_C_A0644_v1.md#decision-reviewed-common-lines) forces failure of evaluation faithfulness and the determinant bound together under its strict inequality.
It leaves stable finiteness of the initial group undecided.
For an arbitrary torsion-free amenable group, test whether the same exclusion of denominators on its integral group ring already requires the positive-characteristic domain property or whether the integral logarithm itself rules out the problematic denominators.

## Direct powers before the finite attachments

The [scalar witnesses in C648](../claims/Yin_C_A0648_v1.md#decision-reviewed-all-nontrivial-images) persist in every nontrivial image after the finite attachments.
In [S33](Yin_S_A0033.md#quotients-and-the-scalar-pair) the unresolved question concerns the initial group, where the conjugators used to place the projectives in a common summand are unavailable.
Test the order on projective classes of all direct powers at once.
A state selecting only the augmentation of each group algebra does not see the rank loss.
The first issue is to obtain a state detecting a nontrivial finite subgroup and retaining that detection in the passage to many coordinates.

The [test in S40](Yin_S_A0040.md#inputs-and-obstruction) now has the bound for a projective generating the augmentation ideal and multiplicativity across all powers by [C650](../claims/Yin_C_A0650_v1.md#decision-reviewed-tensor-ranks).
The [Sylow test in C661](../claims/Yin_C_A0661_v1.md#decision-reviewed-sylow-norm) and [the obstruction in C660](../claims/Yin_C_A0660_v1.md#decision-reviewed-augmentation-path) specify what is still required on the resulting quotient.
The single-group and mixed product implications above still require separate arguments.

## Compatible ranks from one determinant bound

On 15 December 2026 the [shifted comparison of C662](../claims/Yin_C_A0662_v1.md#decision-reviewed-single-ring) made it possible to use the singular comparison of C598 over the original group.
For a fixed \(G\) with \(D(G)\), [C663](../claims/Yin_C_A0663_v1.md#decision-reviewed-compatible-ranks) gives simultaneous Sylvester matrix ranks on \((\mathbb Z/p^a\mathbb Z)G\) for all prime powers.
The unnormalized ranks at successive heights have increasing increments tending to the regular rank.
Their total deficit summed over heights and weighted by \(\log p\) across primes is at most the logarithm of the integral matrix, including when it is singular.
In particular each residue rank at the first level takes the full regular value on every integral matrix with logarithm zero, such as a difference from an infinite-order element.
The [independent review](../audits/reviews/Yin_R_A0614_v1.md#finding) covers a single choice working on every matrix, the changes of height and the borderline case of vanishing common rank on a completed rational evaluation.

The [coefficient criterion (13)](../claims/Yin_C_A0663_v1.md#a-formulation-using-integer-group-ring-operations) removes the analytic quantities from the statement of an equivalent condition.
Its converse uses only dilations having zero reduction.
This gives no proof of the required inequalities from stable finiteness or from evaluation faithfulness.
The content for the direct-product question is the necessary rank structure.
An approach to sufficiency by building ranks on a product must control the coefficient bound even on these dilations.

The kernel of the analytic evaluation equals the common zero set of these ranks on the rational expressions at that prime.
Test whether these ranks can be chosen to separate individual nonzero residues, beginning with a finite central subgroup of order \(p\).
Faithfulness at height one would suffice for the single-group implication.
For the converse, first check preservation of stable finiteness on all powers under split extensions by free abelian groups using the augmentation filtration.
Test whether assuming the determinant bound also for these extensions forces the correct values on all finite subgroup matrices and the cyclic quotient comparisons for locally indicable subgroups.
A violation would separate the two properties.

## Summing over the precisions

For every choice of ranks in [C663](../claims/Yin_C_A0663_v1.md#statement), [C673](../claims/Yin_C_A0673_v1.md#decision-reviewed-prime-contributions) turns the cumulative loss at each prime into an additive function on the invertible matrices of the actual rational closure.
The key identity is [the comparison at two precisions](../claims/Yin_C_A0673_v1.md#the-comparison-at-two-precisions).
It applies even if the common corner is singular.
The [independent review](../audits/reviews/Yin_R_A0624_v1.md#finding) covers the change of presentation and absolute convergence of the weighted prime sum.
On integral full matrices the remaining logarithm is nonnegative, and it vanishes on invertible matrices over the rational group algebra.
There is no established uniqueness across choices of ranks.

Apply the precision comparison to a nonintegral element in the image of the completed evaluations on a sofic normal subgroup.
Multiplication by such an element must preserve the bound even after multiplication by a fixed matrix selecting a summand of that subgroup.
First test selecting a single character of a finite normal subgroup and then allow the finite subgroup to move.
The issue is whether the same selector can be used at every precision without paying its denominator at each step.
The [height strategy](Yin_S_A0041.md#route) considers a second way to control restrictions to subspaces.

## Comparing the ranks on subgroups

Write \(S\) for the intersection of kernels of maps from \(G\) to sofic groups.
Under \(D(G)\) one can put a determinant bound on a ring containing the divided lifts of restrictions to \(S\).
The remaining issue is which nonzero coefficients can survive in the kernel of rational evaluation.
The following comparisons of 15 December 2026 use only the single-group hypothesis.

* [C678](../claims/Yin_C_A0678_v1.md#decision-reviewed-bounded-torsion) and [R629](../audits/reviews/Yin_R_A0629_v1.md#finding) give evaluation faithfulness at every prime when \(S\) is elementary amenable with bounded finite subgroup orders.
  A choice of support avoiding the finite normal torsion permits the removal of a multiplier.
  The denominator on the retained subgroup is independent of the precision.
* [C680](../claims/Yin_C_A0680_v1.md#decision-reviewed-character-products) and [R631](../audits/reviews/Yin_R_A0631_v1.md#finding) show that the first rank is the Ore rank on every torsion-free elementary amenable subgroup.
  For evaluation faithfulness one may instead cover each finite subset of \(S\) by a product of a finite abelian subgroup and a torsion-free elementary amenable subgroup.
  A single character sum is used at arbitrarily high precisions after the finite set is fixed.
* [C683](../claims/Yin_C_A0683_v1.md#decision-reviewed-artinian-ranks) and [R634](../audits/reviews/Yin_R_A0634_v1.md#finding) force every regular element of the group algebra of an elementary amenable subgroup of bounded finite subgroup orders to have full first rank.
  When a finite normal subgroup gives nilpotents, one first passes to a rank on a quotient and then verifies the central scalars in each matrix factor of positive weight.
* [C684](../claims/Yin_C_A0684_v1.md#decision-reviewed-locally-finite-kernel) and [R635](../audits/reviews/Yin_R_A0635_v1.md#finding) use this comparison to rule out nonzero fixed columns.
  Stable finiteness follows if every finite subset of \(S\) lies in a subgroup \(L=R Q\le S\), with \(R\) locally finite and normal in \(L\) and \(Q\) elementary amenable with bounded finite subgroup orders.
  The argument allows arbitrary intersections \(R\cap Q\) compatible with those assumptions.
  This last conclusion alone gives no proof of evaluation faithfulness.

## Quotients and normal series

[C686](../claims/Yin_C_A0686_v1.md#decision-reviewed-character-selection) and [R637](../audits/reviews/Yin_R_A0637_v1.md#finding) use one test on a completed coefficient family throughout a restriction and a quotient.
For a test at a prescribed precision one fixes a higher precision from the growth bound on the supports before choosing a finite set of conjugations.
The cost in digits may depend on the test but is uniform in the size of the finite abelian group used for the character sum.
A lift of a whole subgroup of the quotient is unnecessary.
For a locally finite abelian normal subgroup and a torsion-free elementary amenable quotient, [C687](../claims/Yin_C_A0687_v1.md#decision-reviewed-central-layers) removes the finite presentation assumption as well.
This gives evaluation faithfulness at every prime.
The [new rank on a central quotient](../claims/Yin_C_A0687_v1.md#a-sum-over-powers-of-a-central-ideal) adds the contributions of all layers of one finite central nilpotent ideal.
The [review](../audits/reviews/Yin_R_A0638_v1.md#finding) checks passage to the whole central subgroup and the different argument for torsion of orders prime to the characteristic.

For stable finiteness fix \(p\) and let \(P\) be the largest locally finite normal \(p\)-subgroup of \(S\).
Assume \(P\) has an increasing continuous series of \(S\)-normal subgroups with abelian factors.
The [finite coefficient test](../claims/Yin_C_A0686_v1.md#passing-through-an-increasing-series) passes to \(S/P\).
The resulting ideal cannot contain certain products of an idempotent and a full rank multiplier.
To apply this test in smaller groups, distinguish passage to the image of the whole ideal from restriction to the support of a fixed column.
A normal subgroup in the latter support group need not be normal in \(S\).

[C688](../claims/Yin_C_A0688_v1.md#decision-reviewed-ascending-series) and [R639](../audits/reviews/Yin_R_A0639_v1.md#finding) pass the exclusion across a continuous increasing normal series of locally nilpotent or locally finite factors in \(S/P\).
Only the subgroup carrying the unwanted labels and the larger subgroup containing their finitely many relevant translates enter the choice of a multiplier.
Torsion needs to be bounded in that calculation alone.
Thus \(D(G)\) implies \(\mathrm{SF}_+(G)\) if \(S\) is virtually solvable or hyperabelian.
The [two-sided wreath product construction](../claims/Yin_C_A0688_v1.md#an-elementary-amenable-group-where-the-induction-cannot-start) rules out assuming that every elementary amenable group admits the required series.

There are two different questions when a normal locally finite subgroup is present only in some of the groups used for the calculation.
Can one still retain a single nonzero coefficient at sufficiently high precision, and can one exclude fixed columns using the first rank alone?
In such a subgroup an ideal of first rank zero may be larger than the image of the obstruction to rational evaluation.
Test the first question on groups with no locally finite normal subgroup obtained by directed unions.
For the second, try to project the finite support of a fixed column through a locally finite normal subgroup of prime power torsion without assuming a splitting.

On the explicit nonsofic extension of [S22](Yin_S_A0022.md#what-can-be-made-invariant-at-the-prime-two) the direction of implication differs.
One obtains the prime-two conclusions from a limit of ranks without assuming a real determinant bound on that extension.
Thus the subgroup tests above and the limit construction give separate information about the converse problem.

## Single polynomials in the support of an ideal

A nonzero ideal in a subgroup algebra may be forced to meet the algebra of one finitely generated torsion-free nilpotent subgroup.
When this holds at every finite index, [C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection) makes the first rank faithful there under the single determinant bound.
The [review](../audits/reviews/Yin_R_A0641_v1.md#finding) covers the directed unions, the stated normal series without a nontrivial locally finite normal subgroup and the two-sided wreath product of C688.
If the intersection of kernels of maps to sofic groups satisfies this criterion over the prime field, the evaluation conclusion follows at that prime.
A nontrivial locally finite normal subgroup prevents the ideal criterion itself.
Test the image of the obstruction after passage to the quotient by this subgroup.
For an abelian kernel use a character component and track the power of the prime lost by choosing it before normalizing the rank.
The unreviewed [local-series and three-term affine obstruction draft](../drafts/Yin_D_A0110.md#a-three-term-obstruction-to-lifting-the-ideal-argument-and-a-rank-test-by-powers) develops a two-step \(O_p(\log^2(2+s))\) character selector answering [the directed-union projection question](../drafts/Yin_D_A0110.md#a-consequence-for-directed-unions) and localizing fixed-column exclusion across [central or finite-\(A\)-orbit normal \(p\)-series](../drafts/Yin_D_A0110.md#a-central-series-inside-the-local-normal-primary-subgroup), while exhibiting [a finitely generated solvable double-obstruction group](../drafts/Yin_D_A0110.md#combining-the-two-obstructions-in-one-finitely-generated-group) where both local series conditions fail.

The [diagonal family of S43](Yin_S_A0043.md#the-central-line) supplies the simultaneous determinant and evaluation conclusions even in the presence of a central Prüfer subgroup killed by all maps to sofic groups.
The mixed products in that family enter its defining tests, so these examples do not establish permanence for a pair chosen in advance.

## A single family on coset spaces

For \(L\le H\le G\) take the matrix of \(A\) between finitely many input cosets \(F\) of \(H/L\) and a finite set \(E\) of output cosets containing the full image of the support times \(F\).
Keep the coefficients in the group ring of \(L\).
The [Vandermonde comparison in C704](../claims/Yin_C_A0704_v1.md#decision-reviewed-coset-comparisons) gives
\[
          |F|r(A)\le r(A_{E,F})\le |E|r(A)
\]
for the same ranks at each prime and each precision.
With just \(D(G)\), choose a map into a sofic group.
The comparison works when the kernel on \(H\) is contained in \(L\) and the image of \(L\) is locally finite.
Other stabilizers can be tested using permutation modules over the given group.
[R655](../audits/reviews/Yin_R_A0655_v1.md#finding) also verifies the additional cases using the regular wreath product and the sharper \(1/s\) lower bound for scalar evaluations with residual support of size \(s\) when the trivial stabilizer is available.

If the [extension in S40](Yin_S_A0040.md#stable-finiteness-on-permutation-modules) preserves the determinant bound, one can impose these inequalities at once on all subgroup pairs, including those inside the common kernel of the sofic images.
Then on amenable subgroups even the higher-precision ranks are fixed by finite matrices on Følner sets.
Test whether these extra comparisons follow from the single-group bound for stabilizers which cannot be reached by a map to a sofic group.

## A test using integral lifts

For a fixed prime \(p\), [C738](../claims/Yin_C_A0738_v1.md#decision-reviewed-modular-inverses) characterizes the existence of a single Sylvester rank on \(\mathbb F_pG\) below the regular ranks of **all** integral lifts.
The precise condition is full regular rank for \(I+pB\) for each integral square \(B\).
On all powers the same equivalence permits symmetry, consistency and multiplicativity across coordinates.
The proof conditions a rank by a series of tensor products before imposing multiplicativity, so that each bound still holds after further conditioning.
With \(D^\infty(G)\) one obtains, in addition, full rank modulo \(p\) for every integral full-rank matrix of logarithm zero, and faithfulness in the absence of elements of order \(p\).
[R689](../audits/reviews/Yin_R_A0689_v1.md#finding) also covers the support estimates and the kernel when torsion is present.

For the comparison on \(H/L\), [C739](../claims/Yin_C_A0739_v1.md#decision-reviewed-lamp-comparisons) only needs that same inverse test on **one** extension by a restricted sum of lamps.
Using \(G\) as the set of sites already gives all locally finite \(L\), the estimate \(1/s\) for a nonzero leading digit with support size \(s\), and stable finiteness of the original group ring.
The restriction \(D(G)\) still enters the other direction of the comparison of the two evaluations.
[R690](../audits/reviews/Yin_R_A0690_v1.md#finding) checks the finite certificate, including the use of a torsion-free lamp.
The [new use of diffuse groups in S46](Yin_S_A0046.md#the-size-of-the-rank-loss) distinguishes the sign on these extensions from their stable finiteness problem.
It remains to recover the comparison from the hypothesis on the original group alone.

## The single copy after the counterexample

The separation in [S46](Yin_S_A0046.md#the-counterexample-on-every-power) rules out deducing \(D(G)\) from stable finiteness of all powers.
For branch (1) the opposite direction starts with the entire logarithmic bound on one copy.
[C752](../claims/Yin_C_A0752_v1.md#decision-reviewed-short-supports) and [R703](../audits/reviews/Yin_R_A0703_v1.md#finding) exclude the first four terms in the zero ideal of the first modular rank if there is no element of order \(p\).
They also give a uniform bound away from the listed exceptions and a recursion by subtracting a translated conjugate.
At four terms in characteristic two the remaining infinite configuration can involve a quotient onto a wreath product with locally finite kernel.
The normal subgroup in that analysis is normal in the group of differences of the support.
Do not promote it to a normal subgroup of the ambient group.

Test the recursion on a minimal support with at least five terms, including supports that generate groups with no abelian normal subgroup.
On the product side, [S48](Yin_S_A0048.md#the-central-quotients) tests whether the separate quotient maps can each have an image satisfying \(D\) while retaining the whole obstruction on taking the diagonal map.
A single quotient satisfying \(D\) need not supply the same modular rank on the shared relations as a second quotient.

## A quotient that loses the entire obstruction

For the common element in [C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) the two-term bound of C752 works at a single prime and on a single copy.
Every image satisfying \(D\) must kill that element, even if the image is not known to be sofic.
Hence a diagonal image into two such groups cannot retain this construction.
To use the direct-product test one would have to split the support before the common identification, or realize the rank loss on a longer polynomial vanishing under both projections individually.
The [central test in S48](Yin_S_A0048.md#a-common-word-and-the-product-question) keeps the former question separate from the hyperlinear one.

## The two analytic evaluations near one central character

For the central extensions in [S48](Yin_S_A0048.md#separate-traces-and-the-order-of-vanishing), [C766](../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients) compares the vanishing order at the trivial character with the filtration by powers of the central differences in the completed ring.
One quotient hypothesis is \(\mathrm{EF}_p(Q)\), and a separate one is idempotence of the kernel of universal localization mapping to the completed image over \(Q\).
[R718](../audits/reviews/Yin_R_A0718_v1.md#finding) verifies the separation of these hypotheses and the additional inverse requirement on the extension.
In the full triangle example any disagreement at the first coefficient in [C766 (17)](../claims/Yin_C_A0766_v1.md#the-coefficient-of-the-central-difference-from-a-filling) under the stated evaluation assumptions would obstruct an algebraic tensor filling for a specified cycle.

The [simultaneous approximation in C762](../claims/Yin_C_A0762_v1.md#simultaneous-limits) permits independent prescriptions in all completed group rings and at one real operator using a varying sequence of group polynomials.
This leaves the question about exact zero for a **single** expression untouched.
Give priority to the filling problem or an actual failure of the inverse test on the original extension, keeping the [cost of approximations in S25](Yin_S_A0025.md#sharp-spectral-cost-with-growing-complexity) separate.
