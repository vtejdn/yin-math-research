---
author: Yin
---
# Central-extension cocycle permanence over sofic quotients and the hyperlinear or linear-sofic boundary

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Determine whether Lück's determinant bound \(D(G)\) holds or fails on explicit hyperlinear nonsofic central extensions with finite or locally finite abelian center over residually finite or sofic quotients—in particular C467 and Burton–Juschenko's \(S\)-arithmetic and rational Jacobi quotients (BJ26)—and locate \(D(G)\) along the hyperlinear, linearly sofic, and weakly sofic hierarchy. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Pair with S41 on the C751 single-projection-graph and single-shear height criterion for the dyadic hyperlinear nonsofic group C467 (with coloring-transfer subroute S43 paused after C700, C702, and C719). |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0018](Yin_S_A0018.md#route) | Separated from S_A0018 so that central-extension Haar-Galois cocycle permanence over residually finite or sofic quotients (including the hyperlinear non-sofic group BJ26 and Deligne central extensions) and intermediate linear or weak soficity interpolation are managed independently of positive-characteristic modular-defect base groups and non-co-hyperlinear IRS derandomization. |

## Current question and mechanism

Does a central extension by a locally finite abelian group preserve the integral determinant bound over a residually finite quotient?
The [group \(P\) of C467](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension) is hyperlinear and nonsofic and has such a quotient.
It is also a split extension of a locally embeddable Kazhdan group by a free group of rank two.
The determinant bound holds on the Kazhdan subgroup.
Either permanence result would yield an explicit second witness to failure of the original converse in A0007.

## Verified inputs and current obstructions

The group in C467 combines the algebra of [Bur26](../literature/pdf/Bur26.pdf#page=2) with the action criterion of [BJ26/Yin_U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001).
Burton and Juschenko also study quotients of the \((1,3,3,1)\)-block groups over \(\mathbb Z[1/\ell]\) for primes \(\ell\) and the rational Jacobi groups of symplectic rank at least five.
Finite central extensions of \(\operatorname{SL}_n(\mathbb Z)\) for \(n\ge2\) are residually finite.
For \(n\ge3\) this uses the integral homology comparison in [CF26, Proposition 4.1](../audits/literature/CF26/Yin_U001.md#which-twists-and-which-covers) and perfectness.
For \(n=2\) the preimage of a finite-index free subgroup is a direct product with the finite kernel.
The [full average over conjugate monomial models](../claims/Yin_C_A0467_v1.md#what-the-full-average-does-to-the-trace) cannot converge to the regular trace of a nonsofic group.
A selected family can have the correct trace while a fixed lifted matrix has normalized logarithms tending to negative infinity.
These model logarithms give no violation on the limiting group.

## Next discriminating steps and decision conditions

By [C470](../claims/Yin_C_A0470_v1.md#decision-reviewed-central-projection) the single central projection \(p=(1-j)/2\) for the dyadic involution \(j\) suffices.
Use the normalized trace on this summand in every matrix size.
The [finite-ball formula in C481](../claims/Yin_C_A0481_v1.md#decision-reviewed-finite-ball-test) reduces the sign test to positive regularized compressions over the Kazhdan subgroup.
It suffices to control the difference of the two edge terms and three copies of the vertex term, allowing the stated multiple of the pencil nullity.
For injective inputs the logarithmic difference decreases to the desired value.
For general inputs keep the kernel term, since finite compressions can all be injective even when the limit is singular.
Test whether an arithmetic inequality on the shared images over the subgroup survives this subtraction.
The [finite-cover obstruction](../claims/Yin_C_A0470_v1.md#selection-on-finite-covers) rules out selecting whole coefficients by the indicated translations even for one invertible input.
A different averaging argument must control cancellation inside a coefficient and the kernel contribution separately.
If a negative witness appears, distinguish a finite negative value from a divergence in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Keep the comparison with linear and weak soficity secondary until it furnishes an estimate on this summand.

## Scope after the determinant converse

The [decision on A0007 v1](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails) completes the original converse objective by [C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation).
The nonsofic quotient was selected from finite presentations.
The proof does not identify it with the particular central extension studied here.
The [upgraded contract](../tasks/Yin_T_A0007_v4.md#contract) retains this route to test \(D(G)\) directly on explicit hyperlinear nonsofic extensions.

On 15 December 2026 the [incidence quotient test](Yin_S_A0033.md#current-question-or-precise-target) led to a constraint on maps into these examples.
The [factorization in C643](../claims/Yin_C_A0643_v1.md#decision-reviewed-central-lift) concerns maps from a group with zero rational second cohomology.
For those sources the map to a central quotient of a group satisfying the bound already factors through a group satisfying it.
The [common line calculation](../claims/Yin_C_A0644_v1.md#decision-reviewed-common-lines) applies to both rational covers and the group of C467.
A direct calculation on the target would have to see a relation outside this class of source maps or give a positive estimate.
In the unreviewed [rational-kernel and twisted three-column draft](../drafts/Yin_D_A0098.md#a-finitely-presented-example), vanishing rational second cohomology forces every map into a hypercentral quotient of a sofic group to factor through a sofic group while [no nontrivial central character average](../drafts/Yin_D_A0098.md#which-central-character-averages-can-satisfy-the-bound) weakens the single-copy determinant question on the dyadic base.

## Heights on the normal subgroup

On 15 December 2026 the [height problem](Yin_S_A0041.md#current-question) gave a test of the subtraction in [the earlier finite-ball formula](../claims/Yin_C_A0481_v1.md#statement).
The two generators must preserve one choice of heights on the same subspaces.
The [comparison on the tree](../claims/Yin_C_A0677_v1.md#the-comparison-on-the-tree) uses conditional increments at a single site.
The [second logarithmic estimate](../claims/Yin_C_A0677_v1.md#the-two-conditional-bounds) retains the dimension of the kernel of the full operator.
The subgroup to which the heights apply is the complete kernel of the free quotient, including the dyadic central torsion.

Separate the shear and linear parts of the action in finite models.
A common invariant height on the actual subspaces would give a positive answer for this particular extension.
Approximation of each generator using its own sequence of models would leave the simultaneous invariance condition unresolved.

## What can be made invariant at the prime two

The [greatest extension of a rank in C679](../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) gives an exact way of passing from the kernel to the free extension.
It is enough to start with ranks on the kernel fixed by both automorphisms.
The [independent review](../audits/reviews/Yin_R_A0630_v1.md#finding) includes the regular trace limit, the passage to a negative central summand and preservation of the change of precision.
The proof minimizes a difference of vertex and edge dimensions, allowing observations with auxiliary columns.
The [comparison of the two sets of observations](../claims/Yin_C_A0679_v1.md#a-finite-comparison-of-two-lattices-of-observations) does not require the ranks to come from linear representations.

For the specified dyadic group, on 15 December 2026 [C681](../claims/Yin_C_A0681_v1.md#decision-reviewed-dyadic-evaluation) gave a **simultaneously** invariant family on the kernel.
On a central double cover a positive combination of the logarithms of modular image sizes, including all lower precisions, increases after normalization.
The comparison between two consecutive widths of the finite central quotient then suffices for both generators.
The [review](../audits/reviews/Yin_R_A0632_v1.md#finding) includes the extra choice of negative summand on one copy and the full rings on every direct power.
Consequently the group and all its finite direct powers satisfy evaluation faithfulness at two and stable finiteness over the field of two elements.
Any failure of the real logarithmic bound on these powers has to coexist with these conclusions.

The argument controls the limits of the ranks, with no bound on the sum of all deficits after extension.
The [two-by-two example after the averaging step](../claims/Yin_C_A0681_v1.md#one-choice-for-all-levels) shows why the same monotonicity cannot be assumed for other residue characteristics or for ordinary entropy.
Test quantities on intermediate covers that retain the real logarithmic costs.
At one fixed scale, check their changes under both actions on the very same finite list of coefficient matrices.
Three working drafts test candidate observables on the negative central summand before review: [discrete binary Shannon entropies and rational-subspace heights with radius-independent edge differences](../drafts/Yin_D_A0101.md#a-bounded-comparison-at-each-edge) (including an unreviewed proof for cyclic extensions \(\Gamma\rtimes\mathbb Z\)), [lattice-Gaussian congruence-kernel masses](../drafts/Yin_D_A0111.md#a-determinant-criterion-using-just-congruence-kernels) (monotone on double covers at modulus two but losing single-step monotonicity [at modulus four](../drafts/Yin_D_A0111.md#what-changes-at-the-next-modulus)), and [LEF tensor-twist semigroup means together with alternating central-cover oscillation tests](../drafts/Yin_D_A0109.md#a-necessary-oscillation-on-central-covers).

## Comparing several actions via the same finite quotient

On 15 December 2026 [C685](../claims/Yin_C_A0685_v1.md#decision-reviewed-weighted-covers) extended the cover argument to an arbitrary prime \(p\).
A fixed positive combination of the logarithms of image sizes up to a given precision increases under any finite cover whose kernel has order a power of \(p\).
It suffices for the actions to agree with automorphisms of a common finite quotient after such a projection of the local model.
Taking tuples of the transformed labels yields the comparison on one group even though only the images in the quotient were known to agree.
The [independent review](../audits/reviews/Yin_R_A0636_v1.md#finding) includes the iteration for a finite series of free quotients, finite powers and the extra sofic direct factor.

For the coordinate construction with evaluation at \(p\) this gives a single family of ranks on the kernel fixed by every action of the specified matrices preserving the subgroup of relations.
It is enough to project out the entire finite central subgroup to check equivariance.
An important distinction for the real logarithm is that this procedure supplies the ranks at one prime.
It gives no sign for matrices whose reductions at that prime keep full rank.
Try to compare the same models by the heights or entropies of the integral row spaces.
In such a comparison each loss from moving to an intermediate cover must be summed before passing to the limit.

## A central involution with the determinant bound

The [simultaneous tests in S43](Yin_S_A0043.md#the-central-line) give a finitely presented hyperlinear group with the bound on all finite powers whose central involution dies in every sofic quotient.
In particular they give a positive example for the question above with locally finite abelian kernel and residually finite quotient.
The [calculation for one plus the involution](../claims/Yin_C_A0696_v1.md#scope) also shows that the finite images giving the desired moments can have unbounded logarithmic loss on a fixed matrix.
For this reason the direct comparison on the original dyadic examples and the transfer from the new group must be tested separately.
The branch in S43 owns the latter test and the change to a torsion-free group.

## Detecting the two original involutions

The [finite relations in S43](Yin_S_A0043.md#integral-ranks-and-a-limit-on-transfer) rule out using the newly constructed groups as exact targets for either of the two original dyadic involutions.
[C708](../claims/Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel) also handles vanishing column errors for the block group, even after the indicated operations on the coefficient groups.
This leaves the question whether the extension by a free group can be treated by comparing labels of its normalizers.
The obstruction concerns the maps into these specific groups.
It gives no sign for the logarithmic determinants on either dyadic group.

## The free quotient of the dyadic example

In [C719](../claims/Yin_C_A0719_v1.md#decision-reviewed-free-extensions), the property (T) kernel of the semidirect product in C467 places the corresponding labels in vertex groups on most columns.
The free quotient permits changing the labels of its generators separately.
One can implement the two required equivariances on each double coset of the edge subgroups by a conjugation on their intersection.
For C697, first remove the amenable loops and then compress to the two module directions used at the remaining shear.
This proves the exclusion even for general approximations with the stated family of coefficient groups.

The [independent review](../audits/reviews/Yin_R_A0670_v1.md#finding) checks the finite normalizer tests and the application to the distinguished central involution.
Thus these particular groups with positive determinant tests cannot detect the original involution even by allowing errors on a vanishing fraction of labelled columns.
The comparison of heights under the two shears remains a separate possible way to prove the sign on the original group.

## A test on a single graph over the dyadic kernel

For \(P=\Gamma\rtimes F_2\) in C467 write \(\Delta\) for the dilation and \(Y\) for the other given automorphism.
The [criterion in C751 (3a)](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) gives failure of \(D(P)\) exactly when there is a graph \(X\) of an orthogonal projection over the rational regular closure such that
\[
             \sup_{h:\,\Delta h=h} \big(h(YX)-h(X)\big)<0
\]
over all invariant heights for that dilation.
The same graph has to work throughout this compact family.
A test only on the particular heights from finite models is necessary for failure and may miss other invariant heights.

The [three-action comparison](../claims/Yin_C_A0751_v1.md#three-actions-with-simultaneous-finite-models-for-every-pair) gives two hyperlinear nonsofic subgroups of \(P\) in which any two of the three designated free generators together with \(\Gamma\) generate a sofic group.
The sign question for one of the triples is equivalent to that for \(P\).
For the other it suffices to compare one shear with the whole class of heights invariant under the two linear actions.
The [review](../audits/reviews/Yin_R_A0702_v1.md#finding) distinguishes the two directions of implication and the [limitation of congruence data](Yin_S_A0041.md#positive-height-outside-the-finite-precision-terms).
A useful next test is a single subspace involving both of the coordinates on which the dilation acts differently.
