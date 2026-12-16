---
author: Yin
---

# Direct products and recursive presentations for the determinant and rank conditions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Test the lower bound of zero on mixed direct products of groups satisfying it on all their own finite direct powers. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Retain integral complex ranks across mixed direct products of finitely presented torsion-free nonsofic groups. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Upgrade recursively presentable torsion-free nonsofic witnesses (which embed into the universal group $V_*$) to explicit two-generator finite presentations with polynomial-time word algorithms. |

## Route

| Field | Value |
| --- | --- |
| disposition | completed |
| priority | none (completed finitely presented two-generator torsion-free nonsofic separation with simultaneous mixed-product $D^\infty$ and integer complex ranks via C590; general direct-product permanence continues in Yin_S_A0037) |

## Mechanism

The [diagonal presentation C559](../claims/Yin_C_A0559_v1.md#statement) of [Yin_S_A0029](Yin_S_A0029.md#mechanism) produced a word surviving in a torsion-free quotient with both all-power bounds and killed by every sofic quotient, without supplying a recursive or finite presentation of that surviving quotient itself.
Intersecting the marked kernels of all solutions to the effectively closed determinant and rank tests yields an enumerable kernel by compactness whenever finite subproducts preserve the tests, whereas any binary-product failure already appears on a pair of marked groups satisfying the tests separately (without being ruled out merely by embedding into the [universal finitely presented group of C561](../claims/Yin_C_A0561_v1.md#the-two-universal-groups)).

## A family with a common word algorithm

In [C575](../claims/Yin_C_A0575_v1.md#statement), intersecting solution kernels produces a recursively presented witness under binary-product permanence and otherwise isolates a Cantor set of pairwise incompatible markings on that specific presentation.
Bypassing existential quotient selection, the [modified presentations of C576](../claims/Yin_C_A0576_v1.md#the-group-and-its-marking) replace exact group-level coloring equations by order inequalities on finite components: halting indices admit whole-group finite permutation approximations ([C577](../claims/Yin_C_A0577_v1.md#the-permutation-model)), mixed-product integral complex ranks follow from the incidence-filtration calculation ([C578](../claims/Yin_C_A0578_v1.md#filtrations-at-the-new-incidences)), and sparse padded markings yield a uniform polynomial-time word algorithm ([C579](../claims/Yin_C_A0579_v1.md#the-sparse-marking)).
Applying simultaneous diagonal selection in [C580](../claims/Yin_C_A0580_v1.md#testing-a-family-simultaneously) enforces both all-power determinant bounds and mixed-product integral ranks on a recursively presented two-generator family whose [sofic-radical membership and subgroup-soficity problems](../claims/Yin_C_A0580_v1.md#complexity-of-detection-and-of-subgroup-soficity) are \(\Sigma^0_2\)-complete.

## A finitely presented replacement

Because the infinite-commutation groups of [C576](../claims/Yin_C_A0576_v1.md#the-group-and-its-marking) are [not finitely presented](../claims/Yin_C_A0586_v1.md#the-original-groups-cannot-be-finitely-presented), [C585](../claims/Yin_C_A0585_v1.md#decision-reviewed-nielsen-action) implements all coloring tests via Nielsen automorphisms of one fixed finitely presented group, and the [clique presentation of C586](../claims/Yin_C_A0586_v1.md#a-finite-presentation) replaces global site commutation by local cliques moved across a distinguished test site by a doubling letter.
The [mixed finite-graph model C588](../claims/Yin_C_A0588_v1.md#decision-reviewed-mixed-finite-graphs) verifies halting soficity and mixed-product integral ranks on finitely many translated letters prior to adjoining the doubling letter, supplying both implications required for finitely presented diagonal selection.

## Finite presentations and the remaining product question

Compressing generators through finite cyclic coordinates with pair-surjective projections in [C589](../claims/Yin_C_A0589_v1.md#decision-reviewed-two-generator-presentation), the [separation theorem C590](../claims/Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) constructs an explicit family of two-generator finite presentations sharing one polynomial-time word algorithm and one fixed nontrivial word killed in every finite quotient such that nonhalting members are torsion-free, nonsofic, and satisfy both complex strong Atiyah and \(D\) across all mixed direct products (and iterated cyclic wreath products for \(D\)), completing this route's deliverable.
Unrestricted direct-product permanence (\(D(G_1)\wedge D(G_2)\stackrel{?}{\Longrightarrow}D(G_1\times G_2)\)), single-prime \(p\)-adic completed rational evaluations, and finitary sofic-radical character bounds ([C591 v2](../claims/Yin_C_A0591_v2.md#statement), [C602](../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations), [C603](../claims/Yin_C_A0603_v1.md#decision-reviewed-computable-rank-gap), [C606](../claims/Yin_C_A0606_v1.md#decision-reviewed-sharp-completed-tests), [C612](../claims/Yin_C_A0612_v1.md#decision-reviewed-one-copy-lattices), [C615](../claims/Yin_C_A0615_v1.md#decision-reviewed-commutator-images), [C618](../claims/Yin_C_A0618_v1.md#decision-reviewed-finitary-traces), and [C619](../claims/Yin_C_A0619_v1.md#decision-reviewed-finitary-permutation-quotients)) continue in [Yin_S_A0037](Yin_S_A0037.md#route), while the hyperlinear central-involution and torsion-free hyperlinear adaptations ([C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family), [C702](../claims/Yin_C_A0702_v1.md#decision-reviewed-integral-ranks)) are recorded in [Yin_S_A0043](Yin_S_A0043.md#the-central-line).
