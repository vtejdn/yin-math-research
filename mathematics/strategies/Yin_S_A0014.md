---
author: Yin
---
# Edge-filtration descent across Higman–Chiodo HNN towers for universal finitely presented torsion-free groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Unpack the explicit finite HNN and amalgamated benign-subgroup tower building Chiodo's universal finitely presented torsion-free group $U$ ($U\hookrightarrow V_*$ already filtration-preserving by C561), isolate the first stage escaping known sofic/separable edge descent, and test edge condition `(H)` via symmetric Sylvester–KVV resolvent and cotangent invariants. |

## Route

| Field | Value |
| --- | --- |
| parent | [Graph-of-groups permanence, cyclic amalgamation, and scaling HNN localization](Yin_S_A0002.md#route) |
| disposition | active |
| priority | Sole active `A0004` tower-decomposition child under Yin_S_A0002 (with Yin_S_A0051 completed and relation-Jacobian routes Yin_S_A0069 and Yin_S_A0052 staged in reserve): explicitly unpack Chiodo's finite HNN and amalgam tower for $U$ (`Chi14` Theorem 3.9 and C413) to write down the first non-retractive benign free-edge step $(G_{j_*},C_{j_*})$ escaping C454, C399, C382 v9, and C1347 v2, and test condition `(H)` (C398) there via C1131 coset Gram comparisons and L163 conditional increments $\mathcal V_\beta(C\mid S)$ (Touchstone `T2`). |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0030](Yin_S_A0030.md#route) | C561 Theorem (2) already establishes filtration equality across the outer representation-killing amalgam $U\hookrightarrow V_*=V(U)$, localizing the entire `A0004` graph-permanence gap inside the finite HNN/amalgam tower constructing $U$. |
| feedback | [Yin_S_A0051](Yin_S_A0051.md#route) | Completed symmetric ascending-HNN two-window bounds and reduced graph laws (C836, C838, and C839) together with boundary-free Chebyshev GNS ball vacuum recovery (L110 v6 Proposition 3). |
| feedback | [Yin_S_A0069](Yin_S_A0069.md#route) | Tests singular-inverse kernel transport and relation-Jacobian factorization across $R_{\mathbb CG}$ (L127) under open milestone `(N2)`. |
| feedback | [Yin_S_A0052](Yin_S_A0052.md#route) | Supplies KVV upper-triangular cotangent and $\mathcal B(\ell^2(G))/\mathcal F(\ell^2(G))$ Fox–Sylvester comparisons (C841–C843 and L163 Proposition 2) across HNN conjugacy relations. |

## Breakthrough Target and Mechanism

This substrategy of [Yin_S_A0002](Yin_S_A0002.md#route) targets the specific finite-presentation architecture underlying [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) ($\mathsf A_{\mathrm{fp}}$) rather than treating $U$ and $V_*$ merely as black-box $\mathcal S_{\mathrm{fa}}(G)$ groups:
1. **Complete reduction from $V_*$ to the internal Higman–Chiodo tower of $U$ ([C413](../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), [C561](../claims/Yin_C_A0561_v1.md#the-subgroup-filtrations)):**
   In [C561](../claims/Yin_C_A0561_v1.md#statement), the representation-trivial two-generator overgroup $V_*=A*_C B$ ($A=(U*P)*\langle a\rangle$, $B=P'*\langle b\rangle$, $C$ free of rank $n+10$) already satisfies filtration equality $\Lambda(V_*)=\Lambda(U)$ and $D_U=R_U\Longrightarrow D_{V_*}=R_{V_*}$ because $P,P'$ are two-loop graphs of infinite cyclic groups.
   Meanwhile, Chiodo's universal finitely presented torsion-free group $U$ (`Chi14` Theorem 3.9, as used in [C413](../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words)) is built from finitely generated free groups by a **finite tower** $G_0\le G_1\le\cdots\le G_N=U$ of explicit amalgamated free products and HNN extensions over benign finitely generated edge subgroups encoding recursive root-closure rules $w^n\mapsto w$.
2. **Stage-by-stage edge-support localization ([C382 v9](../claims/Yin_C_A0382_v9.md#graphs-and-their-two-coefficient-choices), [C398](../claims/Yin_C_A0398_v1.md#coefficients-and-edge-supports), [C454](../claims/Yin_C_A0454_v1.md#statement), [C1347 v2](../claims/Yin_C_A1347_v2.md#decision-reviewed-tree-products)):**
   At every step $G_j\mapsto G_{j+1}$ where $G_j$ remains sofic with amenable edge $C_j$ (`C454`), virtually locally indicable (`C399` and `C1347 v2`), or profinitely separable at $C_j$ with $D_{G_j}\cap U_{C_j}=D_{C_j}$ (`C382 v9`), integer matrix ranks and complete deletion pass upward unconditionally.
   Any failure of `A0004` must therefore originate at the **first concrete step $j_*$** where $G_{j_*}$ satisfies complex strong Atiyah ($D_{G_{j_*}}=R_{G_{j_*}}$ is a division ring) yet an incident benign edge $C_{j_*,i}\le G_{j_*}$ violates $D_{G_{j_*}}\cap U_{C_{j_*,i}}=D_{C_{j_*,i}}$ (equivalently, violates condition `(H)` $s(\mathbb E_{C_{j_*,i}}(p))\in M_k(D_{C_{j_*,i}})$ of `C398`).
3. **Symmetric Sylvester–KVV probe at the critical benign edge ([L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture)):**
   Because $G_{j_*}$ is an explicit finitely presented intermediate group with known HNN/Turing-machine normal forms (rather than an arbitrary unpresented group), apply the microstate-free Chebyshev GNS ball vacuum recovery $\Pi_{\tau_{G_{j_*}}}^{(k)}(\Lambda)$ and KVV bimodule derivations of [L110 v6 Propositions 2–4](../ledger/Yin_L_A0110_v6.md#proposition-kvv-cotangent-identification) directly to test whether $D_{G_{j_*}}\cap U_{C_{j_*,i}}=D_{C_{j_*,i}}$ holds across the explicit benign edge structure of `Chi14`.

## Central Obstruction and Key Open Points

1. **Free-edge nonamenability versus nonsofic intermediate vertices:**
   Higman benign-subgroup embeddings typically amalgamate or conjugate nonabelian free edge subgroups $C_j\cong F_r$ across multi-letter HNN layers: once an intermediate vertex $G_j$ embeds a nonsofic torsion-free quotient (such as the finitely presented nonsofic witnesses of [C590](../claims/Yin_C_A0590_v1.md#statement)), `C454` fails both because $G_j$ is nonsofic and because $C_j\cong F_r$ is nonamenable, while finite-dimensional character detection ([C808](../claims/Yin_C_A0808_v1.md#statement)) vanishes once representation-killing relations enter.
2. **Retraction versus non-retraction benign edges:**
   Whenever an incident edge $C_{j,i}\le G_j$ admits a group retraction $G_j\twoheadrightarrow C_{j,i}$ (as in `C413`'s free-list HNN steps and `C561`'s outer amalgam after killing $Q$), $D_{G_j}\cap U_{C_{j,i}}=D_{C_{j,i}}$ often simplifies via augmentation or retract projections; isolating the exact non-retractive benign step in `Chi14` Theorem 3.9 is essential before attempting general intersection bounds.

## Next Discriminating Step and Decision Conditions

1. **Decompose the finite Higman–Chiodo presentation tower of $U$ into explicit `(vertex, edge)` steps.**
   Audit the exact HNN/amalgam layers of `Chi14` Theorem 3.9 (starting from [C413](../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words)), classify which steps admit retractions, separable cores (`C382 v9`), or locally indicable/sofic descent (`C399`, `C454`), and write down the minimal explicit critical step $(G_{j_*},C_{j_*})$ where `(H)` is currently open.
2. **Test condition `(H)` on $(G_{j_*},C_{j_*})$ via `C1131` and trigger reserve `Yin_S_A0069` if needed:**
   With [Yin_S_A0051](Yin_S_A0051.md#route) completed (`C836`–`C839` and `C844`), use the explicit presentation of $(G_{j_*},C_{j_*})$ directly as Touchstone `T2` ([L163](../ledger/Yin_L_A0163_v1.md#refined-axioms-milestones-and-touchstones)) intermediate between $G_{\mathrm{sc}}$ and black-box $V_*$, testing edge-coset column Gram comparisons ([C1131](../claims/Yin_C_A1131_v1.md#decision-reviewed-coset-comparison) in [Yin_S_A0002](Yin_S_A0002.md#route)) first and reopening staged relation-Jacobian transport in [Yin_S_A0069](Yin_S_A0069.md#route) once $(G_{j_*},C_{j_*})$ is written down explicitly; pause or narrow only if $(G_{j_*},C_{j_*})$ reduces without structural simplification to a representation-trivial black-box vertex equivalent to $V_*$.

## Evidence Pointers

- Universal finitely presented torsion-free group $U$ and representation-trivial reduction $U\hookrightarrow V_*$: [C413](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit), [C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations), and [C590](../claims/Yin_C_A0590_v1.md#statement).
- Graph-of-rings localization, intersection rings, reduced tracial graph laws, and edge-filtration summation: [C382 v9](../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel), [C398](../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization), [C399](../claims/Yin_C_A0399_v1.md#graphs-of-groups), [C417](../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations), [C454](../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent), [C808](../claims/Yin_C_A0808_v1.md#statement), and [C839](../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law).
- Coordinate-free conditional increments $\mathcal V_\beta(C\mid S)$, upper-triangular defects $\Delta_{\mathcal V}$, Chebyshev GNS ball vacuum recovery, and singular-inverse kernel transport: [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture), [L127](../ledger/Yin_L_A0127_v1.md), and [L163](../ledger/Yin_L_A0163_v1.md#definition-submodular-matrix-functionals).
