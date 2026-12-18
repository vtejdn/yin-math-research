---
author: Yin
---
# Scalar zero-divisor normality and the amenable C*-assembly spectral pinch

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Resolve complex strong Atiyah on torsion-free amenable groups through its equivalence with scalar zero-divisor absence and the $C^*$-assembly versus Mahler-determinant spectral pinch. |
| [Yin_T_A0002_v2](../tasks/Yin_T_A0002_v2.md#contract) | Resolve the torsion-free amenable complex domain conjecture by triple-commutator normality, square-zero support structure, comultiplication slices, and the amenable $C^*$-assembly quasi-idempotent barrier. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Discharge amenable Ore and rational-kernel-exhaustion criteria by excluding algebraic zero divisors and bounding bounded-closure approximations to nontrivial kernel projections. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Curtail case-by-case $t\ge 6$ pair-table spectral-equality enumerations (C818-C829) and witness-independent single-measure rewritings (C784 and C796); prioritize missing-edge/higher-multiplicity comultiplication slice identities, constant-path-ratio projective shifts (C776), and the amenable $C^*_r(G)$-assembly versus Mahler-determinant pinch (L95) on non-elementary amenable torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups. |

<a id="current-allocation"></a>
## Breakthrough Target and Mechanism

This main strategy governs the torsion-free amenable equivalence `A0001` $\iff$ `A0002` ($\Rightarrow$ `A0003`): any failure on a torsion-free amenable group produces a nonzero algebraic square-zero scalar $D\in\mathcal O_K[G]$ ($D^2=0$) on a finitely generated subgroup with finite abelianization ([C1 v2](../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), [C95 v1](../claims/Yin_C_A0095_v1.md#statement), [C513](../claims/Yin_C_A0513_v1.md#statement)), equivalently a nonnormal solution of $\operatorname{ad}_D^3(D^*)=0$ with infinite linearly independent current orbit $\{T_D^n D\}_{n\ge 0}$ ([C378 v2](../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits)).
Because nonzero two-sided ideals in torsion-free elementary amenable group algebras meet a finitely generated torsion-free nilpotent subgroup nontrivially ([C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection)) and rank-closure equality $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ (yielding $\operatorname{Jac}(D_G)=0$ and rational subprojection agreement of arbitrarily small trace deficit via [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) and [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review)) holds unconditionally across all elementary amenable groups and right-ordered amenable extensions without $\iota(R_G)<\infty$, the open frontier lies on non-elementary amenable torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups, one-sided principal annihilators, and uniform realization-size control.
Two global mechanisms pinch a putative algebraic zero divisor:
1. **Amenable $C^*_r(G)$ assembly versus Mahler-determinant decay ([L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-exploration), [C347 v7](../claims/Yin_C_A0347_v7.md#statement)).**
   The recognizable bounded-closure curve $y_r=\varepsilon_r(\varepsilon_r+a^*a)^{-1}\in\mathcal D_{\mathrm{bdd}}(G)_+$ is pinned at $\|y_r-y_r^2\|_{C^*_r(G)}\equiv 1/4$ by Baum--Connes idempotent-freeness while its trace decays as $\tau_G(y_r-y_r^2)=O(1/|\log(1-r)|)\rightarrow 0$.
2. **Product-table conditional-expectation and mate-graph exclusions ([C795](../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests), [C801](../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent), [C817](../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs)).**
   Amenability forces the squared norms of centered row and column conditional expectations on any positive product law to sum to at least $1$, and completeness of both mate graphs forces polynomial growth and torsion unconditionally (`C817`).

## Central Obstruction and Key Open Points

Noncanonical prime augmented $*$-algebras ([L87 v2](../ledger/Yin_L_A0087_v2.md#regular-ranks)) and the separated prime-quotient versus $\ell^1$-regular square-zero models on a finite-abelianization virtually abelian group ([C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models)) show that finite trace, idempotent integrality, and finite trace moments coexist with $D^2=0$ unless the canonical group comultiplication $\Delta(D)=\sum_g D_g g\otimes g$ and finite support are coupled simultaneously.
Similarly, twisted constant-path-ratio projective shifts on the fourteen-label Promislow support already cap periodic-phase rank density below $(47/48)^n$ inside a virtually abelian group where the untwisted group ring is a domain ([C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios)).
On minimal multiplicity-two pair tables at spectral equality with unequal sides and one complete mate graph, successive direction-deletion and state-potential arguments ([C818](../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides), [C819](../claims/Yin_C_A0819_v1.md#decision-reviewed-direction-deletions), [C826](../claims/Yin_C_A0826_v1.md#decision-reviewed-transported-direction)–[C829](../claims/Yin_C_A0829_v1.md#decision-reviewed-five-columns)) eliminate $t=n-m\le 5$ (forcing $t\ge 6$, $n/m\ge 4/3$) without touching missing-edge tables or multiplicity $\ge 3$ cells; continuing case-by-case $t\ge 6$ spectral-equality enumerations or witness-independent single-measure rewritings ([C784](../claims/Yin_C_A0784_v1.md#the-amenable-row), [C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic)) enters diminishing returns and is curtailed.

## Next Discriminating Step and Decision Conditions

Test whether coupling the finitely many comultiplication slices of $\Delta(D)$ with the domain-quotient first-moment identities of [C425](../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) forces a proper support reduction on a minimal square-zero witness while separating both models of [C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models).
In parallel, test predecessor-label recovery modulo subgroups generated by missing differences on incomplete mate graphs beyond [C817](../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs) and test whether relations on non-elementary amenable torsion-free $\mathcal S_{\mathrm{fa}}(G)$ candidates force finite-column injectivity in [C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios).
Discard any invariant satisfied simultaneously by both countermodels of `C771`; reopen pair-table spectral-equality work only for a uniform argument covering all $t\ge 6$ and incomplete mate graphs simultaneously.

## Evidence Pointers

- Amenable reductions, nilpotent-ideal intersection, elementary-amenable rank-closure equality, and $C^*_r(G)$-assembly pinch: [C1 v2](../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), [C95 v1](../claims/Yin_C_A0095_v1.md#statement), [C248 v3](../claims/Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy), [C248 v4](../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel), [C347 v7](../claims/Yin_C_A0347_v7.md#statement), [C378 v2](../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits), [C411](../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions), [C418](../claims/Yin_C_A0418_v1.md#decision-reviewed-exact-windows), [C425](../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests), [C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection), [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation), [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review), [L94 v2](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction), and [L95](../ledger/Yin_L_A0095_v1.md#f0003-f0004-amenable-boundaries-and-quasi-idempotent-barrier).
- Countermodels separating trace and diagonal requirements, and Promislow path-ratio shifts: [L87 v1](../ledger/Yin_L_A0087_v1.md#route-consequence), [L87 v2](../ledger/Yin_L_A0087_v2.md#regular-ranks), [C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models) ([R723](../audits/reviews/Yin_R_A0723_v1.md#finding)), and [C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios) ([R729](../audits/reviews/Yin_R_A0729_v1.md#finding)).
- Product-table spectral tests, complete mate-graph exclusion, and curtailed $t\le 5$ equality descents: [C795](../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) ([R747](../audits/reviews/Yin_R_A0747_v1.md#finding)), [C801](../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) ([R753](../audits/reviews/Yin_R_A0753_v1.md#finding)), [C817](../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs) ([R770](../audits/reviews/Yin_R_A0770_v1.md#finding)), and [C818](../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides)–[C829](../claims/Yin_C_A0829_v1.md#decision-reviewed-five-columns) (plus curtailed amenable single-measure forms [C784](../claims/Yin_C_A0784_v1.md#the-amenable-row) and [C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic)).
