---
author: Yin
---
# Dimension growth under pointwise multiplication of regular subspaces

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v4](../tasks/Yin_T_A0009_v4.md#contract) | Recorded the regular 1D Kneser diagonal-comultiplication baseline $D_0(\delta_g)=\delta_g\otimes\delta_g$ (`C935(3)` $\ker(p\odot(1-p))=\{0\}$) and single-diagonal / parity-transport boundaries (`C1899` and `C1948`–`C1949`); `A0009 v4` is completed with no further allocation under `A0009`, while active inhomogeneous relative-inverse couplings proceed in Yin_S_A0111. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Supply 1D regular Kneser cross-corner product injectivity and finite-displacement tensor rank bounds feeding relative-inverse and base-block exclusions (`C157 v2`, `C1057`, and `C1603(9)`) on $U$, $P_{\mathrm{fp}}$, and $V_*$ in Yin_S_A0111 and Yin_S_A0099. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Establish inverse-moment and admissible diagonal-product lower bounds on minimal fractional kernels (`C1895` and `C2012`) while isolating why single-diagonal equations, uncorrected displacement truncations, and ambient parity interchanges fail to control full Schur tensors (`C1899`, `C1921`, `C1945`, and `C1948`–`C1949`). |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused and consolidated into active Yin_S_A0111 (`(WM2)` inhomogeneous relative-inverse + `C935(3)` matrix frames and $n=1$ scalar `C1619(5)` amenable slices with Yin_S_A0010) and Yin_S_A0099 (full-tensor rational-pencil zero-product equations) after `C1899` obstructed single-diagonal rank forcing, `L168 Propositions 2–3` obstructed homogeneous $s=0$ matrix tests, and `C1945`/`C1948`–`C1949` obstructed uncorrected displacement truncations and ambient parity interchanges; reopen only if a new constraint controls off-diagonal kernel coefficients beyond `C1899` or cancels parity transport on minimal fractional failures. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0050](Yin_S_A0050.md#route) | Promoted to an independent root route carrying Touchstone `T4`, common-orbit regular Kneser product growth, and operator-scaled multi-column fractional-witness exclusion (L167 Amplification Architecture II) after Yin_S_A0050 paused. |
| predecessor | [Yin_S_A0064](Yin_S_A0064.md#route) | Absorbs the surviving `A0001`/`A0004` minimal-fractional-witness annihilating-row (C910), single-projection translate (C912), conditional diagonal-tensor (C932), and stripped-free-direction joint-orbit equations (C936 and C943; L124) after `A0009 v1` compressed-derivative orders settled. |
| feedback | [Yin_S_A0069](Yin_S_A0069.md#route) | Vary a stationary random diagonal operator and test the block from kernel to cokernel in the same tracial algebra. |
| feedback | [Yin_S_A0071](Yin_S_A0071.md#route) | Compare a projection onto a tensor product with its compression to the common diagonal. |
| feedback | [Yin_S_A0099](Yin_S_A0099.md#route) | Transfers full-tensor algebraic restrictions after `C1899` curtailed single-diagonal rank forcing, combining `C935(3)` with `C1057`'s bounded $*$-regular rank-one boundary factorization $uv=0$ and `C2012` projected-column separation. |
| feedback | [Yin_S_A0111](Yin_S_A0111.md#route) | Consolidates all active inhomogeneous relative-inverse + `C935(3)` matrix-frame couplings (`(WM2)`) and $n=1$ scalar `C1619(5)` amenable zero-divisor slices following the pause of this route. |

## Breakthrough Target and Mechanism

In dimension one, the regular Kneser inequality of [C935](../claims/Yin_C_A0935_v1.md#a-torsion-free-group) converts torsion-freeness into strict pointwise-product dimension growth via $D_0(\delta_g)=\delta_g\otimes\delta_g$ (forcing cross-corner Schur–Hadamard injectivity $\ker(p\odot(1-p))=\{0\}$ for every nontrivial projection $0<p<1$ in $\mathcal N(G)$), while [C1618](../claims/Yin_C_A1618_v1.md#statement)–[C1619](../claims/Yin_C_A1619_v1.md#statement) extract a strict torsion-free cubic excess $kp+p^3(1-p)/(8k^2)\le c+2sL/\sigma^2$ on scalar elements ($n=1$).
On minimal fractional matrix kernels, [C1895](../claims/Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) bounds all inverse moments of admissible diagonal products when the generated label subgroup has superpolynomial growth, and [C2012](../claims/Yin_C_A2012_v1.md#decision-reviewed-integral-shells) establishes a uniform positive lower bound on admissible diagonal products together with bounded-coefficient integer representatives of projected columns on distant shells.
However, at matrix size $n\ge 2$, [L168 Propositions 2–3](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) prove that fractional central subprojections $P^{(p)}<\pi_{\ker T}$ on $F_2\times\mathbb Z$ inherit every homogeneous zero-scale ($s=0$) identity, requiring explicit inhomogeneous kernel-maximality relative inverses ($I_n-ZT=P$ in [C157 v2](../claims/Yin_C_A0157_v2.md#statement) and $uv=0$ in [C1057](../claims/Yin_C_A1057_v1.md#statement)), now carried forward in [Yin_S_A0111](Yin_S_A0111.md#route) and [Yin_S_A0099](Yin_S_A0099.md#route).

## Central Obstruction and Key Open Points

1. **Single-diagonal lift separation and homogeneous $s=0$ subprojection inheritance (`C1899`, `L168 Proposition 3`).**
   Even on a free group with an integer-trace full kernel, finitely supported zero-sum diagonals admit exact rank-one lifts while their minimum Hilbert–Schmidt-norm lifts have infinite rank ([C1899](../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts)), so solving the diagonal equation alone cannot force finite-rank obstruction on the complete tensor in [C157 v2](../claims/Yin_C_A0157_v2.md#statement); meanwhile, standalone homogeneous $s=0$ matrix $(T,P,Q)$ tests pass to subprojections $P^{(p)}<\pi_{\ker T}$ ([L168 Proposition 3](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance)).
2. **Truncation error and ambient parity-interchange barriers on full Schur tensors (`C1921`, `C1945`, `C1948`–`C1949`).**
   Distinct left-right coordinate changes fail to preserve minimal finite row-relation spaces ([C1921](../claims/Yin_C_A1921_v1.md#decision-reviewed-matrix-fields)), uncorrected finite-set truncations of complete Schur tensors recover full kernel vectors outside cyclic subgroups ([C1945](../claims/Yin_C_A1945_v1.md#decision-reviewed-complete-displacements)), net local-parity transport equals the entire kernel trace even at integral trace one ([C1948](../claims/Yin_C_A1948_v1.md#decision-reviewed-net-transport)), and uniform square-tail ambient parity interchanges are ruled out on ICC groups with infinitely many square roots or large free abelian subgroups, including universal finitely presented test groups ([C1949](../claims/Yin_C_A1949_v1.md#decision-reviewed-ambient-parity)).

## Next Discriminating Step and Decision Conditions

Active inhomogeneous relative-inverse + $D_0$ (`C935(3)`) matrix couplings (`A0004` and `A0001`), full-tensor rational-pencil zero-product equations, and $n=1$ scalar `C1619(5)` amenable zero-divisor bounds (`A0002`) are consolidated in [Yin_S_A0111](Yin_S_A0111.md#route), [Yin_S_A0099](Yin_S_A0099.md#route), and [Yin_S_A0010](Yin_S_A0010.md#route).
Keep this route paused unless one of the following reconsideration triggers is met:

1. **Off-diagonal kernel control beyond `C1899`.**
   Reopen only if a finite-pencil relation constrains the remaining tensor coefficients inside the kernel of the diagonal map in [C1899](../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) or bounds post-cancellation commutator-sum truncation error across complete displacements in [C1945](../claims/Yin_C_A1945_v1.md#decision-reviewed-complete-displacements).
2. **Kernel-specific parity-transport cancellation beyond `C1948`–`C1949`.**
   Reopen parity-comparison arguments only with a construction specific to the extra equations of a minimal fractional failure that cancels net transport without imposing `C1949`'s ambient square-tail translation hypotheses.

## Evidence Pointers

- Matrix `C1619` inequality, contravariant $GL_n(\mathbb C)$ boundary collapse, $2\times 2$ zero-scale subprojection-inheritance countermodel on $F_2\times\mathbb Z$, and two-comultiplication scalar nilpotent testbed in $D(G*\mathbb Z)$: [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance), [L169](../ledger/Yin_L_A0169_v1.md#base-blindness-and-two-comultiplications), [C242](../claims/Yin_C_A0242_v1.md#statement), and [C243 v2](../claims/Yin_C_A0243_v2.md#decision-traceless-boundaries-and-constant-coordinate-increments).
- Inverse moments on fractional kernels, single-diagonal lift separation, multi-displacement Schur tensors, net parity transport, and distant-shell projected integer columns: [C1893](../claims/Yin_C_A1893_v1.md#decision-reviewed-diagonal-products), [C1895](../claims/Yin_C_A1895_v1.md#decision-reviewed-inverse-moments), [C1899](../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts), [C1921](../claims/Yin_C_A1921_v1.md#decision-reviewed-matrix-fields), [C1945](../claims/Yin_C_A1945_v1.md#decision-reviewed-complete-displacements), [C1948](../claims/Yin_C_A1948_v1.md#decision-reviewed-net-transport)–[C1949](../claims/Yin_C_A1949_v1.md#decision-reviewed-ambient-parity), [C1964](../claims/Yin_C_A1964_v1.md#decision-reviewed-finite-coefficients), and [C2012](../claims/Yin_C_A2012_v1.md#decision-reviewed-integral-shells).
- Regular 1D Kneser inequality, scalar comultiplication-Jacobian Betti bound, minimal-witness row expansion, relative-inverse boundary witnesses, and $GL_n(\mathbb C)$ operator scaling: [C157 v2](../claims/Yin_C_A0157_v2.md#statement), [C892](../claims/Yin_C_A0892_v1.md#statement), [C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows), [C912](../claims/Yin_C_A0912_v1.md#decision-reviewed-translate-bounds), [C923](../claims/Yin_C_A0923_v1.md#the-relations-of-a-finite-presentation), [C932](../claims/Yin_C_A0932_v1.md#conditional-dimensions), [C935](../claims/Yin_C_A0935_v1.md#statement), [C936](../claims/Yin_C_A0936_v1.md#finite-rank-boundaries), [C943](../claims/Yin_C_A0943_v1.md#the-equation-left-on-the-original-group), [C1057](../claims/Yin_C_A1057_v1.md#statement), [C1092](../claims/Yin_C_A1092_v1.md#statement), [C1603](../claims/Yin_C_A1603_v1.md#statement), [C1618](../claims/Yin_C_A1618_v1.md#statement)–[C1619](../claims/Yin_C_A1619_v1.md#statement), [C1646](../claims/Yin_C_A1646_v1.md#statement), [C1697](../claims/Yin_C_A1697_v1.md#statement), [C1700](../claims/Yin_C_A1700_v1.md#statement), [L131](../ledger/Yin_L_A0131_v1.md), [L133](../ledger/Yin_L_A0133_v1.md), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), and [L167](../ledger/Yin_L_A0167_v1.md#cross-disciplinary-survey-and-evaluation-of-1d-to-higher-d-localization-and-amplification-mechanisms).
