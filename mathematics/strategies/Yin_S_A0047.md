---
author: Yin
---
# Finite presentations preserving rank restrictions and stability on powers

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0005_v1](../tasks/Yin_T_A0005_v1.md#contract) | Preserve the bound from finite subgroups, the actual denominator, and projective-class generation when embedding into finitely presented ICC overgroups. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Decide which hypotheses on mixed products suffice for integrality to pass to finitely presented HNN/graph overgroups and their direct powers. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare intersection with the division closure and intersection with the regular closure inside an ICC overgroup where $D_P=R_P$ (C746). |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Keep all-power stable-finiteness tests across all fields while realizing deficient congruences at every modulus in one finite presentation (C750 and C755). |

## Route

| Field | Value |
| --- | --- |
| parent | [Extensions preserving stable finiteness of every direct power](Yin_S_A0046.md#route) |
| disposition | paused |
| priority | Paused under Yin_S_A0046 (with no subroutes) after C746, C749, C750, C755, and C757 delivered denominator-preserving and all-modulus stably finite presentations; curtail incremental weakenings of negative $K$-group generator lists and reopen only for single-factor reduction ($L_0=\varnothing$ in C749). |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0046](Yin_S_A0046.md#route) | Packages countable restricted-product deficient congruences into one two-generator finite presentation preserving all-power stable finiteness. |
| predecessor | [Yin_S_A0032](Yin_S_A0032.md#route) | Replaces existential diagonal presentation selection by explicit two-step HNN finite presentations for recursive inputs. |
| feedback | [Yin_S_A0036](Yin_S_A0036.md#route) | Preserves $d(P)=d(G)$, $\ell(P)=\ell(G)$, and $K_0(R_G)\twoheadrightarrow K_0(R_P)$ across the ICC embedding. |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Establishes $D_P=R_P$ and $D_P\cap U_G=R_G$ so `A0003` reduces to formal-support descent from $D_P\cap U_G$ to $D_G$. |
| feedback | [Yin_S_A0037](Yin_S_A0037.md#route) | Separates hypotheses on all mixed products with repetitions from single-factor hypotheses. |

<a id="question-and-criterion"></a>
<a id="the-two-kernels-and-the-common-presentation"></a>
## Breakthrough Target and Mechanism

This paused substrategy of [Yin_S_A0046](Yin_S_A0046.md#route) uses two-step nonsplit HNN extensions (first over restricted direct products with free-abelian coset membership decidable without the input word problem, then over free-product kernels) to deliver three universal finite-presentation embeddings:
1. **ICC denominator-preserving embedding ([C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding)):** Every countable (respectively recursively presented) group $G$ embeds into a finitely generated (respectively finitely presented) ICC group $P$ with $d(P)=d(G)$, $\ell(P)=\ell(G)$, $E_P\cap U_K=E_G\cap U_K$ ($K\le G$), and (when $d(G)<\infty$) $D_P=R_P$, $D_P\cap U_G=R_G$, and $K_0(R_G)\twoheadrightarrow K_0(R_P)$.
2. **Mixed-product closure and finite-product stabilization ([C749](../claims/Yin_C_A0749_v1.md#decision-reviewed-mixed-ranks)):** Iterated graph products, subgroups, directed unions, and free-quotient extensions preserve common mixed-product rank denominators with an extra factor $Y$, stabilizing $K_0(R_{Y\times L_0})\simeq K_0(R_{Y\times H})$ at a finite product $L_0$.
3. **Single all-modulus $\mathrm{SF}_+^\infty$ counterexample presentation ([C747](../claims/Yin_C_A0747_v1.md#decision-reviewed-relative-assembly), [C748](../claims/Yin_C_A0748_v1.md#decision-reviewed-tuple-tests), [C750](../claims/Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), [C757](../claims/Yin_C_A0757_v1.md#keeping-the-center-through-both-hnn-extensions)):** Inserting the truncated hyperbolic free-kernel family of `C755` into `C750` yields one finitely presented diffuse group satisfying $\mathrm{SF}_+^\infty$ over every field while attaining regular rank fractions arbitrarily close to zero on matrices congruent to $I$ modulo $m$ for *every* modulus $m$ (and retaining a universal central generator $z$ in `C757`).

## Central Obstruction and Key Open Points

All-power $\mathrm{SF}_+^\infty$ lifting across restricted-product kernels in `C747` and `C748` uses rational vanishing of negative algebraic $K$-groups on input powers, and `C749` requires hypotheses on all mixed products with repetitions rather than a single copy ($L_0=\varnothing$ remains open).
Further technical weakenings of the `C747`/`C748` $K_1$-generator lists enter diminishing returns now that `C755` + `C750` settled the all-modulus $\mathrm{SF}_+^\infty$ presentation unconditionally.

## Next Discriminating Step and Decision Conditions

Keep this subroute paused with no subroutes while active central-quotient and evaluation-faithfulness tests proceed in sibling [Yin_S_A0048](Yin_S_A0048.md#route).
Reopen only when a concrete direct-product permanence or rank-denominator problem requires deciding whether $L_0=\varnothing$ suffices in [C749](../claims/Yin_C_A0749_v1.md#statement) or lifting right-invertible blocks without rational negative $K$-group vanishing.

## Evidence Pointers

- ICC denominator-preserving embeddings, mixed-product $K_0$-stabilization, and all-modulus $\mathrm{SF}_+^\infty$ finite presentations: [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding) ([R697](../audits/reviews/Yin_R_A0697_v1.md#finding)), [C747](../claims/Yin_C_A0747_v1.md#decision-reviewed-relative-assembly) ([R698](../audits/reviews/Yin_R_A0698_v1.md#finding)), [C748](../claims/Yin_C_A0748_v1.md#decision-reviewed-tuple-tests) ([R699](../audits/reviews/Yin_R_A0699_v1.md#finding)), [C749](../claims/Yin_C_A0749_v1.md#decision-reviewed-mixed-ranks) ([R700](../audits/reviews/Yin_R_A0700_v1.md#finding)), [C750](../claims/Yin_C_A0750_v1.md#decision-reviewed-simultaneous-presentation) ([R701](../audits/reviews/Yin_R_A0701_v1.md#finding)), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), and [C757](../claims/Yin_C_A0757_v1.md#keeping-the-center-through-both-hnn-extensions).
