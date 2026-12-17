---
author: Yin
---
# Bounded Rational Reconstruction in Free Products

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_F0007_v1](../tasks/Yin_T_F0007_v1.md#yin_t_f0007) | Free-product permanence of bounded rational reconstruction; diffuse and nonuniform atomic tests |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary route under Yin_T_F0007_v1 testing free-product permanence of bounded scalar rational reconstruction on proper non-star finite-dimensional subalgebras (such as UT_2) and diffuse factors. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_F0013](Yin_S_F0013.md#route) | Active successor isolating the free-product permanence problem left open after Yin_S_F0013's finite-index and commutative bounded-closure round. |

<a id="s_f0016"></a>
## Breakthrough Target and Mechanism

This route tests whether reduced tracial free products preserve bounded scalar rational closure equality $F_X\cap M=\operatorname{Div}_M\mathbb C\langle X\rangle$ whenever each free factor satisfies that equality individually.
On finite-dimensional star-closed and bicommutant-closed inputs, permanence is now established across successively broader classes: two and arbitrarily many free projections of arbitrary traces via end-deletion residuals and positive state-energy certificates ([Yin_C_F0100](../claims/Yin_C_F0100_v1.md#yin_c_f0100), [Yin_C_F0105](../claims/Yin_C_F0105_v1.md#yin_c_f0105), contrasting with the nonfree endpoint-atom obstruction [Yin_C_F0099](../claims/Yin_C_F0099_v1.md#yin_c_f0099)), arbitrary finite-dimensional $W^*$-factors and faithful weights via factor-block gauge estimates ([Yin_C_F0106](../claims/Yin_C_F0106_v1.md#yin_c_f0106)), arbitrary finite families of normalized $M_2$ square-zero matrix units via terminal-block commutation through affiliated operations and `DR97-U004` adjoint-free scalar elimination ([Yin_C_F0112](../claims/Yin_C_F0112_v1.md#free-square-zero-bounded-closure), [Yin_C_F0113](../claims/Yin_C_F0113_v1.md#three-square-zero-reconstruction-interface), [Yin_C_F0115](../claims/Yin_C_F0115_v1.md#decision-candidate-0002), [Yin_C_F0116](../claims/Yin_C_F0116_v1.md#decision-candidate-0002)), and finite free products of subalgebras $A_i\subseteq M_{n_i}(\mathbb C)$ satisfying the algebraic bicommutant condition $A_i=A_i''$ ([Yin_C_F0117](../claims/Yin_C_F0117_v1.md#decision-candidate-0002)).

## Central Obstruction and Key Open Points

Two major frontiers remain open under [Yin_T_F0007_v1](../tasks/Yin_T_F0007_v1.md#yin_t_f0007):
First, for proper non-star finite-dimensional factors failing $A_i=A_i''$—beginning with upper-triangular matrices $A_i=\mathrm{UT}_2\subseteq M_2(\mathbb C)$—[Yin_C_F0117](../claims/Yin_C_F0117_v1.md#decision-candidate-0002) proves that every local trace-zero $A_i$-bimodule map killing $1$ vanishes identically, so terminal-block detection in [Yin_C_F0106](../claims/Yin_C_F0106_v1.md#yin_c_f0106)'s ambient $M_2$ realization cannot verify positive $A_i$-word support automatically.
Second, for free products with diffuse factors, replacing a finite residual alphabet by conditional-expectation rational linearizations ([LS23-U001](../audits/literature/LS23/Yin_U001.md#ls23-u001)) works locally near zero without controlling continuation to affiliated evaluations whose scalar output is bounded while intermediate pencil states may fail $L^1$/$L^2$ integrability.

## Next Discriminating Step and Decision Conditions

Test two free copies of $\mathrm{UT}_2\subseteq M_2(\mathbb C)$ (where each single factor satisfies $F_{A_i}\cap M_2=A_i$ automatically) to determine whether bounded elements of $F_{\mathrm{UT}_2*\mathrm{UT}_2}\cap M$ admit an $\mathrm{UT}_2$-alphabet stable realization or yield a counterexample outside $\operatorname{Div}_M(\mathrm{UT}_2*\mathrm{UT}_2)$.
In parallel, test the simplest mixed diffuse-plus-projection pair (a bounded diffuse selfadjoint generator with [Yin_C_F0087](../claims/Yin_C_F0087_v1.md#yin_c_f0087) free from a nontrivial projection) by checking whether affiliated minimal state vectors remain conditionally integrable onto the diffuse factor beyond the analytic near-zero regime of [LS23-U001](../audits/literature/LS23/Yin_U001.md#ls23-u001).

## Evidence Pointers

- Free-projection and finite-dimensional factor permanence: [Yin_C_F0099](../claims/Yin_C_F0099_v1.md#yin_c_f0099), [Yin_C_F0100](../claims/Yin_C_F0100_v1.md#yin_c_f0100), [Yin_C_F0105](../claims/Yin_C_F0105_v1.md#yin_c_f0105) ([Yin_R_F0115](../audits/reviews/Yin_R_F0115_v1.md#original-f0046-account)), and [Yin_C_F0106](../claims/Yin_C_F0106_v1.md#yin_c_f0106) ([Yin_R_F0116](../audits/reviews/Yin_R_F0116_v1.md#original-f0043-account)).
- Non-star square-zero and matrix-bicommutant permanence (`UT_2` boundary): [Yin_C_F0112](../claims/Yin_C_F0112_v1.md#free-square-zero-bounded-closure) ([Yin_R_F0098](../audits/reviews/Yin_R_F0098_v1.md)), [Yin_C_F0113](../claims/Yin_C_F0113_v1.md#three-square-zero-reconstruction-interface) ([Yin_R_F0102](../audits/reviews/Yin_R_F0102_v1.md)), [Yin_C_F0115](../claims/Yin_C_F0115_v1.md#decision-candidate-0002), [Yin_C_F0116](../claims/Yin_C_F0116_v1.md#decision-candidate-0002) ([Yin_R_F0097](../audits/reviews/Yin_R_F0097_v1.md)), and [Yin_C_F0117](../claims/Yin_C_F0117_v1.md#decision-candidate-0002) ([Yin_R_F0100](../audits/reviews/Yin_R_F0100_v1.md)).
- Diffuse conditional-expectation linearization interface and single-factor baselines: [LS23-U001](../audits/literature/LS23/Yin_U001.md#ls23-u001), [Yin_C_F0087](../claims/Yin_C_F0087_v1.md#yin_c_f0087), and [Yin_C_F0089](../claims/Yin_C_F0089_v1.md#yin_c_f0089).
