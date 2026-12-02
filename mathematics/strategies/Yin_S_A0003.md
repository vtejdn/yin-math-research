---
author: Yin
---
# Integer-rank approximation by covered quotient groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer integer kernel dimensions along specified marked-group approximations, separating existing convergence theorems from genuinely missing inputs. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Verify the finite-graph quotient and free-kernel construction beyond the proved compatible amalgam and single-HNN cases. |

## Current allocation

The [analytic-double theorem](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), independently checked in [R304](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding), proves complex strong Atiyah for every double \(V*_H V\) with \(V\) a finitely generated subgroup of one torsion-free compact three-adic analytic pro-three group \(P\) and \(V\cap\overline H^{\,P}=H\).
It includes the original \(\Gamma(3)*_{\langle I+3E_{12}\rangle}\Gamma(3)\) and all its finite complex matrices.
Finite coset quotients preserve each finite reduced free-kernel word.
Equivariant embeddings place the resulting whole-group images in torsion-free analytic pro-three groups, and the precise JZ19 marked-rank theorem makes their integer regular ranks eventually equal to the original rank.
This closes the previous all-word separation gap for the stated class, without a universal-localization or Tor premise.

The [free-word theorem](../claims/Yin_C_A0376_v1.md#decision-reviewed-free-word-separation), independently checked in [R299](../audits/reviews/Yin_R_A0299_v1.md#whole-free-word-separation-and-sharp-degree-witness), now separates every nonidentity word in \(\langle a_1,a_2\rangle\) by a word-dependent whole-double map to a covered image group.
It also gives one block product for every finite selected set, a nilpotence-class bound for every centralizer twist at each fixed symmetric-power degree, and the sharp degree-five witness for the specified higher commutator.
The diagonal family nevertheless kills \(s_1s_2^{-1}\) for \(s=I+3E_{21}\), in every degree and finite block product.
It therefore cannot furnish the required approximants for the entire double.

The [combined-twist and short-word probes](../drafts/Yin_D_A0034.md#a-combined-twist-detects-a-mixed-commutator) retain separate useful diagnostics, including a fixed three-twist family that detects all words of syllable length at most three but kills a nonidentity four-syllable word.
They are not inputs to C377, and further twist searches on the now covered double are deferred.
The [selected recent linearity-source comparison](../drafts/Yin_D_A0034.md#a-related-linearity-theorem-and-its-present-scope) remains confined to its actual statement-level findings.

The [compatible-amalgam extension](../claims/Yin_C_A0377_v2.md#decision-reviewed-compatible-amalgams), independently checked in [R304 v2](../audits/reviews/Yin_R_A0304_v2.md#compatible-amalgam-finding), now covers different finitely generated vertices in the same ambient group with the same edge relatively closed in both.
It enlarges the intermediate edge to the closure intersection in the generated overgroup and preserves every original reduced syllable.
The [compatible-HNN theorem](../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn), independently checked in [R304 v3](../audits/reviews/Yin_R_A0304_v3.md#compatible-hnn-finding), also covers one associated isomorphism implemented by a specified ambient conjugator, with both associated subgroups relatively closed.
Its two Britton orientations and embedding through a centralizer extension are proved; iteration alone gives no common analytic ambient realization for a larger graph.

The [finite-graph candidate](../drafts/Yin_D_A0034.md#finite-graphs-through-a-free-kernel-and-a-wreath-embedding) starts instead from one actual homomorphism of the whole graph group into \(P\), injective on each vertex, with the incident edge images relatively closed there.
The first missing interface is the simultaneous quotient graph and tail preservation of all nonedge labels; the next is the finite-rank free kernel of its finite image map.
A normalized wreath embedding of that extension and its pullback to an open subgroup of \(P\) would supply the analytic image groups.
These new interfaces and their conventions remain to be fixed, not inferred from the already proved one-edge cases.
The [Klein-bottle calibration](../drafts/Yin_D_A0034.md#failure-of-the-three-adic-coset-construction-without-relative-closedness) shows why the specific three-adic coset construction can lose a nonidentity word when relative closedness is dropped, although that group itself has strong Atiyah.
Compatibility and relative closedness are still not supplied for arbitrary torsion-free groups.

## Mechanism and known inputs

For a marked-group approximation \(G_i\to G\), transport one finite word matrix with fixed complex coefficients to matrices \(A_i\).
If the \(G_i\) are torsion-free Atiyah groups and their kernel dimensions converge, integrality passes to \(G\).
The [survey's approximation probe](../ledger/Yin_L_A0001_v1.md#approximation-probe) records this finite-lattice argument, a sufficient small-spectrum estimate and the two main failure modes.

Reuse JZ19 when the approximating groups are sofic, and JZLA20 when the target is virtually locally indicable.
In the former setting, the main remaining question may be the existence of suitable integer-rank approximants rather than analytic convergence.
The sofic \(\overline{\mathbb Q}\)-to-\(\mathbb C\) coefficient upgrade is already known.
The [completed JZ19 tensor step](../claims/Yin_C_A0002_v1.md#statement) supplies its centralizer lower bound, not integer-rank approximants or the algebraic-coefficient Atiyah premise.
Further coverage requires suitable separating approximants or a proved embedding into the covered class before additional general spectral estimates are useful.

The [KLS17 quotient approximation](../audits/literature/KLS17/Yin_U001.md#precise-coefficient-approximation-and-finite-subgroup-lifting) uses a descending normal chain, determinant bounds, algebraic coefficients and isomorphic lifts of every finite quotient subgroup.
For a torsion-free target its lifting condition forces the quotients to be torsion free, so finite quotients with growing denominators do not enter this theorem.
The finite normal core and a fixed trace lattice then control the limiting coefficients.
An application to A0001 still needs an independently supplied quotient family and, when applicable, an explicitly justified coefficient upgrade to all complex numbers.

## First discriminating step

Fix the finite quotient graph, prove its kernel free of finite rank, and check the actual wreath and pullback maps on every edge and stable letter.
For a genuinely different candidate group, identify the compatible ambient maps and edge topology before investing in larger matrix representations.
The rank-convergence input is already available through JZ19 when the image groups are sofic; it is not the current gap for this construction.
Require each approximation to preserve integer rank, or prove the additional divisibility needed to recover integers from a finer denominator lattice.

## Decision conditions and contribution

Continue only with an explicit family and an input whose verification would extend the available theorem.
Finite quotients with growing denominators, or weak spectral convergence alone, do not close the route.
A successful result covers the demonstrated approximation class; a universal proof still requires showing that arbitrary torsion-free groups admit the needed models.
