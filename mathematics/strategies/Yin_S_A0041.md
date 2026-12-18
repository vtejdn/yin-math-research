---
author: Yin
---
# Heights of subspaces and actions on a group with the determinant bound

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v4](../tasks/Yin_T_A0007_v4.md#contract) | Decide the determinant bound on a hyperlinear central extension with a free quotient by detecting or excluding a finite obstruction on its normal subgroup. |
| [Yin_T_A0008_v2](../tasks/Yin_T_A0008_v2.md#contract) | Compare heights under direct products, conditional restriction, and changes of coefficients, beginning with a free second factor. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Test whether a negative total logarithm on several subspaces can be repeated at controlled integral cost, and distinguish that question from the sign of a single sum. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Sole executing route for the C751 single-projection-graph and single-shear submodular height inequality (D101, D109, and D111) on the dyadic hyperlinear nonsofic group $P$ and its three-generator subgroup $P_1$ (with abelian-lattice child Yin_S_A0045 paused, while BJ26 odd-prime central-cover tests proceed in Yin_S_A0022). |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0022](Yin_S_A0022.md#route) | Subtracting vertex regularizations from edge regularizations requires preserving the contribution of each rational-closure subspace across distinct appearances. |
| feedback | [Yin_S_A0037](Yin_S_A0037.md#route) | Both prime-power rank deficits and full integral logarithms require submodular comparisons across restrictions sharing a common regular rank. |
| feedback | [Yin_S_A0025](Yin_S_A0025.md#route) | Bounding the representation cost of repeated subspace restrictions separates a finite determinant violation from a single $\mathcal P=-\infty$ matrix. |

<a id="current-question"></a>
## Breakthrough Target and Mechanism

This main strategy (with abelian-lattice child [Yin_S_A0045](Yin_S_A0045.md#route) paused) characterizes Lück's integral determinant bound $D(\Gamma)$ via compact convex sets of nonnegative increasing submodular heights $h$ on subspaces over $R_{\mathbb Q}(\Gamma)$ satisfying $h(\ker(T|_W))+h(TW)-h(W)\le\mathcal P_\Gamma(TP_W)$ for all integral maps $T$ ([C675](../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights), with lower semicontinuous rank-closure extensions in [C712](../claims/Yin_C_A0712_v1.md#decision-reviewed-measurable-lines) and signed-permutation-invariant scalar lattice minima in [C730](../claims/Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) and [C731](../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups)).
For a free extension $P=\Gamma\rtimes F_r$, $D(P)$ holds if and only if $\Gamma$ admits a single height fixed simultaneously by all $F_r$-automorphisms ([C677](../claims/Yin_C_A0677_v1.md#decision-reviewed-free-quotient), [C679](../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension)).
On the dyadic hyperlinear nonsofic benchmark $P=\Gamma\rtimes\langle\Delta,Y\rangle$ ([C467](../claims/Yin_C_A0467_v1.md#statement)), [C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) reduces failure of $D(P)$ to a single orthogonal-projection graph $X$ over $R_{\mathbb Q}(\Gamma)$ with $\sup_{\Delta h=h}(h(YX)-h(X))<0$, and isolates pairwise-sofic three-generator hyperlinear nonsofic subgroups $P_0,P_1\le P$ with $D(P_0)\iff D(P)$ and $D(P)\Rightarrow D(P_1)$ where $P_1$ tests a single shear against heights invariant under two linear actions.

## Central Obstruction and Key Open Points

Because the $F_2$-action on $\Gamma$ is nonamenable, compactness and convexity of the height space cannot produce a common fixed point automatically (illustrated by the tree-end linear-drift counterexample in [D109](../drafts/Yin_D_A0109.md#a-stationary-family-without-a-fixed-point-in-that-family)).
Moreover, [C751](../claims/Yin_C_A0751_v1.md#what-the-prime-contributions-can-miss) proves that already on an infinite-order element $g$, the graph of $1+g$ has archimedean height at least $(\log 5)/4$ while every fixed prime-power congruence contribution vanishes identically, so deciding $D(P)$ and $D(P_1)$ requires probing the non-congruence archimedean height component directly rather than finite-precision modular ranks.

## Next Discriminating Step and Decision Conditions

1. **Test the non-congruence archimedean height component on two-coordinate projection graphs of $P$ and $P_1$ ([C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs), [Yin_S_A0022](Yin_S_A0022.md#route)).**
   Evaluate $h(YX)-h(X)$ on rational-closure projection graphs coupling both $(2,3)$-dilated coordinates of $\Gamma$, testing whether finite-table rational-subspace heights ([D101](../drafts/Yin_D_A0101.md#a-test-using-heights-of-rational-subspaces)), LEF tensor-twist means ([D109](../drafts/Yin_D_A0109.md#tensor-twists-on-an-exhaustion-of-finite-tables)), or summed lattice-Gaussian masses ([D111](../drafts/Yin_D_A0111.md#a-function-of-integral-observations)) yield $(\Delta,Y)$-invariance or expose a uniform negative shear gap.
2. **Decision gates.**
   One simultaneously $(\Delta,Y)$-invariant height on $\Gamma$ proves $D(P)$ (`A0007 v4` positive benchmark), whereas one projection graph $X$ with $\sup_{\Delta h=h}(h(YX)-h(X))<0$ refutes $D(P)$ and `hyperlinear => D(G)`.

## Evidence Pointers

- Subspace-height existence, free-quotient invariance, and scalar lattice minima: [C675](../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression), [C676](../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) ([R626](../audits/reviews/Yin_R_A0626_v1.md#finding), [R627](../audits/reviews/Yin_R_A0627_v1.md#finding)), [C677](../claims/Yin_C_A0677_v1.md#decision-reviewed-free-quotient) ([R628](../audits/reviews/Yin_R_A0628_v1.md#finding)), [C692](../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound), [C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions), [C712](../claims/Yin_C_A0712_v1.md#decision-reviewed-measurable-lines), [C721](../claims/Yin_C_A0721_v1.md#decision-reviewed-root-weights), [C722](../claims/Yin_C_A0722_v1.md#decision-reviewed-large-kernel), [C730](../claims/Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) ([R681](../audits/reviews/Yin_R_A0681_v1.md#finding)), and [C731](../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) ([R682](../audits/reviews/Yin_R_A0682_v1.md#finding)).
- Single-projection-graph criterion, three-generator subgroups $P_0,P_1$, and working height constructions: [C751](../claims/Yin_C_A0751_v1.md#decision-reviewed-projection-graphs) ([R702](../audits/reviews/Yin_R_A0702_v1.md#finding)), [D101](../drafts/Yin_D_A0101.md#a-test-using-heights-of-rational-subspaces), [D109](../drafts/Yin_D_A0109.md#a-necessary-oscillation-on-central-covers), and [D111](../drafts/Yin_D_A0111.md#a-function-of-integral-observations).
