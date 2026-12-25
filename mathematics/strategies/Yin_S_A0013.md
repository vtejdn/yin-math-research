---
author: Yin
---
# Finite-rank commutators, kernel projections, and division-closure regularity

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Prove triviality of scalar rational kernel projections and exclude rank-one right-commutator sums on a fixed finite marking, establishing that the affiliated division closure is a division ring. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Decide complete deletion $D_G=R_G$ on finitely generated torsion-free groups via norm-near-scalar single-vertex cubic-cover projections (C1486), finite-list first-variation separation (C1195), post-cutoff $t^{-2}$-tail decay (C1852), and rank-one commutator range separation (C131 v4 and C157 v1). |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test division-closure regularity and the separation between $\mathsf A_{\mathrm{fp}}$ and $\mathsf R$ (C447 and C1852) on finitely presented torsion-free groups without class-$\mathcal X$ quotients ($U$ and $V_*$). |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Detect a single integral matrix with divergent negative logarithmic integral from failure of abelian-subgroup descent or nonconstant cyclic projection traces (C694). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary active root for third-priority `A0003` ($D_G=R_G$) and Stage 1 of `L167` Amplification Architecture III paired with [Yin_S_A0110](Yin_S_A0110.md#route) (with children Yin_S_A0004, Yin_S_A0044, and Yin_S_A0102 paused): apply C1195 four-reading bilateral first-variation separation and C131 v4 relation-matrix injectivity $\ker(KK^*)=0$ directly to C1486's norm-near-scalar single-vertex cubic-cover projection $q(v)$ ($\lVert r^{-1}q(v)-I\rVert<\epsilon$, eliminating unbounded denominators) to bridge $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ (C830) to exact $D_G=R_G$ inside $\mathcal S_{\mathrm{fa}}(G)$ without $\iota(R_G)<\infty$, alongside C1852's post-cutoff uniform $t^{-2}$-tail decay criterion. Class-$\mathcal X$ graph-of-groups closure extensions (C1368–C1369 and C1385) are curtailed for universal `(FA)` groups under C1359 v2. |

<a id="current-allocation"></a>
<a id="rational-coefficients-and-subgroup-cosets"></a>
<a id="testing-the-smaller-division-closure"></a>
## Breakthrough Target and Mechanism

This main strategy governs intrinsic affiliated-operator, rational kernel-projection, and finite-rank right-commutator analysis inside $U_G=L^0(\mathcal N(G))$ on a fixed finitely generated torsion-free group $G\in\mathcal S_{\mathrm{fa}}(G)$ (coordinating paused children [Yin_S_A0004](Yin_S_A0004.md#route), [Yin_S_A0044](Yin_S_A0044.md#route), and [Yin_S_A0102](Yin_S_A0102.md#route)).
On any finite marking $S$ of $G$, `A0001` ($D_G$ a division ring) is equivalent to excluding rank-one right-commutator outputs $\partial_S T=\sum_{g\in S}[\rho_g,T_g]\in\mathcal R_1(\ell^2(G))$ ($T_g\in\mathcal F(\ell^2(G))$), whereas `A0003` ($D_G=R_G$, equivalently $\operatorname{Jac}(D_G)=0$ at finite denominator in [C775](../claims/Yin_C_A0775_v1.md#decision-reviewed-radical)) is equivalent to separating the ranges of every rank-one $\partial_S T$ and its adjoint by a projection in $D_G$ ([C131 v4](../claims/Yin_C_A0131_v4.md#statement), [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one)).

1. **Norm-near-scalar single-vertex cubic-cover reduction (`C1486`) and post-cutoff $t^{-2}$-tail separation (`C1852`).**
   [C1486](../claims/Yin_C_A1486_v1.md#decision-reviewed-seven-diagonals) recovers every unbounded $u\in R_G$ as a quotient of linear combinations of seven vertex diagonals of one cubic-cover zero projection and proves that $D_G=R_G$ holds if and only if $q(v)=e_v^*p_{\ker B}e_v\in D_G$ for every single column vertex $v$ satisfying $\lVert q(v)-rI\rVert<\epsilon r$ ($0<r<\epsilon$) with identity labels on the $m$-ball around $v$ and $<N^{1/2}$ nonidentity edges.
   Given $\mathsf A_{\mathrm{fp}}$ (`A0004`), [C1852](../claims/Yin_C_A1852_v1.md#decision-reviewed-transient-coefficients) characterizes global $\mathsf R$ (`A0003`) on known-determinant injective matrices over $U\times\mathcal B$ by uniform post-cutoff decay $\lim_{t\rightarrow\infty}\sup_{i\in I(T,c)}Q_i(t)=0$.
2. **First-variation finite-list separation (`C1195`), measured-cost graph recovery (`C1202`), and ICC overgroup descent (`C746`, `C763`, `C788`, `C830`).**
   Single-group $D(G)$ with $d(G)<\infty$ forces $D_G=R_G=E_G$ ([C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope)), [C763](../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination) eliminates virtually abelian finite-coset commutator supports unconditionally, and [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding) embeds $G$ into an ICC torsion-free overgroup $P$ with $D_P=R_P$ and $D_P\cap U_G=R_G$.
   Under $\iota(R_G)<\infty$, [C788](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) equates $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ ([C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation)) with $\mu(Y)=1$ and $D_G=R_G$ with $Y=X$.

<a id="divergence-from-a-nonconstant-cyclic-trace"></a>
   Without determinant or nilpotence assumptions, [C1202 (5)](../claims/Yin_C_A1202_v1.md#reading-a-graph) recovers regular-closure graph observations via measured-cost state minimizers, while [C1195](../claims/Yin_C_A1195_v1.md#decision-reviewed-first-variations) detects exact membership $u\in D_G$ by four graph-projection readings separated on finitely supported vector pairs arbitrarily close to $\delta_e$ (subject to the continuum-cofinality obstruction [C1196](../claims/Yin_C_A1196_v1.md#decision-reviewed-cofinality) against single sequences of normal states).

## Central Obstruction and Key Open Points

1. **Rank-closure approximation versus exact membership without $\iota(R_G)<\infty$ (`C788`, `C830`, `C1196`, `C1359 v2`):**
   While graph-of-groups closure equality holds across hyperbolic, virtually cyclic, and elementary amenable vertices ([C1368](../claims/Yin_C_A1368_v1.md#statement)–[C1369](../claims/Yin_C_A1369_v1.md#statement), [C1385](../claims/Yin_C_A1385_v1.md#graphs)), `(FA)` universal groups $P_{\mathrm{fp}},U$ and $V_*$ lie outside class $\mathcal X$ ([C1359 v2](../claims/Yin_C_A1359_v2.md#consequences)), and `C1196` rules out sequential normal-state separation, leaving finite determining-list extraction on `C1486`'s near-scalar $q(v)$ (where graph size $N$ remains unbounded) as the decisive open bridge.
2. **Canonical-basis specificity and external rank $\ge 4$ (`C157 v2`, `C389`, `C797`):**
   Noncanonical tracial models matching $\tau_G$ on arbitrary balls ([C140](../claims/Yin_C_A0140_v1.md#statement), [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control)) and Property-(T) asymptotic commutation tests ([C797](../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap)) still admit nonrational projections, while $\partial_S K=c(1-p)P_e pc$ ([C157 v2](../claims/Yin_C_A0157_v2.md#statement)) has external rank $\ge 4$.

## Next Discriminating Step and Decision Conditions

1. **Pair `C1195` finite-list first variations and `C131 v4` $\ker(KK^*)=0$ on `C1486` near-scalar cubic-vertex projections (joint with [Yin_S_A0110](Yin_S_A0110.md#route)).**
   Apply `C1195` four-reading first variations directly to $q(v)=e_v^*p_{\ker B}e_v$ satisfying $\lVert r^{-1}q(v)-I\rVert<\epsilon$ and trivial $m$-ball neighborhood in `C1486` (avoiding unbounded denominators $H^{-1}$ and $0\in\sigma(c)$) to test whether the finite cubic-graph equations enforce a finite determining list of old readings proving $q(v)\in D_G$ without $\iota(R_G)<\infty$.
2. **Test post-cutoff $t^{-2}$-tail decay (`C1852`) and rank-one boundary range separation (`C1057`; joint with [Yin_S_A0099](Yin_S_A0099.md#route) and [Yin_S_A0003](Yin_S_A0003.md#route)).**
   Combine `C1057`'s ordinary-rank-preserving bounded $*$-regular boundary approximation ($uv=0$ over $\overline{F(G)}$) with `C1852`'s post-cutoff uniform decay criterion and `C694` short-interval cyclic-trace divergence bounds on torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups outside class $\mathcal X$.
   Curtail sequential normal-state tests (`C1196`), finite-moment tests (`C389`, `C797`), and class-$\mathcal X$ graph-of-groups subcases (`C1368`–`C1369`, `C1385`).

## Evidence Pointers

- Rank-one commutator equivalences, near-scalar cubic-vertex reduction, and post-cutoff $t^{-2}$-tail separation: [C124 v2](../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product), [C131 v4](../claims/Yin_C_A0131_v4.md#statement), [C140](../claims/Yin_C_A0140_v1.md#statement), [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one), [C157 v2](../claims/Yin_C_A0157_v2.md#statement), [C389](../claims/Yin_C_A0389_v1.md#decision-reviewed-noncanonical-singular-control), [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [C1057](../claims/Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation), [C1486](../claims/Yin_C_A1486_v1.md#decision-reviewed-seven-diagonals), [C1852](../claims/Yin_C_A1852_v1.md#decision-reviewed-transient-coefficients), [L96](../ledger/Yin_L_A0096_v1.md), [L97](../ledger/Yin_L_A0097_v1.md), [L131](../ledger/Yin_L_A0131_v1.md), [L133](../ledger/Yin_L_A0133_v1.md), [L162](../ledger/Yin_L_A0162_v1.md), and [L167](../ledger/Yin_L_A0167_v1.md).
- Closure equality, ICC overgroup embedding, Boolean maximal ideals, and first-variation / measured-cost separation: [C694](../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence), [C711](../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope), [C746](../claims/Yin_C_A0746_v1.md#decision-reviewed-embedding), [C763](../claims/Yin_C_A0763_v1.md#decision-reviewed-coset-elimination), [C775](../claims/Yin_C_A0775_v1.md#decision-reviewed-radical), [C788](../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals)–[C790](../claims/Yin_C_A0790_v1.md#decision-reviewed-detection), [C797](../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap), [C822](../claims/Yin_C_A0822_v1.md#decision-reviewed-central-descent), [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation)–[C831](../claims/Yin_C_A0831_v1.md#decision-partial-review), [C900](../claims/Yin_C_A0900_v1.md#decision-reviewed-central-extension)–[C901](../claims/Yin_C_A0901_v1.md#decision-reviewed-local-deletion), [C1117](../claims/Yin_C_A1117_v1.md#decision-reviewed-commutative-graphs)–[C1122](../claims/Yin_C_A1122_v1.md#decision-reviewed-two-graphs), [C1150](../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders), [C1153](../claims/Yin_C_A1153_v1.md#decision-reviewed-finite-parameters), [C1194](../claims/Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part)–[C1202](../claims/Yin_C_A1202_v1.md#reading-a-graph), [C1230](../claims/Yin_C_A1230_v1.md#decision-reviewed-cell-states), [C1359 v2](../claims/Yin_C_A1359_v2.md#consequences), [C1368](../claims/Yin_C_A1368_v1.md#statement)–[C1369](../claims/Yin_C_A1369_v1.md#graphs-with-abelian-directions), [C1373](../claims/Yin_C_A1373_v1.md#statement)–[C1374](../claims/Yin_C_A1374_v1.md#statement), [C1384](../claims/Yin_C_A1384_v1.md#restriction-and-cyclic-intervals)–[C1390](../claims/Yin_C_A1390_v1.md#statement), and [C1402](../claims/Yin_C_A1402_v1.md#the-analytic-question).
