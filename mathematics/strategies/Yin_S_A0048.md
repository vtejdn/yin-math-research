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
| priority | Keep one omitted word in a hyperlinear image. Compare the three possible orders of its central image and the effect on regular rank and evaluation. |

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

## Decision conditions

A negative logarithm in a hyperlinear image is sufficient for A0007, including a construction through a larger hyperlinear group if the comparison is carried out there.
On the original groups either find a deficient integral lift or compare **both** rational zero relations after proving the inverse condition.
To attack products of groups satisfying the bound, quotient out different subsets of the omitted words and test the hypotheses separately on both images.
Do not infer the bound on either image from stable finiteness alone.
For A0006 a changing family of matrices with finite negative logarithms needs control of the matrix size, coefficient norm and template, or a mechanism producing one divergent integral matrix.
