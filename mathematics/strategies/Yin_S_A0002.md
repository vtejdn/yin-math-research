---
author: Yin
---
# Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Establish strong-Atiyah integer matrix-rank permanence across infinite-edge amalgams, HNN extensions (including the scaling HNN test group), and subgroup extensions. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Establish division-closure regularity and complete deletion of the local commutation condition across graphs of groups, cyclic edges, HNN extensions, and finite-index extensions. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Establish strong-Atiyah permanence across finite HNN and amalgamated towers building finitely presented torsion-free groups, including Chiodo's universal finitely presented torsion-free group $U$. |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Study vertex localization, regular closure, and the sharp rank denominator on groups with bounded torsion acting on products of trees and their finite extensions. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Coordinating root for Bass–Serre permanence with sole active child Yin_S_A0014 (while children Yin_S_A0001, Yin_S_A0005, and Yin_S_A0012 and reserve partner Yin_S_A0069 remain paused): extract the first non-retractive benign free-edge HNN step $(G_{j_*},C_{j_*})$ of Chiodo's universal finitely presented tower $U$ escaping C454 and C1347 v2 in Yin_S_A0014, test edge-coset column Gram comparisons without substitution kernels (C1131), and test moving positive-trace joint eigenspaces in finite tracial models (C807) where finite-dimensional unitary detection (C808 and C1123) is unavailable. |

<a id="current-allocation"></a>
<a id="comparing-supports-after-localization"></a>
## Breakthrough Target and Mechanism

This main strategy governs Bass--Serre amalgamated free products $A*_C B$ and HNN extensions $A*_{C,\theta}$, coordinating sole active Higman–Chiodo HNN-tower child [Yin_S_A0014](Yin_S_A0014.md#route) (with Touchstone-`T2` Jacobian-transport partner [Yin_S_A0069](Yin_S_A0069.md#route) staged in reserve) and paused children [Yin_S_A0001](Yin_S_A0001.md#route), [Yin_S_A0005](Yin_S_A0005.md#route), and [Yin_S_A0012](Yin_S_A0012.md#route).
By universal localization of graphs of regular rings ([C398](../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization)) and rank-filtration summation ([C399 v4](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations), [C417](../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations)), incident edge-filtration agreement in $L^0(\mathcal N(C))$ yields $\operatorname{Tor}_1$ vanishing, exact additive nullity groups, and division-closure regularity across the graph.
Edge-filtration agreement is established unconditionally on sofic vertices at amenable edges ([C454](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent)), across locally indicable towers ([C158 v3](../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients)), on vertices satisfying $D(V)$ at amenable edges meeting the sofic radical $S(V)$ in a virtually abelian subgroup ([C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges), [C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion), [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel)), and sign-freely whenever each nonidentity element of a finite-rank abelian core of $C$ has a transcendental eigenvalue in some finite-dimensional unitary representation of the vertex ([C808](../claims/Yin_C_A0808_v1.md#statement)) or a moving positive-trace joint eigenspace along an algebraic arc in a finite tracial model ([C807](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc)).
These mechanisms completely settle complex strong Atiyah and complete deletion on both the congruence double $\Gamma(3)*_{\langle c\rangle}\Gamma(3)$ and all scaling/rationally conjugate HNN families $G_{\mathrm{sc}}$ ([C370 v4](../claims/Yin_C_A0370_v4.md#statement), [C377 v12](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges), [C382 v9](../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel)), as well as faithfulness and simple-module splitting across multi-tree localizations ([C664](../claims/Yin_C_A0664_v1.md#decision-reviewed-vertex-products), [C666](../claims/Yin_C_A0666_v1.md#decision-reviewed-graph-induction), [C667](../claims/Yin_C_A0667_v1.md#decision-reviewed-free-supports)).

[C1123](../claims/Yin_C_A1123_v1.md#decision-reviewed-conditioning-twists) gives a separate test when each element outside the edge subgroup \(J\le G\) moves some \(J\)-fixed vector in a finite-dimensional unitary representation of the vertex group \(G\).
The conditional spectral projections commute with these twists, so for inputs over \(J\) they have Fourier support in \(J\).
Agreement of the filtrations is then equivalent to \(E_G\cap L^0(\mathcal N(J))=E_J\) in the original vertex group, with \(E\) the rank closure of the regular closure.
This step requires neither a determinant bound nor a denominator bound.
It leaves the intersection for each such inclusion to be verified.

[C1126](../claims/Yin_C_A1126_v1.md#decision-reviewed-graph-coefficients) permits the two ends of an edge to use the same larger intersection ring.
For doubles and extensions centralizing a subgroup the matching is automatic.
With rank-closed vertex regular closures, support alone then yields the rank group and the transfer of equality of division and regular closures.
Common equalizers admit an ambient group built from copies permuted by automorphisms, with a bound in terms of mixed powers.
[C1127](../claims/Yin_C_A1127_v1.md#decision-reviewed-subgroup-tests) gives finite tests for the entire curve of optimal losses.
One finite-index overgroup suffices for a separable subgroup at a fixed rank denominator.
Under the division hypothesis one can also impose finitely many intertwining equations for a given projection, including the stated centralizer cases.
[C1128](../claims/Yin_C_A1128_v1.md#transporting-subalgebras) uses approximation of the individual optimal edge projections by finite systems to prove greatestness over the original coefficient ring.

For central amalgams [C1142](../claims/Yin_C_A1142_v1.md#decision-reviewed-central-products) computes the intersection ring after adjoining all the actual central functions from the vertices.
It decomposes the group rank into greatest ranks over the residue fields of the resulting commutative algebra.
Testing for integer ranks now separates loss of support of a central function from splitting of a vertex division ring after extending its center.
[C1147](../claims/Yin_C_A1147_v1.md#decision-reviewed-central-commutations) removes both obstructions when one takes the free product of finitely many countable torsion-free groups and makes the center of each vertex commute with all the others, assuming the finite conjugacy elements are central.
Integer ranks then pass from the vertices separately.
For finite denominators, the formula uses only those denominators and the traces of the central projections in the individual rank closures.

## Central Obstruction and Key Open Points

On arbitrary nonsofic torsion-free vertices lacking a determinant bound and admitting no nontrivial finite-dimensional unitary representations (such as intermediate stages in Chiodo's universal finitely presented tower $U\hookrightarrow V_*$ of [C413](../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) and [C561](../claims/Yin_C_A0561_v1.md#statement), targeted step-by-step in child [Yin_S_A0014](Yin_S_A0014.md#route)), cyclic or benign-free affiliated intersection $D_V\cap L^0(\mathcal N(C))=D_C$ remains open without conditional determinant-class hypotheses ([C737](../claims/Yin_C_A0737_v1.md#graphs-without-a-failure-hypothesis)).
In the infinite-rank virtually abelian edge case of [C808](../claims/Yin_C_A0808_v1.md#statement) without a uniform representation-dimension bound, confining affiliated intersection elements to finitely generated subgroups remains unresolved (with [Yin_S_A0044](Yin_S_A0044.md#route) paused at the `C1084`/`C1101` convergent-sum barrier until a concrete tower edge requires it), while graphs of virtually locally indicable groups already achieve incident logarithmic subspace agreement via [C1347 v2](../claims/Yin_C_A1347_v2.md#decision-reviewed-tree-products).
On multi-tree products, off-diagonal trace cancellation when an inducing free support $L$ has nontrivial stabilizers on a conjugated tree ([C667](../claims/Yin_C_A0667_v1.md#orthogonal-complements), [D97](../drafts/Yin_D_A0097.md#an-alternative-for-a-freely-acting-subgroup)) and order-three transitive permutations of three trees ([D88](../drafts/Yin_D_A0088.md#duals-of-the-actual-relation-modules)) remain open, and one-ended groups without splittings remain outside Bass--Serre permanence altogether.

## Next Discriminating Step and Decision Conditions

For the permutation representation on edge cosets, [C1131](../claims/Yin_C_A1131_v1.md#decision-reviewed-coset-comparison) identifies the comparison for columns generated by the distinguished coset vector with the subgroup support property.
Requiring only that each entry belong to the rank closure gives a false comparison even for the infinite cyclic group.
For a projection with no nonzero vector supported on finitely many right cosets, the tensor substitutions have zero kernel even with one scalar row.
This already occurs for a projection of trace one over the regular closure of a free group.
Test whether the special column form gives a direct comparison of its Gram matrix with the subgroup expectation without requiring those substitution kernels.

Test whether finite tracial models on representation-trivial HNN or amalgam vertices admit moving positive-trace joint eigenspaces along an algebraic arc discharging [C807](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) without `D(V)` or individual determinant class.
In parallel, test whether non-free second-tree stabilizer cancellation holds in [C667 (29)](../claims/Yin_C_A0667_v1.md#orthogonal-complements) beyond freely acting subgroups ([D97](../drafts/Yin_D_A0097.md#an-alternative-for-a-freely-acting-subgroup)).
Curtail further reformulations of the already settled congruence-double and scaling-HNN calibrations; continue this route only on steps isolating the first non-retractive benign edge of Chiodo's tower $U$ in [Yin_S_A0014](Yin_S_A0014.md#route), removing determinant-class or finite-dimensional representation premises on unseparated infinite edges (via `C1131` and `C807`), or testing second-tree stabilizer cancellation (`D97`).

## Evidence Pointers

- Graph localization and filtration summation: [C124 v2](../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product), [C158 v2](../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports), [C158 v3](../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients), [C398](../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) ([R340](../audits/reviews/Yin_R_A0340_v1.md#whole-finding)), [C399 v4](../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations), and [C417](../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations).
- Settled analytic doubles, scaling HNNs, and sofic/amenable edge descent: [C370 v4](../claims/Yin_C_A0370_v4.md#statement), [C377 v1](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), [C377 v12](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges) ([R304 v12](../audits/reviews/Yin_R_A0304_v12.md#finding)), [C382 v9](../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel), [C411](../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions), [C418](../claims/Yin_C_A0418_v1.md#decision-reviewed-exact-windows), [C454](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent), [C702](../claims/Yin_C_A0702_v1.md#the-centralizing-loop-and-the-auxiliary-loops), and [C727](../claims/Yin_C_A0727_v1.md#decision-reviewed-common-supremum).
- Determinant-sign, conditional, and representation-based edge criteria and multi-tree localizations: [C664](../claims/Yin_C_A0664_v1.md#decision-reviewed-vertex-products), [C666](../claims/Yin_C_A0666_v1.md#decision-reviewed-graph-induction), [C667](../claims/Yin_C_A0667_v1.md#decision-reviewed-free-supports), [C689](../claims/Yin_C_A0689_v1.md#permutations-of-trees), [C716](../claims/Yin_C_A0716_v1.md#decision-reviewed-virtually-abelian-edges), [C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion), [C728](../claims/Yin_C_A0728_v1.md#decision-reviewed-sofic-kernel), [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent), [C737](../claims/Yin_C_A0737_v1.md#graphs-without-a-failure-hypothesis), [C807](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc), [C808](../claims/Yin_C_A0808_v1.md#statement), [D88](../drafts/Yin_D_A0088.md#duals-of-the-actual-relation-modules), and [D97](../drafts/Yin_D_A0097.md#an-alternative-for-a-freely-acting-subgroup).
