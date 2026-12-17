---
author: Yin
---
# Central-extension cocycle permanence over sofic quotients and the hyperlinear or linear-sofic boundary

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Determine whether Lück's determinant bound $D(G)$ holds or fails on explicit hyperlinear nonsofic central extensions with finite or locally finite abelian center over residually finite or sofic quotients—in particular C467 and Burton–Juschenko's $S$-arithmetic and rational Jacobi quotients (BJ26)—and locate $D(G)$ along the hyperlinear, linearly sofic, and weakly sofic hierarchy. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Test all-power $p$-adic evaluation faithfulness and rational or division-closure determinant certification versus counterexample separation on the C467 finite-cover HNN double and BJ26 odd-prime central-extension families. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Pair with Yin_S_A0041 on finite-cover and congruence-kernel height tests (D101, D109, and D111) for the C751 single-projection-graph criterion on the dyadic hyperlinear nonsofic group $P$ (C467) and BJ26 odd-prime central extensions (C685), with coloring-transfer child Yin_S_A0043 paused. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0018](Yin_S_A0018.md#route) | Separated from Yin_S_A0018 so that central-extension Haar-Galois cocycle permanence over residually finite or sofic quotients (including C467 and BJ26) is managed independently of positive-characteristic modular-defect base groups. |

<a id="current-question-and-mechanism"></a>
<a id="scope-after-the-determinant-converse"></a>
<a id="heights-on-the-normal-subgroup"></a>
## Breakthrough Target and Mechanism

This main strategy (with coloring-transfer child [Yin_S_A0043](Yin_S_A0043.md#route) paused) decides whether Lück's integral determinant bound $D(G)$ holds or fails on explicit hyperlinear nonsofic central extensions over residually finite or sofic quotients, led by $P=\Gamma\rtimes F_2$ ([C467](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension), where $\Gamma$ is locally embeddable in finite groups with Kazhdan quotient and central Prüfer $2$-subgroup) and Burton--Juschenko's $(1,3,3,1)$-block and rational Jacobi quotients ([BJ26-U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001)).
On $P=\Gamma\rtimes\langle\Delta,Y\rangle$, testing $D(P)$ reduces in every matrix size to the negative central summand $p=(1-j)/2$ ([C470](../claims/Yin_C_A0470_v1.md#decision-reviewed-central-projection)) and Bass--Serre edge-minus-vertex subspace-height increments on $\Gamma$ ([C481](../claims/Yin_C_A0481_v1.md#decision-reviewed-finite-ball-test), [C677](../claims/Yin_C_A0677_v1.md#the-comparison-on-the-tree), [C679](../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension)).
Weighted sums of log-image sizes across finite central $p$-covers already prove all-power $2$-adic evaluation faithfulness $\mathrm{EF}_2(P^r)$ and characteristic-two stable finiteness on $P^r$ ([C681](../claims/Yin_C_A0681_v1.md#decision-reviewed-dyadic-evaluation)) as well as $\mathrm{EF}_\ell$ on odd-prime `BJ26` central extensions ([C685](../claims/Yin_C_A0685_v1.md#decision-reviewed-weighted-covers)), while the projection-graph theorem [C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) proves that $D(P)$ fails if and only if some orthogonal-projection graph $X$ over $R_{\mathbb Q}(\Gamma)$ satisfies $\sup_{h:\,\Delta h=h}(h(YX)-h(X))<0$.

<a id="verified-inputs-and-current-obstructions"></a>
## Central Obstruction and Key Open Points

Homomorphisms from source groups with $H^2(H;\mathbb Q)=0$ into central quotients of $D$-positive groups factor through $D$-positive groups ([C643](../claims/Yin_C_A0643_v1.md#decision-reviewed-central-lift), [C644](../claims/Yin_C_A0644_v1.md#decision-reviewed-common-lines)), and maps into the Turing-coloring hyperlinear families of [Yin_S_A0043](Yin_S_A0043.md#route) cannot detect the central involution $j\in P$ even up to vanishing column errors ([C708](../claims/Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel), [C719](../claims/Yin_C_A0719_v1.md#decision-reviewed-free-extensions)).
Conversely, the $F_2$-invariant modular ranks of `C681` and `C685` control only $p$-adic rank losses and vanish on subspaces of positive archimedean height whose mod-$p^a$ reductions stay invertible ([C751](../claims/Yin_C_A0751_v1.md#what-the-prime-contributions-can-miss)), while lattice-Gaussian congruence-kernel masses lose single-step monotonicity at modulus $4$ ([D111](../drafts/Yin_D_A0111.md#what-changes-at-the-next-modulus)).

<a id="next-discriminating-steps-and-decision-conditions"></a>
## Next Discriminating Step and Decision Conditions

1. **Evaluate $\sup_{\Delta h=h}(h(YX)-h(X))$ on two-coordinate projection graphs ([C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs), [Yin_S_A0041](Yin_S_A0041.md#route)).**
   Test rational-closure projection graphs $X$ coupling both dilation coordinates of $\Gamma$ in $P$ and its three-generator pairwise-sofic subgroup $P_1$ against discrete Shannon/rational-subspace heights ([D101](../drafts/Yin_D_A0101.md#a-bounded-comparison-at-each-edge)), central-cover oscillation criteria ([D109](../drafts/Yin_D_A0109.md#a-necessary-oscillation-on-central-covers)), and summed congruence-kernel masses ([D111](../drafts/Yin_D_A0111.md#a-determinant-criterion-using-just-congruence-kernels)).
2. **Test archimedean cover losses on odd-prime `BJ26` extensions ([C685](../claims/Yin_C_A0685_v1.md#decision-reviewed-weighted-covers)).**
   Compare integral row-space heights on matrices invertible modulo $\ell$ across intermediate finite $\ell$-covers of `BJ26` $(1,3,3,1)$-block quotients to test whether they separate $\mathrm{EF}_\ell^\infty$ from $D(G)$.
3. **Decision gates.**
   A verified strict gap $\sup_{\Delta h=h}(h(YX)-h(X))<0$ refutes `hyperlinear => D(G)` (`A0007 v4`) and separates $\mathrm{EF}_2^\infty$ from $D(P)$ (`A0008 v2`), whereas one simultaneously $(\Delta,Y)$-invariant archimedean height on $\Gamma$ proves $D(P)$ via `C679`.

## Evidence Pointers

- Central-summand, Bass--Serre height, and projection-graph reductions: [C467](../claims/Yin_C_A0467_v1.md#decision-reviewed-explicit-extension), [C470](../claims/Yin_C_A0470_v1.md#decision-reviewed-central-projection), [C481](../claims/Yin_C_A0481_v1.md#decision-reviewed-finite-ball-test), [C643](../claims/Yin_C_A0643_v1.md#decision-reviewed-central-lift), [C644](../claims/Yin_C_A0644_v1.md#decision-reviewed-common-lines), [C677](../claims/Yin_C_A0677_v1.md#the-comparison-on-the-tree), [C679](../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) ([R630](../audits/reviews/Yin_R_A0630_v1.md#finding)), [C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) ([R702](../audits/reviews/Yin_R_A0702_v1.md#finding)), [BJ26-U001](../audits/literature/BJ26/Yin_U001.md#bj26-u001), and [CF26-U001](../audits/literature/CF26/Yin_U001.md#which-twists-and-which-covers).
- Weighted finite-cover $p$-adic evaluation faithfulness, coloring-transfer exclusions, and working archimedean height drafts: [C681](../claims/Yin_C_A0681_v1.md#decision-reviewed-dyadic-evaluation) ([R632](../audits/reviews/Yin_R_A0632_v1.md#finding)), [C685](../claims/Yin_C_A0685_v1.md#decision-reviewed-weighted-covers) ([R636](../audits/reviews/Yin_R_A0636_v1.md#finding)), [C700](../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family), [C708](../claims/Yin_C_A0708_v1.md#normal-subgroups-in-the-common-kernel), [C719](../claims/Yin_C_A0719_v1.md#decision-reviewed-free-extensions) ([R670](../audits/reviews/Yin_R_A0670_v1.md#finding)), [D101](../drafts/Yin_D_A0101.md#a-bounded-comparison-at-each-edge), [D109](../drafts/Yin_D_A0109.md#a-necessary-oscillation-on-central-covers), and [D111](../drafts/Yin_D_A0111.md#a-determinant-criterion-using-just-congruence-kernels).
