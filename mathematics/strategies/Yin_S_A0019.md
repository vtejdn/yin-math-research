---
author: Yin
---
# Effective Pi-0-1 compactness, determinant versus sofic radicals, and Turing-complexity separation

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Compare the recursion-theoretic complexity of the determinant marked-group locus \(\mathcal G_{\mathrm{det}}(F_d)\) against the sofic marked-group locus \(\mathcal G_{\mathrm{sof}}(F_d)\) via effective \(\Pi^0_1\) compactness and the enumerability of quotient radicals on finitely presented groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | The sofic and determinant radicals differ on finite presentations by C495. Revisit this proof if a specific objection affects the separation. |

## Current question and mechanism

For a finite set \(R\) of relations in a free group consider the intersection of kernels of maps killing \(R\) into groups satisfying the determinant bound.
Compare it with the corresponding intersection for maps into sofic groups.
The [finite tests and radical comparison](../claims/Yin_C_A0466_v1.md#decision-reviewed-finite-tests) establish that the former relation on pairs of relator lists and words is computably enumerable.
Equality of the two intersections on every finite presentation is equivalent to the implication in A0007.

## Verified inputs and current obstructions

The [layered models of L101](../ledger/Yin_L_A0101_v1.md#why-this-leaves-soundness-open) realize the direction from a finite witness to permutation approximations detecting the word.
The action on the set of whole orbits is still uncontrolled for arbitrary approximations.
The converse needed for the radical comparison remains unproved.

The [second equivalence in C466](../claims/Yin_C_A0466_v1.md#statement) asks for a computable bound on the sizes of approximate permutation models for all marked groups satisfying the determinant bound.
It would suffice to disprove such a bound even just for marked finite groups.
Large exact quotients do not give this obstruction without control of approximate models.
If the converse fails there is already a counterexample of low word problem degree.
This last restriction does not produce one.

## Alternative tests on Nielsen groups

The [Nielsen construction of C483](../claims/Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) changes the test.
It supplies one quotient satisfying the determinant bound at every rank, with a coordinate image \(K\) and central quotient \(K/Z(K)\) that admit no local embeddings into finite groups.
At every rank \(m\ge46\) the corresponding finitely generated subgroup is Kazhdan.
This construction is existential, and failure of local finite embeddings alone does not disprove soficity.
Investigate soficity by comparing components for two commuting coordinate groups and their diagonal in the same expanding model.
Use the averaged variance bound in C483 to control changes of scale, and distinguish bounded from growing intersections of the two coordinate components.
The [centralizer theorem of Alekseev and Thom](../literature/pdf/AT26.pdf#page=2) gives an obstruction if a coordinate acquires a sofic representation with ergodic centralizer.
A converse for arbitrary invariant random subgroups is unnecessary for this test.

The [coloring argument in C484](../claims/Yin_C_A0484_v1.md#decision-reviewed-bounded-colors) excludes bounded intersections when diagonal sizes are controlled.
The [density estimate of C486](../claims/Yin_C_A0486_v1.md#decision-reviewed-intersection-density) forces intersections larger than any fixed cutoff for a proportion at least \(1/4-\epsilon\) of the ordered coordinate pairs at a typical vertex, in the successive limits there.
The [common kernel calculation in C487](../claims/Yin_C_A0487_v1.md#decision-reviewed-coordinate-kernels) applies also to finite-index subgroups after passing to the appropriate central quotients.
This does not identify the stabilizers of components in approximate actions.
Test how much of a complementary group survives on the set of coordinate components, keeping track of the stabilizers as well as of the cardinalities.

In a [minimal detecting sofic quotient](../claims/Yin_C_A0490_v1.md#decision-reviewed-component-actions), the unused coordinate groups act asymptotically freely on these component sets when one chooses at most one label per index.
Every fixed nonidentity element of the complementary Nielsen group moves a proportion bounded away from zero.
For disjoint coordinate blocks the relative intersection tends to zero, which is compatible with the growth of the absolute intersection.
The [abelian example and the support obstruction of L105](../ledger/Yin_L_A0105_v1.md#orbit-sizes-after-quotienting-by-additional-coordinates) show the limits of counting and of a proposed passage to an infinite-index subgroup.
Test whether rigidity of the non-LEF coefficients can exclude the intermediate sizes.

## Separation by finite coloring models

The [finite presentations in C492](../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) turn every exact finite coloring model into detection in a sofic quotient, and detection into approximations with arbitrarily small error.
The [order comparison in L106](../ledger/Yin_L_A0106_v1.md#what-this-excludes) shows why the selected pattern distribution need not be determined by the regular trace alone.
The [finite groupoid argument in C493](../claims/Yin_C_A0493_v1.md#decision-reviewed-row-separation) recovers point stabilizers, using the spectral gap to separate distinct rows.
The [binary function construction in C494](../claims/Yin_C_A0494_v1.md#decision-reviewed-binary-table) supplies the rows for the tests with one forbidden loop.
This bypasses the proposed bound on the number of displacements.

The [halting reduction and effective closedness in C495](../claims/Yin_C_A0495_v1.md#decision-reviewed-determinant-separation) show that the sofic radical cannot be computably enumerable.
The regular determinant inequalities can be imposed even on all finite powers while keeping the corresponding radical computably enumerable.
The [first independent review](../audits/reviews/Yin_R_A0437_v1.md#finding) and [the separate adversarial check](../audits/reviews/Yin_R_A0440_v1.md#finding) support the [completed decision](../tasks/Yin_T_A0007_v1.md#decision-determinant-converse-fails).
The scope of the nonhalting threshold used here is recorded in the [BCV24 source inspection](../audits/literature/BCV24/Yin_U001.md#bcv24-u001).
The questions above about specific Nielsen groups remain separate from this conclusion.
