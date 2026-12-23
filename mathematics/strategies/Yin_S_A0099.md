---
author: Yin
---
# Comultiplication-balanced matrix functionals, first-order scalar-derivation vanishing, and rank-one boundary quantization

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#coordinate-free-common-core) | Couple the two-tensor coarse-versus-diagonal comultiplication balance of C840 and integer rank quantization in $\mathcal F(\ell^2(G))$ (C1057) with the first-order scalar-derivation upper-triangular defect $\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)$ (L160, L162, and L163) under open milestone `(N1)`. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test Touchstones `T1` ($F(G)\subseteq\overline{\mathbb Q}$) and `T4` (rank-one right-commutator boundary exclusion over $\overline{F(G)}$) on finitely presented torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups and the universal two-generator group $V_*$. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Test whether canonical group comultiplication and torsion-freeness force vanishing of the first-order scalar differential span $\mathrm dF(G)$ and exclude rank-one commutator boundaries $\sum_s[\rho_s,T_s]=\xi\otimes\bar\eta$ on finitely generated torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |
| disposition | active |
| priority | Primary active subroute under Yin_S_A0050 for open milestone `(N1)` and Touchstones `T1` (consolidated here after Yin_S_A0024 paused) and `T4` (paired directly with sibling Yin_S_A0072): test whether the coarse-versus-diagonal comultiplication identity $\mathcal V_\beta^{\mathrm{coarse}}=\mathcal V_\beta^{\mathrm{diag}}$ (C840) forces $\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)=0$ ($F(G)\subseteq\overline{\mathbb Q}$ via C1047 and C1055) and combines with ordinary-rank-preserving bounded $*$-regular boundary approximation (C1057) to exclude rank-one right-commutator outputs on torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0054](Yin_S_A0054.md#route) | C834 and C835 prove that bounded-complexity rank and vertex-trace tests admit fractional extreme alternative traces, whereas C840 locks uniquely onto the canonical group trace $\tau_G$ via a single positive-scale equality between coarse and diagonal tensor representations. |
| feedback | [Yin_S_A0098](Yin_S_A0098.md#route) | C1054–C1057 identify the first-order scalar lifting obstruction of finite-rank commutator cycles with $\mathbb C\cdot\mathrm dF(G)$ and approximate any boundary $\sum_s[\rho_s,T_s]=F$ in trace norm inside the bounded $*$-regular closure of $\overline{F(G)}G$ while preserving every ordinary integer rank. |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#route) | Consolidates determinant-free single-group tests of $\mathrm dF(G)=0$ ($F(G)\subseteq\overline{\mathbb Q}$, feeding $\overline{\mathbb Q}\rightarrow\mathbb C$ transfer of strong-Atiyah rank lattices without Lück's determinant bound $D(G)$) following the pause of Yin_S_A0024. |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Supplies the equivalence between division-ring structure of $D_G$ and absence of rank-one right-commutator sums $\sum_{s\in S}[\rho_s,T_s]=\xi\otimes\bar\eta$ on a fixed finite marking (C131 v4 and C157 v1). |

## Breakthrough Target and Mechanism

Within the coordinate-free matrix-functional core of [L163](../ledger/Yin_L_A0163_v1.md#definition-submodular-matrix-functionals), any mechanism addressing `A0004` or `A0001` must bypass the fractional extreme alternative traces of [C834](../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) by using properties exclusive to the canonical regular representation $\ell^2(G)$:
1. **Comultiplication balance versus first-order scalar differentials (Touchstone `T1`):**
   By [C1047](../claims/Yin_C_A1047_v1.md#decision-reviewed-first-order), [C1048](../claims/Yin_C_A1048_v1.md#decision-reviewed-scalar-differentials), and [L163 Proposition 2](../ledger/Yin_L_A0163_v1.md#proposition-unification-and-defect-limits), algebraicity of the minimal group rank field $F(G)\subseteq\overline{\mathbb Q}$ is equivalent to vanishing of the upper-triangular defect $\Delta_{\operatorname{rk}_{\tau_G}}(X,X;\partial X)=0$ across all matrices for a single derivation $\partial\in\mathrm{Der}_{\overline{\mathbb Q}}(\mathbb C)$, equivalently vanishing of the bilinear kernel span $\sum_i\langle A_i\xi,\eta\rangle\,\mathrm dc_i$ ($\xi\in\ker X,\ \eta\in\ker X^*$) or nearby algebraic-parameter approximation of finite Hilbert-vector lists preserving marked translations ([C1055](../claims/Yin_C_A1055_v1.md#decision-reviewed-vector-incidence)).
   Couple this test with the two-tensor coarse-versus-diagonal group identity $\mathcal V_\beta^{\mathrm{coarse}}=\mathcal V_\beta^{\mathrm{diag}}$ of [C840](../claims/Yin_C_A0840_v1.md#decision-reviewed-trace-test) (whose difference carries positive word weights multiplying $|\sigma(g)|^2(1-|\sigma(g)|^2)$) to test whether canonical group-basis translations force $\mathrm dF(G)=0$ without assuming $D(G)\ge 0$.
2. **Quantized ordinary operator rank over $\overline{F(G)}$ (Touchstone `T4`):**
   Unlike abstract tracial projections whose trace can take fractional values, the finite-rank ideal $\mathcal F(\ell^2(G))$ (defined via the usual trace $\operatorname{Tr}$ on $\mathcal B(\ell^2(G))$) carries unnormalized integer operator ranks in $\mathbb Z_{\ge 0}$.
   By [C1057](../claims/Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation), any putative rank-one right-commutator witness $\sum_{s\in S}[\rho_s,T_s]=\xi\otimes\bar\eta$ approximates in trace norm to an exact equation in the algebraic vector-space tensor product of bounded elements of the $*$-regular closure of $kG$ ($k=\overline{F(G)}$), preserving every ordinary integer rank of $T_s$ and the rank-one output (forcing zero product of its two output factors).

## Central Obstruction and Key Open Points

1. **Exponential precision decay of the two-tensor trace identity:**
   In [C840](../claims/Yin_C_A0840_v1.md#decision-reviewed-trace-test), exact equality $\mathcal V_\beta^{\mathrm{coarse}}=\mathcal V_\beta^{\mathrm{diag}}$ characterizes $\tau_G$, whereas finite-precision approximations admit exponentially small word-weight deviations realized by `C834` and `C835`; extracting an exact constraint on $\langle A_i\xi,\eta\rangle$ requires differentiating or pairing at the exact regular Hilbert-space level rather than passing through bounded-complexity moment truncations.
2. **Discontinuity of first-order scalar derivations in Hilbert–Schmidt topology:**
   By [C1056](../claims/Yin_C_A1056_v1.md#decision-reviewed-orbit-cycles), trace-class commutator cycles are Hilbert–Schmidt limits of finite complex combinations of closed site-pair paths that lift trivially before the first-order scalar quotient, so any nontrivial $\mathrm dF(G)$ obstruction lives strictly in the algebraic/trace-norm gap and cannot be bounded by Hilbert–Schmidt continuity alone.
3. **The weight in the adjoint estimate and the trace of a boundary.**
   [C1352](../claims/Yin_C_A1352_v1.md#decision-reviewed-weighted-translations) adapts [BMM26, §4](../audits/literature/BMM26/Yin_U001.md#the-variational-argument-in-4) at a large exponent.
   The weighted conjugations of right translations agree after compression by the extremal map.
   The weighted trace of a boundary vanishes if the ranges of every input and its adjoint lie in the range of the optimizing operator.
   C1057 gives no such inclusion.
   The ordinary trace pairing with equivariant tests vanishes on all boundaries, even a hypothetical rank-one boundary.
   On the original marking of \(V_*\), [C1354](../claims/Yin_C_A1354_v1.md#decision-reviewed-universal-cutoff) forces two local eigenvalues of \(1/2\) and an exponentially growing scalar cutoff error for all optimal choices in one example.
   With the reciprocal squared weight, the array of independently translated trace tests determines the boundary.
   [C1353](../claims/Yin_C_A1353_v1.md#decision-reviewed-weighted-arrays) shows why summing on an infinite cyclic subgroup loses finite rank even for a single rank-one output.
   Adding a cycle to the tuple preserves that output.

## Next Discriminating Step and Decision Conditions

1. **Test `C1055` algebraic-parameter vector approximation against `C840` diagonal invariance (`T1`).**
   Take a minimal rational-pencil kernel pair $(\xi,\eta)\in\ker X\times\ker X^*$ over $\mathbb CG$ ($X=\sum_i A_i c_i$, $A_i$ over $\mathbb QG$) and test whether the coarse-versus-diagonal group action forces $\sum_i\langle A_i\xi,\eta\rangle\,\mathrm dc_i=0$ on torsion-free (or general discrete) groups, or construct an explicit group presentation where a coordinate of $\xi$ stays at positive distance from all nearby $\overline{\mathbb Q}$-parameter solutions (`C1055`).
2. **Test zero-product output factors of `C1057` on torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups (`T4`).**
   Combine the exact bounded $*$-regular tensor boundary $\sum_{s\in S}[\rho_s,T_s]=u\otimes v$ ($uv=0$ over $k=\overline{F(G)}$) of `C1057` with the common-orbit Kneser stabilizer correction of [Yin_S_A0072](Yin_S_A0072.md#route) ([L131](../ledger/Yin_L_A0131_v1.md)) and the amenable $C^*_r(G)$-assembly pinch of [Yin_S_A0010](Yin_S_A0010.md#route).
3. **Correct the local compression by a boundary.**
   For the range projection \(P\) and the projection \(e_J\) onto the identity site, seek a finite-rank orthogonal projection \(L\) and a finite \(b\) such that
   \[
        |\operatorname{Tr}(A(Pe_JP-L))|\le b\max_s\|[A,\rho_s]\|
   \]
   for every finite-rank \(A\).
   [C1355](../claims/Yin_C_A1355_v1.md#decision-reviewed-local-correction) gives an exact trace-class correction under this condition and a finite-rank correction on the examples of C1354.
   Can the finite equations defining the original kernel give \(L\) and this bound without a prior orthonormal basis of translates?
   For a group factor the unrestricted distance to rank \(n\) modulo boundaries is exactly \(|\tau(P)-n|\), so a change of topology alone supplies no rank estimate.

## Evidence Pointers

- Coordinate-free submodular matrix functionals, upper-triangular defect limits, and graded touchstones `T1`/`T4`: [L163](../ledger/Yin_L_A0163_v1.md#definition-submodular-matrix-functionals).
- First-order scalar-derivation maximality, kernel differential span $\mathrm dF(G)$, finite-rank cycle lifting, and ordinary-rank-preserving boundary approximation: [C1047](../claims/Yin_C_A1047_v1.md#decision-reviewed-first-order)–[C1049](../claims/Yin_C_A1049_v1.md#decision-reviewed-extreme-chain) ([L160](../ledger/Yin_L_A0160_v1.md)) and [C1054](../claims/Yin_C_A1054_v1.md#decision-reviewed-cycle-differentials)–[C1057](../claims/Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation) ([L162](../ledger/Yin_L_A0162_v1.md)).
- Two-tensor canonical-trace test versus fractional extreme amalgam competitors and rank-one commutator criteria: [C131 v4](../claims/Yin_C_A0131_v4.md#statement), [C157 v1](../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one), [C834](../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests), [C835](../claims/Yin_C_A0835_v1.md#decision-reviewed-exact-observations), and [C840](../claims/Yin_C_A0840_v1.md#decision-reviewed-trace-test).
