---
author: Yin
---
# Projective states and ranks on all direct powers in positive characteristic

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Analyze general-group converse sufficiency $\mathrm{EF}^\infty(G)\stackrel{?}{\Longrightarrow}\sigma(G)=0\stackrel{?}{\Longrightarrow}D^\infty(G)$ (`C1096`–`C1100` and `C1203`) and positive-cone projective-class normalization beyond $\mathrm{SF}_+^\infty$ in Branch 2 (complementing explicit `C755`/`C765` candidate-group evaluations in Yin_S_A0048). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | General-group converse sufficiency root for A0008 v2 Branch 2 (dividing labor cleanly with Yin_S_A0048, which tests $\mathrm{EF}_p$ on the explicit $\mathcal P<0$ punctured-triangle and central-extension candidates `C755` and `C765`): separate and decide the two general-group implications $\mathrm{EF}^\infty(G)\stackrel{?}{\Longrightarrow}\sigma(G)=0$ and $\sigma(G)=0\stackrel{?}{\Longrightarrow}D^\infty(G)$ (C1096–C1097 and C1100) via the intrinsic multi-prime tight integral-frame rank-loss criterion of C1203 alongside positive-cone projective-class normalization beyond C757 and C758. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0037](Yin_S_A0037.md#route) | The converse test to $D^\infty\Longrightarrow\mathrm{SF}_+^\infty,\mathrm{EF}^\infty$ requires compatible Sylvester ranks across all direct powers in positive characteristic. |
| feedback | [Yin_S_A0033](Yin_S_A0033.md#route) | Finite-line incidence deficits constrain positive-characteristic quotient ranks through finite-subgroup projective dimensions. |
| feedback | [Yin_S_A0048](Yin_S_A0048.md#route) | Evaluates $\mathrm{EF}_p$ and algebraic $(1-z)$-localization directly on the explicit $\mathcal P<0$ candidate groups `C755` and `C765`, while Yin_S_A0040 governs general-group converse implications from $\mathrm{EF}^\infty(G)$ and $\sigma(G)=0$ to $D^\infty(G)$. |

<a id="current-question"></a>
<a id="the-remaining-test-on-finite-subgroups"></a>
## Breakthrough Target and Mechanism

This main strategy (whose extension child [Yin_S_A0046](Yin_S_A0046.md#route) completed the $\mathrm{SF}_+^\infty$ separation and handed off explicit candidate-group tests to promoted root [Yin_S_A0048](Yin_S_A0048.md#route)) governs the general-group sufficiency side of Branch 2 of [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#completion-criteria): characterizing what positive-characteristic and $p$-adic evaluation invariants force $D^\infty(G)$.
Under $\mathrm{SF}_+^\infty(G)$, tensor-power block conditioning and diagonal shifts extend projective states to multiplicative Sylvester matrix ranks across all powers $\overline{\mathbb F}_p[G^n]$ ([C650](../claims/Yin_C_A0650_v1.md#decision-reviewed-tensor-ranks), [C651](../claims/Yin_C_A0651_v1.md#decision-reviewed-common-quotient), [C662](../claims/Yin_C_A0662_v1.md#decision-reviewed-single-ring)), exclude $\mathrm{SF}_+^\infty$ on connected affine incidence groups where strict deficits survive every nontrivial image ([C652](../claims/Yin_C_A0652_v1.md#decision-reviewed-split-inclusions)–[C654](../claims/Yin_C_A0654_v1.md#decision-reviewed-enlargement)), transfer $\mathrm{SF}_+^\infty$ across site-deletion permutation actions and single all-power test overgroups ([C701](../claims/Yin_C_A0701_v1.md#decision-reviewed-finite-sets-of-sites), [C744 v2](../claims/Yin_C_A0744_v2.md#decision-reviewed-power-tests)), and reduce full finite-subgroup and coset rank normalization to Sylow $p$-subgroup averaging tests $r_1(\sum_{g\in U}g)=1/|U|$ ([C661](../claims/Yin_C_A0661_v1.md#decision-reviewed-sylow-norm), [C704](../claims/Yin_C_A0704_v1.md#hypotheses-giving-the-comparisons)) and integral-lift domination $\operatorname{rk}_G(I+pB)=k$ ([C738](../claims/Yin_C_A0738_v1.md#decision-reviewed-modular-inverses), [C742](../claims/Yin_C_A0742_v1.md#decision-reviewed-walk-weights)).

[C1096](../claims/Yin_C_A1096_v1.md#decision-reviewed-moment-threshold) supplies a common exponent \(\sigma(G)\) for normalized positive moments of integral matrices congruent to the identity on the direct powers.
The infimum is zero below that exponent and one at and above it, independently of the modulus \(b>1\).
At order zero the infimum of normalized ranks is zero exactly when every prime dividing \(b\) has an inverse failure on a power.
The vanishing of \(\sigma(G)\) says that the tested matrices are injective with nonnegative logarithm.
By [C1097](../claims/Yin_C_A1097_v1.md#decision-reviewed-identity-congruence) this gives
\[
        D^\infty(G)\ \Longrightarrow\ \sigma(G)=0
            \Longrightarrow\ \mathrm{EF}^\infty(G)
            \Longrightarrow\ \mathrm{SF}_+^\infty(G).
\]
In particular injectivity and the sign test in one identity congruence class on all powers suffice for both rational evaluation implications at every prime.
Under \(\sigma(G)=0\), [C1100](../claims/Yin_C_A1100_v1.md#decision-reviewed-triangular-lifts) proves the ordinary determinant inequality for every integral lift of a reduction that becomes triangular with diagonal entries \(1\) or \(1-g\) for infinite-order \(g\) after the allowed operations.
It also gives a test after localization along a normal abelian subgroup.
Testing at a second prime shows that the original \(H_p\) of C755 has \(\sigma(H_p)>0\) even though each of its powers passes stable finiteness over every field.

[C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) gives an exact multi-prime rank-loss condition for the determinant inequality, on one group or on all powers.
For each tight family of finite coefficient subspaces, compare their integral Gram pairings with the output pairings of \((v,w)\mapsto(Bv,v-B^*w)\).
Add the dimensions of the first kernels lifting to each precision, weighting by \(\log p\).
The infimum of the normalized difference is exactly the omitted-zero logarithm.
This comparison is intrinsic to the group ring and its reductions and needs no approximating models.
C755 rules out deriving it from all-power stable finiteness.
The remaining converse from evaluation faithfulness asks whether that qualitative condition forces the combined inequality on these finite pairings.

## Central Obstruction and Key Open Points

All-power modular stable finiteness $\mathrm{SF}_+^\infty(G)$ alone implies neither $D(G)$ nor $\mathrm{EF}^\infty(G)$:
- Augmentation-weighted residual \(p\)-group ranks give \(\operatorname{rk}(g-1)\le z<1\) while keeping all finite-subgroup idempotents regular ([C660](../claims/Yin_C_A0660_v1.md#decision-reviewed-augmentation-path)).
  In [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) the word-hyperbolic diffuse groups \(H_p\) violate \(D\) and pass stable finiteness over every stably finite coefficient ring on all powers.
  The extensions \(W_p\) fail the inverse test at \(p\).
  The single two-generated finitely presented diffuse group there passes stable finiteness on all powers over all fields and fails the inverse test at every prime.
  Whether \(H_p\) itself passes every evaluation test on its powers remains open in [Yin_S_A0048](Yin_S_A0048.md#route).
- Even localized $K_0$-freeness ($K_0(T)[1/p]\cong\mathbb Z[1/p]$) fails to prevent genuine projectives from representing negative multiples of the unit class before inverting $p$ ([C757](../claims/Yin_C_A0757_v1.md#the-projective-class-groups)), and polynomial-translate fraction localization over an abelian normal subgroup already creates properly infinite matrix units ([C758](../claims/Yin_C_A0758_v1.md#scalar-inverses-after-localization)).

<a id="next-step-and-decision-conditions"></a>
## Next Discriminating Step and Decision Conditions

1. **Dissect general-group implications $\mathrm{EF}^\infty(G)\stackrel{?}{\Longrightarrow}\sigma(G)=0$ and $\sigma(G)=0\stackrel{?}{\Longrightarrow}D^\infty(G)$ (`C1096`–`C1097`, `C1100`, `C1203`; coordinated with explicit candidate tests in [Yin_S_A0048](Yin_S_A0048.md#route)).**
   Curtail attempts to derive normalized difference-rank sums from $\mathrm{SF}_+^\infty$ alone; test whether qualitative evaluation faithfulness $\mathrm{EF}^\infty(G)$ forces $\sigma(G)=0$ or multi-prime tight-frame nonnegativity in [C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames), and for $\sigma(G)=0\stackrel{?}{\Longrightarrow}D^\infty(G)$ test general matrix reductions beyond the triangular-lift class of [C1100](../claims/Yin_C_A1100_v1.md#decision-reviewed-triangular-lifts) when neither a product of differences nor a group-ring kernel projection is available.
2. **Positive-cone projective-class plus integral-lift normalization ([C738](../claims/Yin_C_A0738_v1.md#decision-reviewed-modular-inverses), [C757](../claims/Yin_C_A0757_v1.md#statement)).**
   Determine what exact positive-cone projective-class condition combined with $\mathrm{EF}^\infty(G)$ enforces the Sylow and integral-lift rank bounds of `C661`, `C704`, and `C738` without losing difference-element normalization.

## Evidence Pointers

- Multiplicative Sylvester ranks, incidence exclusions, and Sylow/coset criteria: [C650](../claims/Yin_C_A0650_v1.md#decision-reviewed-tensor-ranks) ([R601](../audits/reviews/Yin_R_A0601_v1.md#finding)), [C651](../claims/Yin_C_A0651_v1.md#decision-reviewed-common-quotient), [C652](../claims/Yin_C_A0652_v1.md#decision-reviewed-split-inclusions)–[C654](../claims/Yin_C_A0654_v1.md#decision-reviewed-enlargement), [C660](../claims/Yin_C_A0660_v1.md#decision-reviewed-augmentation-path), [C661](../claims/Yin_C_A0661_v1.md#decision-reviewed-sylow-norm), [C662](../claims/Yin_C_A0662_v1.md#decision-reviewed-single-ring) ([R613](../audits/reviews/Yin_R_A0613_v1.md#finding)), [C701](../claims/Yin_C_A0701_v1.md#decision-reviewed-finite-sets-of-sites), [C704](../claims/Yin_C_A0704_v1.md#hypotheses-giving-the-comparisons), [C738](../claims/Yin_C_A0738_v1.md#decision-reviewed-modular-inverses), [C742](../claims/Yin_C_A0742_v1.md#decision-reviewed-walk-weights), [C744 v2](../claims/Yin_C_A0744_v2.md#decision-reviewed-power-tests), [D91](../drafts/Yin_D_A0091.md#a-finite-bound-for-the-incidence-test), and [D149](../drafts/Yin_D_A0149.md#stable-finiteness-via-representations-differing-by-finite-rank).
- Counterexamples separating $\mathrm{SF}_+^\infty$ from $D$ and $\mathrm{EF}^\infty$, identity-congruence moment thresholds $\sigma(G)$, tight integral-frame rank-loss duality, and projective-cone obstructions: [C753](../claims/Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) ([R704](../audits/reviews/Yin_R_A0704_v1.md#finding), [R705](../audits/reviews/Yin_R_A0705_v1.md#finding)), [C754](../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel) ([R706](../audits/reviews/Yin_R_A0706_v1.md#finding)), [C755](../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples), [C757](../claims/Yin_C_A0757_v1.md#the-projective-class-groups), [C758](../claims/Yin_C_A0758_v1.md#scalar-inverses-after-localization), [C1096](../claims/Yin_C_A1096_v1.md#decision-reviewed-moment-threshold)–[C1097](../claims/Yin_C_A1097_v1.md#decision-reviewed-identity-congruence), [C1100](../claims/Yin_C_A1100_v1.md#decision-reviewed-triangular-lifts), and [C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames).
