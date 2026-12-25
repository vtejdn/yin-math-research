---
author: Yin
---
# Dimension growth under pointwise multiplication of regular subspaces

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v4.md#contract) | Couple 1D regular Kneser diagonal comultiplication $D_0(\delta_g)=\delta_g\otimes\delta_g$ (C935) and bimodule relation-Jacobian embeddings (C923 and C1618–C1619) with geodesic internal $GL_n(\mathbb C)$ operator scaling under [Yin_S_A0111](Yin_S_A0111.md#route) (`(WM2)`). |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Lift `C1619`'s strict 1D torsion-free relation-Jacobian excess from scalars to minimal nonintegral matrix kernels over finitely presented torsion-free groups without class-$\mathcal X$ quotients ($U$ and $V_*$), calibrated on `C1697`/`C1700` nearly-orthogonal nullity-one systems. |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | Exclude minimal fractional matrix witnesses and rank-one commutator boundaries (C157 v1 and C1057) across finitely generated torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups by coupling comultiplicative product growth with internal $GL_n(\mathbb C)$ block balancing. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Independent root route (promoted from paused Yin_S_A0050 and absorbing superseded Yin_S_A0064) paired with [Yin_S_A0111](Yin_S_A0111.md#route) on second-priority `A0004` and `A0001` (`L167` Architecture II): discard equation-free projection tests on $M_n(\mathcal N(G))$ (which fail already on $G=\mathbb Z$) and lift the scalar bimodule comultiplication-relation-Jacobian inequality of [C1618](../claims/Yin_C_A1618_v1.md#statement)–[C1619](../claims/Yin_C_A1619_v1.md#statement) to matrix kernels by coupling $D_0$/$\Delta$ with geodesic left-right $GL_n(\mathbb C)$ operator scaling ([GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001)), minimal-witness row expansion ([C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows)), and [C1697](../claims/Yin_C_A1697_v1.md#statement)/[C1700](../claims/Yin_C_A1700_v1.md#statement) nearly-orthogonal nullity-one systems. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0050](Yin_S_A0050.md#route) | Promoted to an independent root route carrying Touchstone `T4`, common-orbit regular Kneser product growth, and operator-scaled multi-column fractional-witness exclusion (L167 Amplification Architecture II) after Yin_S_A0050 paused. |
| predecessor | [S64](Yin_S_A0064.md#route) | Absorbs the surviving `A0001`/`A0004` minimal-fractional-witness annihilating-row (C910), single-projection translate (C912), conditional diagonal-tensor (C932), and stripped-free-direction joint-orbit equations (C936 and C943; L124) after `A0009 v1` compressed-derivative orders settled. |
| feedback | [S69](Yin_S_A0069.md#route) | Vary a stationary random diagonal operator and test the block from kernel to cokernel in the same tracial algebra. |
| feedback | [S71](Yin_S_A0071.md#route) | Compare a projection onto a tensor product with its compression to the common diagonal. |
| feedback | [S99](Yin_S_A0099.md#route) | Combines common-orbit Kneser stabilizer bounds with C1057's exact bounded $*$-regular rank-one boundary factorization $uv=0$ over $\overline{F(G)}$ on Touchstone `T4`. |
| feedback | [Yin_S_A0111](Yin_S_A0111.md#route) | Supplies the base-modified comultiplicative relation-Jacobian and geodesic $GL_n(\mathbb C)$ operator-scaling space (`(WM2)`) calibrated against `C1618`–`C1619`, `C1646`, and `C1697`–`C1700`. |

## Breakthrough Target and Mechanism

In dimension one, the regular Kneser inequality of [C935](../claims/Yin_C_A0935_v1.md#a-torsion-free-group) converts torsion-freeness into strict pointwise-product dimension growth via $D_0(\delta_g)=\delta_g\otimes\delta_g$, and [C1618](../claims/Yin_C_A1618_v1.md#statement)–[C1619](../claims/Yin_C_A1619_v1.md#statement) couple the bimodule comultiplication isometry $U_y(h)=(1\otimes y^{\mathrm{op}})\Delta(h)$ with the one-sided relation-Jacobian cocycle rank $c=d-1-\beta_1^{(2)}(G)$ on a finitely supported scalar element $T=a_0 I+\sum_{j=1}^d a_j g_j$ to extract a strict torsion-free cubic excess $kp+p^3(1-p)/(8k^2)\le c+2sL/\sigma^2$.
Meanwhile, [C1646](../claims/Yin_C_A1646_v1.md#statement) concentrates near-extremal projection entropy defects onto a single coordinate type, and [C1697](../claims/Yin_C_A1697_v1.md#statement)–[C1700](../claims/Yin_C_A1700_v1.md#statement) reduce `A0004` to $D=0$ or $\ker D=0$ on the last diagonal entry $D=(\pi_{\ker L})_{m+1,m+1}$ of a surjective nearly-orthogonal integral system $L\in M_{m,m+1}(\mathbb Z[G])$ of total nullity one.
Intertwining the matrix relation-Jacobian factorization ([C923](../claims/Yin_C_A0923_v1.md#the-relations-of-a-finite-presentation)) and bimodule comultiplication map $\mathcal T=(Q\otimes I)\mathcal U$ with simultaneous left-right $GL_n(\mathbb C)$ operator scaling ([GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001)) and minimal-witness row expansion ([C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows)) targets a matrix-level strict torsion-free inequality excluding $0<\nu(B)\notin\mathbb Z$.

## Central Obstruction and Key Open Points

1. **Equation-free projection functionals fail on $G=\mathbb Z$, and integer-nullity matrix baselines must remain compatible:**
   Because $\mathcal N(\mathbb Z)\cong L^\infty(\mathbb T)$ admits projections of arbitrary fractional trace, any test on $P\in M_n(\mathcal N(G))$ forgetting the finite group-ring equation $BP=0$ fails immediately; moreover, over $\mathbb Z^2$ and $F_2$ finite matrices admit nonzero integer-dimension kernels ($p\in\mathbb Z_{\ge 1}$), so a matrix upgrade of `C1619` must allow integer Wong/Kronecker blocks while penalizing irreducible fractional nullity $p\in(0,1)$ uniformly across unbounded matrix size $m$.
2. **Conditioning $\sigma$ of singular matrix-coefficient translates $\{A_j g_j P\}$:**
   Controlling linear independence and least singular values across finite spans of rows and their translates when individual coefficient blocks $A_j\in M_n(\mathbb Z)$ are rank-deficient requires pairing geodesic $GL_n(\mathbb C)$ balancing with `C910` and `C1700`.

## Next Discriminating Step and Decision Conditions

1. **Calibrate matrix `C1619` on integer-nullity systems over $\mathbb Z^2$ and $F_2$, then test minimal nonintegral matrix kernels (joint with [Yin_S_A0111](Yin_S_A0111.md#route)).**
   In rolling `D`, check the exact balance of $\mathcal T=(Q\otimes I)\mathcal U$ on surjective integer-nullity systems (including `C1700` systems with $\ker D=0$ and $\operatorname{rk}_G(D)=1$), then test on a doubly $GL_n(\mathbb C)$-balanced minimal fractional matrix kernel ($0<p<1$, satisfying `C910` and stripped of free directions via [L133](../ledger/Yin_L_A0133_v1.md)) whether a finite span of rows and translates forces a strict torsion-free deficit contradicting the relation-Jacobian cocycle rank $c$.
2. **Decision gate.**
   If singular matrix blocks $A_j$ admit an algebraic symbol model absorbing the $+p^3(1-p)$ excess while satisfying `C910` and cocycle orthogonality, record that countermodel in `L` and couple the balanced frame directly with the `C1700`-resolvent two-trace Fox budget of [Yin_S_A0099](Yin_S_A0099.md#route) and [Yin_S_A0112](Yin_S_A0112.md#route).

## Evidence Pointers

- Regular 1D Kneser inequality, scalar comultiplication-Jacobian Betti bound, projection entropy gap, and single-coordinate nearly-orthogonal nullity-one systems: [C935](../claims/Yin_C_A0935_v1.md#statement), [C1618](../claims/Yin_C_A1618_v1.md#statement)–[C1619](../claims/Yin_C_A1619_v1.md#statement), [C1646](../claims/Yin_C_A1646_v1.md#statement), [C1697](../claims/Yin_C_A1697_v1.md#statement), and [C1700](../claims/Yin_C_A1700_v1.md#statement).
- Minimal-witness row expansion, relation-Jacobian tensor factorization, stripped-free-direction joint-orbit equations, and $GL_n(\mathbb C)$ operator scaling: [C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows), [C912](../claims/Yin_C_A0912_v1.md#decision-reviewed-translate-bounds), [C923](../claims/Yin_C_A0923_v1.md#the-relations-of-a-finite-presentation), [C930](../claims/Yin_C_A0930_v1.md#the-integral-error), [C932](../claims/Yin_C_A0932_v1.md#conditional-dimensions), [C936](../claims/Yin_C_A0936_v1.md#finite-rank-boundaries), [C943](../claims/Yin_C_A0943_v1.md#the-equation-left-on-the-original-group), [L124](../ledger/Yin_L_A0124_v1.md#what-remains-missing), [L127](../ledger/Yin_L_A0127_v1.md#what-this-imposes-on-the-presentation), [L131](../ledger/Yin_L_A0131_v1.md), [L133](../ledger/Yin_L_A0133_v1.md), [L162](../ledger/Yin_L_A0162_v1.md), [L163](../ledger/Yin_L_A0163_v1.md#refined-axioms-milestones-and-touchstones), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), and [L167](../ledger/Yin_L_A0167_v1.md#cross-disciplinary-survey-and-evaluation-of-1d-to-higher-d-localization-and-amplification-mechanisms).
