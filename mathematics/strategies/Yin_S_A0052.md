---
author: Yin
---
# Regularized bimodule Fox–Sylvester elimination across unit-circle adjoint poles

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) | Resolve Milestone `(M2)` symmetrically by proving a regularized or weighted bimodule Fox–Sylvester elimination theorem compressing finite-rank right-commutator syzygies on finitely presented group algebras toward $\beta_1^{(2)}(G)$-controlled cotangent rank, or proving an exact unit-circle pole obstruction classification. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Staged under Yin_S_A0050 for Milestone `(M2)`; activate as soon as Yin_S_A0051 fixes the ascending-HNN baseline on $\mathrm{BS}(1,2)$ and $G_{\mathrm{sc}}$, starting with a direct Abel-damping versus rank-leakage probe on the single relation $tbt^{-1}=b^2$. |
| parent | [Yin_S_A0050](Yin_S_A0050.md#route) |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Connects the finite-rank right-commutator characterization of affiliated division closures (C131 v4) and Schatten/compact relaxations (L96) to two-sided Fox presentation syzygies. |

## Breakthrough Target and Mechanism

This substrategy targets Milestone `(M2)` of `Yin_T_A0009_v1` through the conormal-to-cotangent \(\mathcal A\)-bimodule sequence of Axiom `(A5)`:
\[
 \mathcal I/\mathcal I^2\xrightarrow{\;\;d_{\mathrm{Fox}}\;\;}\Omega^1(\mathbb CF_n)\otimes_{\mathbb CF_n\otimes\mathbb CF_n^{\mathrm{op}}}(\mathcal A\otimes\mathcal A^{\mathrm{op}})\longrightarrow\Omega^1(\mathcal A)\longrightarrow 0.
\]
For a finitely presented group \(G=\langle x_1,\dots,x_n\mid r_1,\dots,r_m\rangle\), evaluating \(\Omega^1(\mathbb CG)\) in a target \(\mathbb CG\)-bimodule \(\mathcal B\) translates each relator \(r_i=1\) into the exact Fox–Sylvester syzygy \(\sum_{j=1}^n \Phi_{\partial r_i/\partial x_j}(D_j)=0\) on derivations, and dually into the commutator gauge identity \(0=[\rho_{r_i},K_i]=\sum_{j=1}^n[\rho_{x_j},\Psi_{i,j}(K_i)]\) on right-commutator tuples \(\partial_X T=\sum_{j=1}^n[\rho_{x_j},T_j]\) ([C131 v4](../claims/Yin_C_A0131_v4.md#statement)).
Two complementary mechanisms are tested symmetrically:
1. **Abel-damped and spectral-cut bimodule elimination (positive direction):**
   Replace formal inversion of \(\mathrm{id}-\mathrm{Ad}_{\rho_g}\) on \(\mathcal F(\ell^2(G))\) by Abel-regularized bimodule multipliers \(\mathcal J_{g,\eta}:=(\mathrm{id}-(1-\eta)\mathrm{Ad}_{\rho_g})^{-1}=\sum_{q=0}^\infty(1-\eta)^q\mathrm{Ad}_{\rho_g}^q\) (\(\eta\downarrow 0\)) paired against finite-rank or dual-cone test witnesses \(R\in\mathcal F(\ell^2(G))\), testing whether compatibility with \(\partial_X T\in\mathcal F(\ell^2(G))\) cancels the \(\eta\downarrow 0\) pole residue at \(1\in\sigma(\mathrm{Ad}_{\rho_g})\) and compresses effective generator variations to rank controlled by \(\beta_1^{(2)}(G)\).
2. **Spectral-concentration rank-blowup classification (obstruction direction):**
   Characterize the exact Fox-matrix entries \(f_{ij}=\partial r_i/\partial x_j\in\mathbb CG\) for which every admissible finite-rank-preserving or Schatten-bounded bimodule elimination operator solving \(T_j\mapsto T_j-\Psi_{i,j}(K_i)=0\) diverges in rank or operator ideal norm, classifying the boundary between free-factor eliminations and unit-circle spectral-pole obstructions ([L96](../ledger/Yin_L_A0096_v1.md)).

## Central Obstruction and Key Open Points

1. **One-sided affiliated invertibility versus two-sided diagonal transport:**
   In \(Z^1(G;L^0(\mathcal N(G)))\), the Fox derivative of \(tbt^{-1}b^{-2}\) along \(b\) is \(t-(1+b)\) (left action only), where \(t-1-b\) or \(1-b\) is invertible in \(L^0(\mathcal N(G))\) ([PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001)).
   In the two-sided bimodule \(\mathcal F(\ell^2(G))\), eliminating the \(b\)-commutator from \([\rho_t,T_t]+[\rho_b,T_b]\in\mathcal F(\ell^2(G))\) requires solving \(\rho_t K\rho_{t^{-1}}-\rho_b K-K\rho_b=T_b\) inside \(\mathcal B(\ell^2(G))\) (or modulo \(\mathcal F(\ell^2(G))\)), whose two-sided symbol on \(L^2(\mathbb T)^2\) vanishes along the curve \(z_1 z_2=(z_1+z_2)^2\) or hits unit-circle spectrum where finite-rank inputs produce infinite-rank outputs.
2. **Admissibility class for non-trivial negative theorems:**
   To satisfy the scope rule of `Yin_T_A0009_v1`, any obstruction theorem must cover all bounded-approximation or spectral-calculus bimodule regularizations preserving finite-rank commutator ranges rather than merely refuting naive geometric-series truncation.

## Next Discriminating Step and Decision Conditions

1. **Explicit two-sided Sylvester equation probe on \(\mathrm{BS}(1,2)\) and \(G_{\mathrm{sc}}\):**
   Test the two-sided operator equation \(\rho_t K\rho_{t^{-1}}-\rho_b K-K\rho_b=T_b\) for a rank-one operator \(R=\xi\otimes\zeta^*\in\mathcal F(\ell^2(G))\) when \([\rho_t,T_t]+[\rho_b,T_b]=R\): determine whether \(\operatorname{Tr}(R^*[\rho_t,\widetilde T_t])\) can be recovered in the \(\eta\downarrow 0\) limit after eliminating \(T_b\) via Abel damping, or exhibit an explicit bounded pair \((T_b,T_t)\) with rank-one sum where every finite-rank-preserving elimination of \(T_b\) fails.
2. **Decision rule:**
   If Abel-damped pairing eliminates \(T_b\) without losing the finite-rank pairing identity, generalize to arbitrary one-relator and finitely presented Fox Jacobians; if a rank-one countermodel obstructs all bounded/compact-approximable bimodule eliminations on \(\mathrm{BS}(1,2)\), formulate and prove the general unit-circle pole obstruction theorem for `(M2)`.

## Evidence Pointers

- Affiliated first cohomology dimension \(\beta_1^{(2)}(G)\) versus amalgamated bimodule derivations: [PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001).
- Finite-rank right-commutator rationality and Schatten-ideal relaxation boundaries: [C131 v4](../claims/Yin_C_A0131_v4.md#decision-prescribed-space), [C_F0067](../claims/Yin_C_F0067_v1.md#canonical-closed-dual-raw-rationality), [KV12-U001](../audits/literature/KV12/Yin_U001.md#kv12-u001), and [L96](../ledger/Yin_L_A0096_v1.md).
