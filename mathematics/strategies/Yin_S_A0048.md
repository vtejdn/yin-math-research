---
author: Yin
---

# The omitted triangle words in central quotients and unitary representations

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Produce a hyperlinear image retaining an omitted word, or show exactly which approximate representations must kill it. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Test separate quotients in branch (1) and the evaluation condition on the smaller groups left open after branch (2). |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Compare the logarithms as the central character and the coefficient norms vary, keeping the fixed template requirement. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Recover the exact rank contribution of each character of a finite cyclic kernel, with torsion-free quotient. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Test integrality on the infinite cyclic extension by the distribution of the ranks of the twisted matrices. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Test a nonconstant trace of a rational projection against the central generator while retaining its actual regular representation. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0046](Yin_S_A0046.md#the-counterexample-on-every-power) |
| disposition | active |
| priority | First-priority discriminating route for A0008 and A0007; test algebraic tensor fillings, all-order vanishing-in-measure exclusions, and EF_p on the property-(T) diffuse hyperbolic level and central extensions (C753-C756, C761, C765, and C766), decide hyperlinearity versus all-dimension unitary exclusion beyond the eight-variable finite-quotient kernels (C760, C765, and C767 v2), and test split omitted-word quotient pairs for direct-product permanence. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S46](Yin_S_A0046.md#the-counterexample-on-every-power) | On 16 December 2026 the degree argument gave stable finiteness of every power for the groups before the inverse test. The negative logarithm is already present there. |
| feedback | [S33](Yin_S_A0033.md#every-nontrivial-image-of-selected-affine-examples) | Seek detection of just one word in place of simultaneous retention of many lines. |
| feedback | [S37](Yin_S_A0037.md#the-single-copy-after-the-counterexample) | Compare which of the words can survive different quotients with the determinant bound. |
| feedback | [S13](Yin_S_A0013.md#divergence-from-a-nonconstant-cyclic-trace) | Variation of a kernel trace in a cyclic direction would have implications for the individual determinant class question. |

## The free kernel and the labels

In [C753](../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) two families of unipotent four by four matrices have a common increment on each line.
The factors of the leading coefficient vector vary separately with row and column.
Consequently a cycle in the remaining row and column graph would annihilate the full leading coefficient.
[C754](../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) uses this to solve for all relations in finite steps per generator.
This identifies independent words rather than just a nontrivial kernel.
The normal subgroup can be free or free abelian, and the quotient can be separated by finite groups in the residue characteristic.

The main uncertainty is now the behavior of these words under homomorphisms and approximate representations.
An infinite-order image of every word retains the logarithm in [C753 (10)](../claims/Yin_C_A0753_v1.md#the-integral-logarithm).
Test whether the labels can be moved by symmetries of a subfield geometry so that detecting one word already suffices.
Start with exact scalar defects in the triangle relations.
Then examine normalized Hilbert–Schmidt errors in the full unitary groups, including errors outside the scalar subgroup.
An obstruction only for finite quotients or exact scalar defects cannot decide the hyperlinear question.

## The hyperbolic input

The [truncated matrix construction of C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) keeps the four-dimensional polynomial labels and gives girth greater than one hundred.
[R707](../audits/reviews/Yin_R_A0707_v1.md#finding) includes the case with every face retained, which will be used as the bottom group.
In the punctured case the negative logarithm is already attained on a torsion-free hyperbolic diffuse group, all of whose powers have stable finiteness over all fields.
Only the [common presentation in S47](Yin_S_A0047.md#the-mixed-tests-with-new-inputs) is used for all moduli simultaneously.

## The central quotients

The [construction in C756](../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) identifies the inverses of all marked face relations with the same central element \(z\).
All translates of the omitted boundaries are part of an abelian basis, so their common image has infinite order.
The quotient by \(z\) is the torsion-free hyperbolic diffuse group given by retaining every triangle.
The matrix equation is
\[
                        (1-z)I_n=UV,\qquad m<n ,
\]
where \(m\) is the inner width and the coefficients have characteristic \(p\).
An infinite central element has no kernel in the complex difference, while in a finite prime-to-\(p\) quotient that same difference becomes invertible on a complementary central summand.
[R708](../audits/reviews/Yin_R_A0708_v1.md#finding) verifies direct finiteness of the ordinary group rings of all powers over every commutative ring.
When \(l\) is not a power of \(p\) the matrix test fails in characteristic \(p\).
For a nontrivial \(p\)-power it holds in that characteristic, even though a negative logarithm still occurs when \(p\ge3\).

For a hyperbolic bottom group the [bounded cocycle theorem of Neumann and Reeves](../literature/pdf/NR97--arxiv-v1.pdf#page=6) permits an integral section cocycle with uniformly bounded values.
This makes the central character dependence of every fixed matrix a finite Laurent polynomial in bounded operators on a common Hilbert space.
The fiber traces still come from the corresponding twisted regular representations.
For finite central order, detecting a rank outside the permitted lattice requires computing the trace after summing the character contributions.
A cyclic support of a projection may be selected separately when the central order is finite.
For infinite order test whether the fiber trace of a *single* rational projection can vary on sets of positive measure.

## A common word and the product question

[C757](../claims/Yin_C_A0757_v1.md#decision-reviewed-universal-center) keeps one such \(z\) in a single finite presentation and takes \(m/n\) arbitrarily small at every prime.
Every positive-characteristic Sylvester rank on every finite power factors through the quotient setting the central generators equal to one.
The [independent review](../audits/reviews/Yin_R_A0709_v1.md#finding) verifies, in particular, the use of the first rank at five.
It shows that **every** map to a group satisfying \(D\) kills this \(z\).
No product of such maps can detect it.
Thus this particular example cannot be used directly as a subgroup counterexample to product permanence.
For the product test keep different omitted words before identifying them, and avoid a transitive set of omissions that can be replicated inside the same target under a power hypothesis.

A hyperlinear image of the common word would suffice for the negative answer to A0007.
For the different single-point presentation in [C759](../claims/Yin_C_A0759_v1.md#decision-reviewed-single-triangle), the [test on a translation matching in S33](Yin_S_A0033.md#translation-matchings-and-scalar-words) allows the omitted triangle to have any order greater than one.
These are alternative sufficient tests, with no transfer of solutions asserted between the two systems.

## Changing coefficients on the abelian normal subgroup

The [localization in C758](../claims/Yin_C_A0758_v1.md#decision-reviewed-properly-infinite-localization) shows that inverting the translates of a single nonzero polynomial can destroy even scalar direct finiteness.
The same group before localization has stable finiteness with arbitrary stably finite coefficients, and the same working prime already gives a negative logarithm.
[R710](../audits/reviews/Yin_R_A0710_v1.md#finding) checks the matrix units in the skew ring and the separate argument with an elementary abelian normal subgroup after reduction.
Test the inverse condition with the prescribed completion at the prime.
Inverting the difference of the central generator from one in the fraction field does not provide an allowed inverse in that completion.

## Quantitative restrictions on unitary models

For the three systems specified in [C760](../claims/Yin_C_A0760_v1.md#decision-reviewed-unitary-comparison), the normalized group has property \((T)\) while every marked word is killed by all its sofic images.
In the comparison between two tuples with total unmarked error \(\eta\) and normalized Hilbert–Schmidt distance \(h\), a marked trace changes by at most \(C_q(\eta+h^2)\).
This estimate also controls the linearization at an exact solution.
The [independent review](../audits/reviews/Yin_R_A0712_v1.md#finding) checks the finite-level restriction, arbitrary auxiliary tensor factors under the stated permutation action and the distinction between the column and full matrix representations.
For the original geometry the full incidence norm is the [Wenger graph calculation](../audits/literature/CLL14/Yin_U001.md#directions-and-fourier-coefficients).
It does not apply verbatim to the truncated geometry.

On each tower of the polynomial matrix quotients, a separating sequence with bounded internal dimension must have positive distance from every fixed finite level, even allowing changes of basis at vertices.
Investigate rapidly varying phases by the images of integral two-cycles of finite covers.
For exact phases one needs simultaneous control of all periods in those images.
For a general approximate solution the error can be small on many vectors without vanishing exactly on any block, so an integral cycle obstruction still needs a quantitative estimate.

## Separate traces and the order of vanishing

The [layer argument in C761](../claims/Yin_C_A0761_v1.md#a-bounded-central-cocycle-and-the-cost-of-a-vertical-boundary) rules out estimating both ends of a height interval by one common normalized rank on the indicated algebras.
Two arbitrarily close twisted translation families can together generate a rectangular inverse between different free sizes.
[R713](../audits/reviews/Yin_R_A0713_v1.md#central-layers-and-the-adjoint-requirement) also separates the single layer corner, the two-sided height algebra and the nonselfadjoint algebra at infinite order.
The bounded section used here exists on the hyperbolic bottom group.
The central quotient constructed from the free abelian module in C761 has no such section.

The [replacement estimate in C766](../claims/Yin_C_A0766_v1.md#decision-reviewed-central-coefficients) cuts the input using the trace at zero and the output using the varying trace.
Only the vector at the identity is compared across the two algebras.
An expression with zero value on the quotient and the specified invertible quotient pivots is \(O(|\theta|)\) in measure in the precise sense of [the first-order estimate](../claims/Yin_C_A0766_v1.md#the-first-order-estimate).
This gives a graded polynomial injection without a determinant hypothesis.
Under \(\mathrm{EF}_p(Q)\) and the extra idempotence (7), completed zero is equivalent to decay at every order in measure at the trivial character.
The [independent review](../audits/reviews/Yin_R_A0718_v1.md#finding) verifies both conditions on algebraic tensors in the filling test.
In particular, checking the array by itself requires care when the map on tensors has a kernel.

For an actual pivot a zero at the analytic evaluation now implies a zero in the completion under those two hypotheses.
A converse still requires a way of excluding a nonzero expression that vanishes to all orders in measure.
[The one-sided spectral tests](../claims/Yin_C_A0766_v1.md#one-side-of-the-border-suffices) isolate the case where both bordering Grams have spectrum accumulating at zero, under the additional constant rank hypothesis (12).
For A0005 and A0001 compare this required rank constancy with [the central rank question in S36](Yin_S_A0036.md#central-cyclic-kernels-over-a-torsion-free-group).
None of the three hypotheses is supplied by the mere existence of a bounded section.

## A component with property (T)

On 16 December 2026 [C765](../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) separated the connected components of a tip link by determinant in the truncated matrix group.
On a suitable level the negative logarithm persists on a diffuse hyperbolic group with property (T) and on its infinite cyclic central extension, also with property (T).
Both have stable finiteness on every power over every stably finite coefficient ring.
On this same level the finite cyclic quotients have the scalar and matrix distinction from C756.
The [review](../audits/reviews/Yin_R_A0717_v1.md#finding) distinguishes the levels from their free product with additional free generators.

For the full triangle group, some independent classes in the abelianization of the free kernel vanish in every rational augmentation truncation on the inverse images of finite index subgroups of the label image.
With the residue field and the same finite levels one can detect every finite sublist at sufficiently high precision.
Consequently the finite label maps followed only by rational augmentation truncations cannot justify scalar extension in [the filling test](../claims/Yin_C_A0766_v1.md#when-the-coefficient-extension-is-injective).
Test the actual order of these classes in the integral abelianizations before using a characteristic-\(p\) separation to infer anything in characteristic zero.

## A test of finite quotients on the full level

The [finite extension in C767 v2](../claims/Yin_C_A0767_v2.md#decision-reviewed-coordinate-module) realizes a full component group as the kernel of the projection of two families of finite \(p\)-groups with specified common subgroups onto one copy.
The representation in eight noncommuting variables detects the indicated free products inside either family separately.
It kills explicit infinite-order elements on the level, one from adjacent copies and one from a direction missing from the line system.
For odd characteristic even the family of all the indicated direction-preserving changes of three coordinates misses the same power from the adjacent copies.

[R719](../audits/reviews/Yin_R_A0719_v1.md#the-failure-in-degree-four) disproved the auxiliary vanishing of the fourth augmentation power used in the original calculation.
The [new calculation](../claims/Yin_C_A0767_v2.md#propagation-to-the-truncation-degree) uses the action from that counterexample to test all degrees through 50, then an involution for the last degree.
[R720](../audits/reviews/Yin_R_A0720_v1.md#finding) checks this replacement and the two common kernel elements.
Increasing only the precision or varying those three coordinates cannot provide separation.
Reconsider finite quotients by this method only with maps detecting the specified power in the adjacent copies.
This obstruction concerns the given families of maps of the full group.
It does not exclude other finite quotients or approximate unitary representations.

## Decision conditions

1. **Evaluation faithfulness, trivial-character vanishing order, and tensor fillings for [A0008](../tasks/Yin_T_A0008_v2.md#completion-criteria) Branch (2):**
   On the un-enlarged base and property-\((T)\) level groups of [C753](../claims/Yin_C_A0753_v1.md#statement), [C754](../claims/Yin_C_A0754_v1.md#statement), [C755](../claims/Yin_C_A0755_v1.md#statement), and [C765](../claims/Yin_C_A0765_v1.md#statement), both \(\mathcal P<0\) and \(\mathrm{SF}_+^\infty\) hold prior to the retracting extension \(W\), while saturated mod-\(p\) minors are excluded by [C761](../claims/Yin_C_A0761_v1.md#a-saturated-minor-is-impossible) and pure localization fails direct finiteness by [C758](../claims/Yin_C_A0758_v1.md#statement).
   Test the original-extension inverse condition, the algebraic tensor filling comparison [C766 (17)](../claims/Yin_C_A0766_v1.md#the-coefficient-of-the-central-difference-from-a-filling), and exclusion of nonzero expressions vanishing to all orders in measure near \(\theta=0\), keeping rational versus residue-field kernel homology separated as in [C765](../claims/Yin_C_A0765_v1.md#conclusions).
   Establishing \(\mathrm{EF}^\infty\) on any of these negative-determinant bases refutes \(\mathrm{EF}^\infty\Longrightarrow D\) and completes Branch (2) of A0008.
2. **Hyperlinear image versus all-dimension unitary exclusion for [A0007](../tasks/Yin_T_A0007_v4.md#completion-criteria):**
   A negative logarithm in any hyperlinear image of the punctured hyperbolic or central-extension presentations in [C755](../claims/Yin_C_A0755_v1.md#statement), [C756](../claims/Yin_C_A0756_v1.md#statement), [C757](../claims/Yin_C_A0757_v1.md#statement), or the property-\((T)\) determinant level of [C765](../claims/Yin_C_A0765_v1.md#statement) suffices to resolve A0007 negatively.
   In the opposite direction, finite-quotient maps must first detect the adjacent-copy infinite-order elements missed by [C767 v2](../claims/Yin_C_A0767_v2.md#statement), and excluding hyperlinearity requires upgrading the quadratic trace stability of [C760](../claims/Yin_C_A0760_v1.md#statement) and the \(1/\sqrt8\) link-spectral gap of [C765](../claims/Yin_C_A0765_v1.md#the-hilbert-space-estimate) to arbitrary non-exact unitary Hilbert–Schmidt errors across unbounded dimensions.
3. **Split omitted-word quotients for [A0008](../tasks/Yin_T_A0008_v2.md#completion-criteria) Branch (1) and fixed-template complexity for [A0006](../tasks/Yin_T_A0006_v2.md#contract):**
   To test direct-product permanence \(D(Q_1)\wedge D(Q_2)\stackrel{?}{\Longrightarrow}D(Q_1\times Q_2)\) without hitting the common-central-element kill of [C757](../claims/Yin_C_A0757_v1.md#statement), quotient out complementary subsets of omitted words before central identification and verify \(D(Q_1)\) and \(D(Q_2)\) directly rather than from stable finiteness alone.
   For A0006, separate growing-complexity sharp spectral bounds ([C762](../claims/Yin_C_A0762_v1.md#statement)) from fixed-template unbounded loss or a single \(\mathcal P=-\infty\) integral matrix.
