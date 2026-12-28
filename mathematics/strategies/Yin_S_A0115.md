---
author: Yin
---
# Amenable finite-index Tamari-Ore crossed-product descent and anti-invariant skew-Euclidean width bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0002_v2](../tasks/Yin_T_A0002_v2.md#contract) | Test complex domain structure on finitely generated torsion-free amenable groups of finite abelianization beyond elementary amenability and virtual local indicability (`G_{\mathrm{test}}(\mathcal B)` in `C2169 v2`) by descending through finite-index normal subgroups (`N\triangleleft_2 H`, `D_{\mathbb C}(N)=\operatorname{Frac}(\mathbb C[N])`) to the involutive Tamari--Ore unit equation `\alpha_t(v)n_0 v=1` and its anti-invariant skew-Euclidean width-zero bottleneck `w_\eta(v)=0` (`C2169 v2`). |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Resolve complex strong Atiyah on torsion-free amenable finite-index extensions over locally indicable or elementary-amenable normal subgroups via equivalence with skew-field division closure `D_{\mathbb C}(H)` across index-two Tamari--Ore towers (`C513` and `C2169 v2`). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Dedicated finite-index crossed-product subroute under Yin_S_A0010 for third-priority A0002 v2 (complementing single-group product-table, comultiplication-slice, and projection-DPP covolume bounds in Yin_S_A0010): test the anti-invariant Case 2 unit equation $\alpha_t(v)n_0 v=1$ with zero height width $w_\eta(v)=0$ in the skew Euclidean principal ideal domain $D_{\mathbb C}(K_0)[c^{\pm 1};\operatorname{Ad}_c]$ (`C2169 v2`) across the two index-2 steps above $G_1\triangleleft_4 G_{\mathrm{test}}(\mathcal B)$, pairing `C1098` Baum--Connes denominator singularity $0\in\sigma_{C_r^*(N)}(b_0^*b_0)$ with `C2168 v2` torsion-free determinant-entropy bounds. |
| parent | [Yin_S_A0010](Yin_S_A0010.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0010](Yin_S_A0010.md#route) | Separates finite-index Tamari--Ore crossed-product induction and the non-elementary benchmark tower $G_1\triangleleft_4 G_{\mathrm{test}}(\mathcal B)$ (`C2169 v2` and `L173 v2`) from single-group least-support product-table and projection-DPP determinant bounds (`C1092`, `C2165 v2`, and `C2168 v2`), while consuming `C1098` Baum--Connes projection trace integrality and `C2168 v2` denominator covolume bounds. |

## Breakthrough Target and Mechanism

1. **Index-two Tamari--Ore crossed-product equivalence and $(\eta,\eta\circ\alpha_t)$ height dichotomy (`C2169 v2 Part 1`, `Lin06 U001`, `C513`, `C1098`).**
   Whenever a countable torsion-free amenable group $H$ contains an index-two normal subgroup $N\triangleleft_2 H$ ($H=N\sqcup tN$, $t^2=n_0\in N\setminus\{1\}$, $\alpha_t(n)=tnt^{-1}$) for which $D_{\mathbb C}(N)$ is already a skew field, Følner Ore localization ([Lin06 U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization)) and positive-definite Artinian regularity identify $D_{\mathbb C}(N)=\operatorname{Frac}(\mathbb C[N])$ and $D_{\mathbb C}(H)=D_{\mathbb C}(N)\oplus t D_{\mathbb C}(N)$, collapsing zero-divisor existence in $\mathbb C[H]$ to the single involutive unit equation $\alpha_t(v)n_0 v=1$ in $D_{\mathbb C}(N)^\times$ ([C2169 v2 (1)](../claims/Yin_C_A2169_v2.md#statement)).
   Every putative nontrivial projection $e=e_++te_-\in D_{\mathbb C}(H)\cap\mathcal N(H)$ has trace $\tau_H(e)=1/2$ and clears any common right Ore denominator $0\ne b_0\in\mathbb C[N]$ to $eb_0\in\mathbb C[H]$ with $0\in\sigma_{C_r^*(N)}(b_0^*b_0)$ by [C1098 (1)](../claims/Yin_C_A1098_v1.md#projections-and-finite-sets-of-cosets).
   Whenever $N$ admits a surjection $\eta\colon N\twoheadrightarrow\mathbb Z$, Case 1 ($\psi=\eta+\eta\circ\alpha_t\ne 0$) rules out zero divisors unconditionally when $\psi_0(n_0)$ is odd and reduces even $\psi_0(n_0)$ to $b_1(H)>0$ via [C513 (1)](../claims/Yin_C_A0513_v1.md#statement), isolating the sole $b_1(H)=0$ bottleneck to Case 2 ($\eta\circ\alpha_t=-\eta$), where $\eta(n_0)=0$, $K_0=\ker\eta\triangleleft H$, and every solution satisfies zero $\eta$-width $w_\eta(v)=d_\eta^+(v)-d_\eta^-(v)=0$ in the skew Euclidean principal ideal domain $R_c=D_{\mathbb C}(K_0)[c^{\pm 1};\operatorname{Ad}_c]$ ([C2169 v2 (2)](../claims/Yin_C_A2169_v2.md#statement)).
2. **Non-elementary torsion-free amenable benchmark $G_{\mathrm{test}}(\mathcal B)$ escaping elementary-amenable quotients and virtual local indicability (`C2169 v2 Part 2`, `C776`, `Lin93 U001`).**
   For any finitely generated torsion-free non-elementary amenable group $\mathcal B$ and Promislow's virtually abelian group $P$ ([C776](../claims/Yin_C_A0776_v1.md#the-fourteen-labels), $\lvert P^{\mathrm{ab}}\rvert=16$, $T\cong\mathbb Z^3\triangleleft_4 P$), the wreath benchmark $G_{\mathrm{test}}(\mathcal B)=P\wr((\mathcal B\times\mathcal B)\rtimes_\chi P)$ is finitely generated, torsion-free, amenable, non-elementary amenable, not virtually locally indicable, and has every homomorphism into any torsion-free elementary amenable group vanish identically on its entire wreath base $\bigoplus_{q\in Q_0}P_q$ ([C2169 v2 Part 2](../claims/Yin_C_A2169_v2.md#statement)).
   Whenever $\mathcal B$ is locally indicable, its index-$4$ normal subgroup $G_1=(\bigoplus_{q\in Q_0}P_q)\rtimes((\mathcal B\times\mathcal B)\rtimes T)\triangleleft_4 G_{\mathrm{test}}(\mathcal B)$ has $D_{\mathbb C}(G_1)$ a skew field (via [Lin93 U001](../audits/literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) and [C513 (1)](../claims/Yin_C_A0513_v1.md#statement)), reducing domain structure on $G_{\mathrm{test}}(\mathcal B)$ to two successive index-$2$ Tamari--Ore steps $G_1\triangleleft_2 G_2\triangleleft_2 G_{\mathrm{test}}(\mathcal B)$.

## Central Obstruction and Key Open Points

1. **Noncommutative zero-width fractions $v=a_0 b_0^{-1}$ of positive polynomial degree in $R_c=D_{\mathbb C}(K_0)[c^{\pm 1};\operatorname{Ad}_c]$.**
   On Promislow's virtually abelian group $P$ alone, $K_0\cong\mathbb Z^2$ is abelian so commutative factor comparison in $\mathbb C[K_0][c^{\pm 1};\operatorname{Ad}_c]$ excludes $\alpha_t(v)n_0 v=1$; in $G_1\triangleleft_4 G_{\mathrm{test}}(\mathcal B)$ (where $T\cong\mathbb Z^3$ still supplies three independent heights $\eta\colon G_1\twoheadrightarrow\mathbb Z$ flipped or preserved by $P/T\cong(\mathbb Z/2\mathbb Z)^2$), the kernel $K_0=\ker\eta$ contains non-abelian wreath-base and $\mathcal B\times\mathcal B$ factors, permitting coprime fractions $v=a_0 b_0^{-1}$ with $\deg_c^+(a_0)-\deg_c^-(a_0)=\deg_c^+(b_0)-\deg_c^-(b_0)=d\ge 1$ and $w_\eta(v)=0$.
2. **Primary-source audit boundary for explicit locally indicable non-elementary $\mathcal B$ (`maintenance.md`).**
   While [C2169 v2](../claims/Yin_C_A2169_v2.md#statement) establishes all properties of $G_{\mathrm{test}}(\mathcal B)$ universally in $\mathcal B$, unconditional Claim-level instantiation of an explicit non-elementary locally indicable torsion-free amenable group $\mathcal B$ (and left-orderable amenable clearance) awaits the primary-source audit recorded in `mathematics/maintenance.md` ([L173 v2](../ledger/Yin_L_A0173_v2.md#amenable-finite-index-tower-and-benchmark)).

## Next Discriminating Step and Decision Conditions

1. **Test skew-Euclidean coprime degree-$d$ descent on $\alpha_t(v)n_0 v=1$ in $R_c=D_{\mathbb C}(K_0)[c^{\pm 1};\operatorname{Ad}_c]$ across $G_1\triangleleft_2 G_2\triangleleft_2 G_{\mathrm{test}}(\mathcal B)$ (`C2169 v2`, `C1098`, `C2168 v2`).**
   In rolling `D`, write a right-coprime solution $v=a_0 b_0^{-1}$ ($a_0,b_0\in R_c$, $a_0 R_c+b_0 R_c=R_c$, $\deg_c^-(b_0)=\deg_c^-(a_0)=0$, $\deg_c^+(b_0)=\deg_c^+(a_0)=d\ge 0$) of $\alpha_t(a_0)\alpha_t(b_0)^{-1}n_0 a_0 b_0^{-1}=1$: first decide $d=0$ ($v\in D_{\mathbb C}(K_0)^\times$ inside $K_0\triangleleft H$, where iterating across the three $T\cong\mathbb Z^3$ height coordinates pushes $v$ down into $(\bigoplus_{q\in Q_0}P_q)\rtimes(\mathcal B\times\mathcal B)$), and for $d\ge 1$ test whether unique up-to-similarity irreducible factorization in the skew Euclidean principal ideal domain $R_c$ paired with $0\in\sigma_{C_r^*(N)}(b_0^*b_0)$ (`C2169 v2 (1)`) and the torsion-free determinant-entropy gap $\mathcal P_N\ge -a\log a+\frac{a}{172800}$ (`C2168 v2 (3)`) forces $d=0$ or isolates an explicit zero-divisor candidate on $G_{\mathrm{test}}(\mathcal B)$.
2. **Curtailment and reallocation rule.**
   If $d\ge 1$ skew-Euclidean similarity classes over $D_{\mathbb C}(K_0)$ absorb both $\alpha_t(v)n_0 v=1$ and $0\in\sigma_{C_r^*(N)}(b_0^*b_0)$ without bounding $d$, pause `Yin_S_A0115` at that noncommutative similarity barrier and concentrate `A0002` work on the direct two-support product-table and comultiplication-slice equations of [Yin_S_A0010](Yin_S_A0010.md#route).

## Evidence Pointers

- Index-two Tamari--Ore unit equation, $(\eta,\eta\circ\alpha_t)$ height valuation and skew-Euclidean width-zero dichotomy, and $G_{\mathrm{test}}(\mathcal B)$ non-elementary benchmark schema: [C2169 v2](../claims/Yin_C_A2169_v2.md#decision-reviewed-tamari-ore-dichotomy) ([R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v2-finding)), [L173 v2](../ledger/Yin_L_A0173_v2.md#amenable-finite-index-tower-and-benchmark), and [Lin06 U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization).
- Finite-abelianization subgroup reduction, Promislow's virtually abelian group, elementary-amenable skew-field closure, Baum--Connes projection trace integrality, and all-rank torsion-free amenable determinant-entropy bounds: [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios), [C1098](../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets), [C2165 v2](../claims/Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy), [C2168 v2](../claims/Yin_C_A2168_v2.md#decision-reviewed-dpp-covolume), and [Lin93 U001](../audits/literature/Lin93/Yin_U001.md#lin93-u001).
