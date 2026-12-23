---
author: Yin
---
# Detecting the line groups in hyperlinear images of an incidence group

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Test whether a hyperlinear image of the initial incidence group or single-triangle translation-matching presentation realizes a negative integral logarithm. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Test finite-line incidence colimits and single-triangle translation-matching images where positive-characteristic modular rank fails or separates from stable finiteness. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Test which unitary approximations can support the determinant comparison in the presence of finite-line and translation-matching subgroup identities. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused as an independent root route (with no subroutes) at its scheduled decision gate after C643–C645, C759, C1085, and C1088 excluded hypercentral-sofic, solvable or bounded-block, exact-projective, and bounded-ideal-orbit disconnected compact models on JZ26, C648, and C653 incidence colimits and single-triangle translation matchings; surviving unbounded-dimension non-projective Hilbert-Schmidt unitary perturbation tests violating C1088(4) spectral spread are consolidated in active root Yin_S_A0048, and this route reopens only for an incidence-specific unitary construction not reducible to the single central omitted-triangle test of Yin_S_A0048. |

## Breakthrough Target and Mechanism

This main strategy tests `hyperlinear => D(G)` (`A0007 v4`) on finite-line incidence colimits $N$ ([JZ26-U001](../audits/literature/JZ26/Yin_U001.md#the-group-before-the-stable-letters)) and subfield translation-matching triangle presentations without external wreath or HNN enlargements.
On the initial incidence colimit $N$ with cyclic line groups $L_f$ and zero-line-sum vertex projections $W_v$ ($r_v=\operatorname{rank}W_v$), any hyperlinear homomorphism $\psi:N\rightarrow B$ satisfying $\sum_{f:\,\psi(L_f)=1}\sum_{v\in f}r_v<(m\ell^2-\sum_v r_v)/(\ell-1)$ yields a negative integral logarithmic determinant ([C644](../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients)); attaching finite simple groups makes this deficit and a positive-characteristic scalar direct-finiteness violation survive in *every* nontrivial image ([C648](../claims/Yin_C_A0648_v1.md#decision-reviewed-all-nontrivial-images), and already from a single surviving line in the connected affine presentations of [C653](../claims/Yin_C_A0653_v1.md#decision-reviewed-affine-images)).
Complementarily, [C759](../claims/Yin_C_A0759_v1.md#decision-reviewed-single-triangle) establishes the diagonal threshold $\sum_i(1-1/d_i)>m$ on a single-triangle presentation where a single defect on the translation matching $v=u+t_*$ over a field of size at least $4096$ forces a hyperlinear counterexample to $D(G)$.

## Central Obstruction and Key Open Points

Every map from $N$ into a hypercentral quotient of a sofic group collapses enough lines to fail the strict inequality of `C644` ([C643](../claims/Yin_C_A0643_v1.md#statement), [C644](../claims/Yin_C_A0644_v1.md#a-common-family-of-lines-killed-by-approximable-quotients)), relator values in unitary approximations cannot generate solvable normal closures or concentrate on bounded-dimension permuted blocks ([C645](../claims/Yin_C_A0645_v1.md#statement), verified using alternating free-product markers $(uv)^i u^2 v$ for $\ell\ge 3$), and on cubic extensions of prime fields with $p\ge 4096$, `C759` rules out exact projective scalar defects in unmarked positions and LEF central quotients.
What remains undecided in both directions is the regime of **unbounded-dimension unitary approximations with small non-projective Hilbert--Schmidt errors on most vectors** that never vanish as exact projective relations.

[C1085](../claims/Yin_C_A1085_v1.md#decision-reviewed-bounded-degrees) bounds the test errors by the relator errors in representations of products with bounded input degrees, even with no bound on image dimension or number of factors.
[C1088](../claims/Yin_C_A1088_v1.md#decision-reviewed-compact-replacement) gives the incidence bound for disconnected compact groups with bounded simple ideal dimensions.
On triangles, a bound on the total dimension in each orbit of those ideals permits replacement on the marked normal closure by a finite image after amplification.
Detection in that class is equivalent to detection by finite monomial models and the limiting marked normal closure must be abelian.
Bounding also the number and multiplicity of connected component types per irreducible summand gives the linear bound.
The same replacement works at arbitrary rank when each required correction has a relator with sufficiently many displaced adjoint eigenvalues at that scale.

## Next Discriminating Step and Decision Conditions

1. **Non-exact Hilbert--Schmidt perturbations on `C759` translation matchings and `C653` affine colimits.**
   Test whether unbounded-dimension unitary models with non-projective Hilbert--Schmidt errors can retain one surviving line in [C653](../claims/Yin_C_A0653_v1.md#decision-reviewed-affine-images) or one translation-matching defect in [C759](../claims/Yin_C_A0759_v1.md#decision-reviewed-single-triangle) beyond the rational-$H^2$ and finitary obstructions of [D98](../drafts/Yin_D_A0098.md#factoring-through-a-sofic-group) and [D149](../drafts/Yin_D_A0149.md#a-test-on-the-initial-incidence-group).
2. **All-dimension unitary exclusion beyond solvable and exact-projective blocks.**
   Test whether the relator block bounds of [C645](../claims/Yin_C_A0645_v1.md#statement) and transported-projection rank inequalities of [C760](../claims/Yin_C_A0760_v1.md#a-necessary-estimate-on-the-actual-finite-quotients) (coordinated with [Yin_S_A0048](Yin_S_A0048.md#route)) force line collapse across arbitrary normalized Hilbert--Schmidt approximations.
   In particular distinguish the finite monomial problem on triangles from a sequence violating the spectral spread hypothesis in [C1088 (4)](../claims/Yin_C_A1088_v1.md#a-spectral-test-in-arbitrary-rank).
   In the latter case test if the corrections can be decomposed into several smaller ones at successively smaller scales without accumulating a macroscopic error.
3. **Decision gates.**
   Keep this finite-line incidence route paused with no subroutes after `C1085` and `C1088` closed bounded-degree and bounded-ideal-orbit compact models, consolidating the remaining unbounded-dimension non-projective Hilbert--Schmidt unitary perturbation probe (`C760` and violations of `C1088(4)` spectral spread) into active root [Yin_S_A0048](Yin_S_A0048.md#route) alongside archimedean central-extension height tests in [Yin_S_A0041](Yin_S_A0041.md#route).
   Reopen only if an incidence-colimit or translation-matching construction yields a non-projective unitary approximation on `C653` or `C759` that has no analogue on the single central omitted-triangle extension of `Yin_S_A0048`.

## Evidence Pointers

- Incidence-colimit line deficits and connected affine presentations: [C464](../claims/Yin_C_A0464_v1.md#statement), [C643](../claims/Yin_C_A0643_v1.md#statement), [C644](../claims/Yin_C_A0644_v1.md#application-to-incidence-groups-and-their-quotients) ([R595](../audits/reviews/Yin_R_A0595_v1.md#finding)), [C645](../claims/Yin_C_A0645_v1.md#statement) ([R596](../audits/reviews/Yin_R_A0596_v1.md#finding)), [C648](../claims/Yin_C_A0648_v1.md#decision-reviewed-all-nontrivial-images) ([R599](../audits/reviews/Yin_R_A0599_v1.md#finding)), [C653](../claims/Yin_C_A0653_v1.md#decision-reviewed-affine-images), and [JZ26-U001](../audits/literature/JZ26/Yin_U001.md#the-matrix-identity-and-actual-parameters).
- Single-triangle translation-matching criterion and working unitary bounds: [C759](../claims/Yin_C_A0759_v1.md#decision-reviewed-single-triangle) ([R711](../audits/reviews/Yin_R_A0711_v1.md#finding)), [C760](../claims/Yin_C_A0760_v1.md#a-necessary-estimate-on-the-actual-finite-quotients), [D98](../drafts/Yin_D_A0098.md#factoring-through-a-sofic-group), and [D149](../drafts/Yin_D_A0149.md#a-test-on-the-initial-incidence-group).
- [Conjugation on products](../claims/Yin_C_A1085_v1.md#statement) with [R1042](../audits/reviews/Yin_R_A1042_v1.md#finding) and [compact groups and finite replacement](../claims/Yin_C_A1088_v1.md#statement) with [R1045](../audits/reviews/Yin_R_A1045_v1.md#finding).
