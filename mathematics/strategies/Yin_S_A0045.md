---
author: Yin
---

# Lattice bounds for functions and subspaces on an abelian subgroup

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Pass integrality from vertices to graphs with the subgroup comparison at the edges. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Recover actual rational functions from operations on graphs. Compare the rank closure and the division closure, including the effect of replacing the group by a free amalgam. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Test the equality of the two coefficient filtrations at abelian edge groups to obtain projective induction and the sharp rank lattice. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Identify the part of the proof requiring a sign and the cost of the same polynomial test under individual determinant class. |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Look for a nonrational intersection in a hyperlinear example as an obstruction to the integral determinant bound. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Derive the restrictions from the bound on one specified group without using its square. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0041](Yin_S_A0041.md#route) |
| disposition | active |
| priority | With all abelian subgroups (C724) and amenable quotients modulo S(G) (C728) settled under single-group D(G), restrict active tests strictly to nonabelian locally virtually abelian subgroups inside S(G) via directed-union rank continuity. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [S44](Yin_S_A0044.md#concentration-and-the-cost-of-the-last-row) | On 15 December 2026 the singular directions for a rectangular array of monomials suggested an integer polynomial of very small logarithmic integral. S44 keeps the question under individual determinant class. |
| feedback | [S2](Yin_S_A0002.md#separation-before-restoring-the-scaling) | Testing the actual subgroup intersection in the ambient closure can matter even for an edge not separated by finite quotients. |
| feedback | [S13](Yin_S_A0013.md#divergence-from-a-nonconstant-cyclic-trace) | Vanishing at infinite-order elements is a separate issue from equality with a field of rational functions. |

## What a single determinant bound gives

Let \(D(G)\) denote nonnegativity of the omitted-zero logarithm on all square integral group matrices.
The [height inequality](../claims/Yin_C_A0676_v1.md#statement) bounds the loss of applying any integral matrix to \(d\) copies of one rational regular graph by \(d\) times its height.
Use the first \(d-1\) rows for a recurrence.
The last row can have as many terms and as large coefficients as needed.
For a function \(f\) on a torsion-free abelian subgroup \(A\), the determinant on the graph measures the logarithm of a polynomial in \(f\).
Its coefficients are Laurent polynomials on \(A\).

The [volume argument of C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions) localizes on subsets where \(f\) takes values in a prescribed small disk.
One can put a small weight on the excess of each open neighborhood over the compact set inside it.
The volume gain is exponential in \(d\) per coordinate, with any desired rate on a transcendental graph.
The frequency box can grow quadratically in \(d\) in each of finitely many directions.
Its dimension is then only polynomial in \(d\), so the loss from passing to the Euclidean norm is affordable.
For algebraic irrational functions use the same argument with linear polynomials in \(f\) and local exponential approximation of an algebraic branch.

Thus for every conjugation-stable subfield \(K\) of the algebraic numbers the actual regular closure over \(K\) intersects the affiliated operators on \(A\) in exactly \(\operatorname{Frac}(KA)\).
For complex coefficients that proof used \(D(G*_{A}G)\) to transport the support of a graph when changing coefficients.
[R661](../audits/reviews/Yin_R_A0661_v1.md#finding) also verifies the comparison for rank limits under the stated extra conditions on a countable amalgam.

<a id="next-tests"></a>
## Arbitrary torsion under one determinant bound

On 16 December 2026 the following arguments gave the comparison for **every** abelian subgroup \(A\le G\) under \(D(G)\).
They do not require the sign on a free product or on an amalgam of copies of \(G\).

* The [single-group trace estimate](../claims/Yin_C_A0711_v1.md#decision-reviewed-single-group-traces) proves Haar spectral distribution of an integral Haar unitary against each projection in the complex rank closure commuting with it, with the corresponding normalization.
  The weight is obtained by a volume comparison at all archimedean places and the specialization controls every algebraic Laurent polynomial at once.
  The [invariant approximation argument](../claims/Yin_C_A0712_v1.md#decision-reviewed-measurable-lines) gives rationality of the entire measurable line even when only a nonzero part of that line lies over the rank closure with algebraic coefficients.
* With \(J=M_A'\cap M_G\) put \(Z=Z(J)\).
  The largest optimizing projection for each input over \(M_A\) has entries in \(Z\), by [the argument with integral conjugacy sums](../claims/Yin_C_A0713_v1.md#the-optimizing-projection).
  Under the two torsion conditions of C713, a single torsion-free abelian group of frequencies works for all levels of that center.
  The [finite parameter comparison](../claims/Yin_C_A0714_v1.md#decision-reviewed-scalar-parameters) and [C715](../claims/Yin_C_A0715_v1.md#decision-reviewed-complex-filtrations) give a field of invariant rational functions for the intersection with that center.
  This stronger field conclusion uses the torsion conditions.
* When there may be arbitrarily small idempotents, [C717](../claims/Yin_C_A0717_v1.md#decision-reviewed-invariant-approximation) first approximates an element by one determined by a fixed coefficient field.
  In the orbit of the element, take the inner product of two formal vectors to be the trace of the projection where the two values coincide.
  After taking the invariant element of least norm in the closed convex hull, select a value with mass above a common threshold.
  This operation on finite partitions converges in rank.
* On a finite list of frequencies and conjugacy sums, [C718](../claims/Yin_C_A0718_v1.md#decision-reviewed-finite-components) splits the algebra into finitely many invariant Laurent algebras with finite-order translations.
  Take a finite quotient of the finitely generated group of conjugacy labels that detects its torsion and use all the irreducible characters with twists by characters of its torsion-free abelian quotient.
  Extending the set of compatible character labels to whole orbits is useful for describing the invariant polynomials.
  Only the original multiplicities determine the weights of these components.
  Restricting the field in the last row of the recurrence costs a constant independent of the degree.
* The original plan for torsion-free \(A\) was to rule out nonrational algebraic elements by looking for a nontrivial radical of a monomial on one torus cover, using the [root restriction of C711](../claims/Yin_C_A0711_v1.md#abelian-subgroups-and-roots).
  That would require control of field embeddings on a measurable selection and would not treat arbitrary torsion in \(A\).
  Instead [C721](../claims/Yin_C_A0721_v1.md#decision-reviewed-root-weights) uses the exponential of a multiplication matrix in an algebraic extension.
  Each root is an eigenvalue of the companion matrix.
  The trace of its polynomial on each frequency space calculates the leading term of the volume.
  This forces **equal conditional weights** on the roots of an irreducible equation.
* For a rational rank limit, [C722](../claims/Yin_C_A0722_v1.md#decision-reviewed-large-kernel) uses one approximation in the tracial \(2\)-norm to get a polynomial equation on a projection of arbitrarily large trace near one.
  The kernel of the first rows of the recurrence has dimension one, and on it the last row can be tested even if its own kernel is large.
  Fix this polynomial before choosing the separation tolerance for its distinct roots.
  In [C723](../claims/Yin_C_A0723_v1.md#decision-reviewed-second-approximation) a second approximation at that tolerance recovers a rational value in rank distance.
  On any part where the conditional weight of one root exceeds one half its factor has degree one.
* In [C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion) the finitely generated virtually abelian groups used for these approximations increase.
  The earlier commuting coefficients are integral over the center of the next group ring.
  Hence the root comparison applies even though the two commutative algebras need not be nested.
  The subgroup \(L\) generated by the Fourier supports of the center \(Z\) is locally virtually abelian.
  Passing through the amenable union gives \(E_G\cap U_Z=E_L\cap U_Z\), and comparing maximizers through \(L\) gives equality of the complex filtrations at \(A\).

The independent reviews cover the [trace](../audits/reviews/Yin_R_A0662_v1.md#finding), [lines](../audits/reviews/Yin_R_A0663_v1.md#finding), [center](../audits/reviews/Yin_R_A0664_v1.md#finding), [fixed parameters](../audits/reviews/Yin_R_A0665_v1.md#finding), [torsion-free hypotheses](../audits/reviews/Yin_R_A0666_v1.md#finding), [invariant approximation](../audits/reviews/Yin_R_A0668_v1.md#finding), [finite components](../audits/reviews/Yin_R_A0669_v1.md#finding), [conditional weights](../audits/reviews/Yin_R_A0672_v1.md#finding), [large kernel](../audits/reviews/Yin_R_A0673_v1.md#finding), [second approximation](../audits/reviews/Yin_R_A0674_v1.md#finding) and [full comparison](../audits/reviews/Yin_R_A0675_v1.md#finding) at their respective scopes.

## The remaining subgroup question

For an abelian subgroup the comparison is now available under either of two hypotheses.
[C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion) uses the sign on the original group.
The [interval comparison](Yin_S_A0044.md#descent-without-the-extra-interval-hypothesis) uses just individual determinant class but on all groups.
In a fixed ambient group with the sign, the following reduction applies even at many nonabelian subgroups.

Let \(S(G)\) be the intersection of the kernels of all maps from \(G\) to sofic groups.
For \(D(G)\) and an amenable subgroup \(H\), [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel) proves that the comparison at \(H\le G\) is equivalent to that at \(H\cap S(G)\le G\).
It suffices for the image of \(H\) in \(G/S(G)\) to be amenable.
In particular a virtually abelian intersection gives the answer at once.
All these positive conclusions hold for every conjugation-stable coefficient field by [C725](../claims/Yin_C_A0725_v1.md#decision-reviewed-changes-of-field).
The argument uses no bound on a direct power or a free extension.
An unreviewed [direct Følner-window calculation in amenable quotients](../drafts/Yin_D_A0132.md#comparing-the-filtrations-on-finite-sets) also extracts [a finite-coset linear relation over the kernel subgroup](../drafts/Yin_D_A0132.md#a-relation-on-finitely-many-cosets) without determinant or torsion hypotheses when the subgroup intersection is already a field.

The [joint trace calculation of C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) allows extra integral matrices in the same model, with the original labels retained.
In [C727](../claims/Yin_C_A0727_v1.md#decision-reviewed-common-supremum), take the supremum of the intersection objective over all joint models before selecting near maximizers.
At a differentiability parameter, joins and meets show that any two near maximizers in the same model are close in rank.
The enlarged model includes permutations matching positions in the finite sets for the amenable quotient.
After passing to the joint limit, conjugation by these permutations fixes the input and preserves near optimality.
The resulting rank estimates on finite models recover the comparison by blocks.
The independent checks cover [the rank convergence](../audits/reviews/Yin_R_A0677_v1.md#finding), [the common supremum](../audits/reviews/Yin_R_A0678_v1.md#finding) and [the reduction](../audits/reviews/Yin_R_A0679_v1.md#finding).

For approximate invariance under a full group one can alternatively use [C729](../claims/Yin_C_A0729_v1.md#decision-reviewed-minimax).
Integrating the minimum of a submodular cost over its dimension parameter supplies invariant minimizers by completeness, without discreteness of dimensions or an amenability hypothesis.
The [independent review](../audits/reviews/Yin_R_A0680_v1.md#finding) checks the simultaneous quantifier in this assertion.
The application to an abelian subgroup puts a nearby projection in the center of the relative commutant when its rank displacement under all the indicated orbit sums is small.
At a nonabelian subgroup the remaining difficulty is to get control inside the subgroup algebra itself.

## Decision conditions

Test a nonabelian amenable subgroup inside \(S(G)\), first when every finite subset lies in a virtually abelian subgroup.
The [directed union argument](../claims/Yin_C_A0734_v1.md#decision-reviewed-directed-unions) uses rank continuity on amalgams over the smaller subgroups.
Test whether that continuity follows from \(D(G)\) alone on these particular models.
An explicit failure at a virtually abelian subgroup of a hyperlinear group would disprove the proposed implication in A0007.
For A0006 a failure of directed permanence even with agreement at each stage produces a single divergent integral logarithm.
For A0003, recovering these expected supports alone leaves the kernel projections on the original group to be recovered.
