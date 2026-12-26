---
author: Yin
---
# Dimension growth under pointwise multiplication of regular subspaces

## Task associations

| Task | Scope |
| --- | --- |
| [A0009](../tasks/Yin_T_A0009_v4.md#contract) | Couple 1D regular Kneser diagonal comultiplication $D_0(\delta_g)=\delta_g\otimes\delta_g$ (`C935(3)` $\ker(p\odot(1-p))=\{0\}$) and balanced matrix frames directly with kernel-maximality relative inverses ($I_n-ZT=P$ and `C1057` $uv=0$) under [Yin_S_A0111](Yin_S_A0111.md#route) (`(WM2)`) after [L168 Propositions 2–3](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) resolved the Step-2 Decision Gate. |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | Exclude minimal fractional matrix witnesses over finitely presented torsion-free groups without class-$\mathcal{X}$ quotients ($U$, $P_{\mathrm{fp}}$, and $V_*$) by coupling cross-corner comultiplication injectivity with explicit relative-inverse / base-block equations (`C157 v2`, `C1057`, `C1603(9)`). |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract) | C1895 gives all inverse moments on a full fractional kernel with a fixed coefficient pattern. C1899 shows why solving the diagonal equation cannot force the ranks of the complete tensors. C1921 tests matrix fields with a whole family of simultaneous displacements and detects finite rank for a common change of coordinates. C1945 gives a finite matrix test on all finite sets and lower bounds on the joint truncation errors for complete Schur tensors. C1948 computes the minimum net transport in a comparison of the two parities of the full tensor square. C1949 characterizes interchange on the ambient space for two uniform tail conditions. C2012 obtains a strict lower bound on all admissible diagonal products together with exact division of projected integer columns. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | For A0001 curtail the single diagonal after C1899. Transfer effort to the algebraic restrictions on full tensors in S99, retaining the rank estimates on finite systems when an argument needs them. Homogeneous tests omitting kernel maximality remain curtailed by L168. Retain the distinct uses with S111 and S112 and the lineage from S50 and S64. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0050](Yin_S_A0050.md#route) | Promoted to an independent root route carrying Touchstone `T4`, common-orbit regular Kneser product growth, and operator-scaled multi-column fractional-witness exclusion (L167 Amplification Architecture II) after Yin_S_A0050 paused. |
| predecessor | [S64](Yin_S_A0064.md#route) | Absorbs the surviving `A0001`/`A0004` minimal-fractional-witness annihilating-row (C910), single-projection translate (C912), conditional diagonal-tensor (C932), and stripped-free-direction joint-orbit equations (C936 and C943; L124) after `A0009 v1` compressed-derivative orders settled. |
| feedback | [S69](Yin_S_A0069.md#route) | Vary a stationary random diagonal operator and test the block from kernel to cokernel in the same tracial algebra. |
| feedback | [S71](Yin_S_A0071.md#route) | Compare a projection onto a tensor product with its compression to the common diagonal. |
| feedback | [S99](Yin_S_A0099.md#route) | Combines cross-corner Kneser product injectivity $\ker(p\odot(1-p))=\{0\}$ (`C935(3)`) with `C1057`'s exact bounded $*$-regular rank-one boundary factorization $uv=0$ over $\overline{F(G)}$ and `C1603(9)` base blocks on Touchstone `T4`. |
| feedback | [Yin_S_A0111](Yin_S_A0111.md#route) | Shares the `L168` Step-2 Decision Gate outcome and relative-inverse-coupled comultiplicative operator-scaling space (`(WM2)`). |

## Breakthrough Target and Mechanism

In dimension one, the regular Kneser inequality of [C935](../claims/Yin_C_A0935_v1.md#a-torsion-free-group) converts torsion-freeness into strict pointwise-product dimension growth via $D_0(\delta_g)=\delta_g\otimes\delta_g$ (forcing cross-corner Schur–Hadamard injectivity $\ker(p\odot(1-p))=\{0\}$ for every nontrivial projection $0<p<1$ in $\mathcal{N}(G)$), while [C1618](../claims/Yin_C_A1618_v1.md#statement)–[C1619](../claims/Yin_C_A1619_v1.md#statement) extract a strict torsion-free cubic excess $kp+p^3(1-p)/(8k^2)\le c+2sL/\sigma^2$ on scalar elements ($n=1$).
At matrix size $n\ge 2$, [L168 Propositions 2–3](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance) prove that doubly balanced $Q_e=\frac{p}{n}I_n$ dilutes homogeneous zero-scale sums to $O(dp/n)$ with contravariant $GL_n(\mathbb{C})$ boundary collapse $\lim_{t\rightarrow+\infty}\mathrm{t}(D_U(\exp(tH),R))=0$, and that on $F_2\times\mathbb{Z}$ ($\beta_1^{(2)}=0$) the $2\times 2$ pencil $T=\binom{a^2-1}{-(b^2-1)}(a-1,-(b-1))$ with central subprojection $P^{(p)}=\chi_E(t)\pi_{\ker T}$ ($0<p<1$) satisfies canonical $\tau_G$, full `GGOW20` rank, 100% of [C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows), and $Q^{(p)}\cdot\partial(T)\cdot P^{(p)}=0$ for every cocycle and coarse derivation ([C923](../claims/Yin_C_A0923_v1.md#statement)).
Because $P^{(p)}<\pi_{\ker T}$ violates **kernel maximality** $I_n-ZT=P$, this route couples $D_0$ (`C935(3)`) and doubly $GL_n(\mathbb{C})$-balanced minimal-witness equations directly with **explicit affiliated relative inverses** ($I_n-ZT=P$ cleared by corner-commuting bounded units $c$ in [C157 v2](../claims/Yin_C_A0157_v2.md#statement), $*$-regular zero-product boundaries $uv=0$ in [C1057](../claims/Yin_C_A1057_v1.md#statement), and base finite-group-ring block equations [C1603 (9)](../claims/Yin_C_A1603_v1.md#fixing-every-other-entry)).

## Central Obstruction and Key Open Points

1. **Zero-scale subprojection inheritance on homogeneous $(T,P,Q)$ systems (`L168 Proposition 3`):**
   Every homogeneous $s=0$ identity $TP=0$, $QT=0$, $Q\cdot\partial(T)\cdot P=0$ together with `C910` and `GGOW20` doubly balanced scaling passes unchanged to fractional subprojections $P^{(p)}<\pi_{\ker T}$ at $n\ge 2$, and direct scalar `C1619` on [C1700](../claims/Yin_C_A1700_v1.md#statement)'s compressed $D\in C^*_r(G)_+$ fails on $G=\mathbb{Z}$ via $\widehat{D}(\theta)=e^{-1/\sin^2\theta}\mathbf{1}_{(\pi,2\pi)}$.
   Standalone homogeneous $s=0$ matrix `C1619` tests are therefore curtailed.
2. **Non-bimodularity of $D_0$ on cleared relative-inverse systems without $\mathcal{S}_1$ relaxation:**
   Applying $D_0$ to the cleared cross-corner relative-inverse system of [C157 v2](../claims/Yin_C_A0157_v2.md#statement) / [C1057](../claims/Yin_C_A1057_v1.md#statement) must retain strictly algebraic ordinary rank or $*$-regular rationality so as not to fall back into [L168 Proposition 1](../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary)'s Schwartz $\mathcal{S}_1$-boundary regime.

## Next Discriminating Step and Decision Conditions

1. **Limits of prescribing the diagonal.**
   On 26 December 2026 the full kernel comparison in [C1895 (1)](../claims/Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) strengthened [C1893](../claims/Yin_C_A1893_v1.md#decision-reviewed-diagonal-products) to every inverse moment at a fixed coefficient pattern and a fixed positive lower bound on the fractional part of the nullity.
   If the group generated by the selected labels had polynomial growth, the restricted equations would give an integer-dimensional subkernel with too little positive spectrum left to account for the difference.
   In [C1899](../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) the full equations gave exact finite-rank lifts of the finitely supported diagonals of sum zero on each relevant coset.
   A single edge admits a rank-one lift while its lift of least Hilbert–Schmidt norm has infinite rank.
   This separation persists on a free group with a genuine full kernel of integer trace.
   The remaining obstruction in [C157 v2](../claims/Yin_C_A0157_v2.md#statement) concerns the prescribed factors of the entire tensor.
   Curtail the single diagonal unless the remaining coefficients in the kernel of the diagonal map can be controlled.
   In particular the infinite rank of the minimizing lift by itself does not obstruct a finite-rank witness.
   [C2012](../claims/Yin_C_A2012_v1.md#decision-reviewed-integral-shells) retains the absence of subgroup-supported vectors while giving a common positive lower bound for all admissible diagonal products of the transformed kernel, including at size one.
   It also allows integer representatives of any fixed projected column on every sufficiently distant shell with uniformly bounded coefficients.
   These conclusions are compatible with any least rational matrix size in the event of failure.
   Keep the minimum of the term count separate, since the transfer can lose it.
   On 26 December 2026 [C1921](../claims/Yin_C_A1921_v1.md#decision-reviewed-matrix-fields) treated a family of displacements together, with independent changes on the two sides in the Hilbert–Schmidt estimate for matrix size at least two.
   For a common change of coordinates a matrix field vanishing at infinity gives a finite-rank corner exactly when it has finite support.
   The proof uses the action on all finite row relations on a minimal support.
   Distinct changes need not give endomorphisms of that space.
   For several displaced entries the first test outside (1) is a cycle with nonidentity label, measuring the input after right compression to remove the exact annihilators.
   For [C1945](../claims/Yin_C_A1945_v1.md#decision-reviewed-complete-displacements) the positivity test is a spectral lower bound for a finite group-ring matrix and the positive values are uniform at each bounded cardinality.
   At each label the direct scalar Schur expression has ordinary rank equal to the rank of the corresponding coefficient matrix.
   Outside any cyclic subgroup the complete tensors recover a full kernel vector, even using just the identity row for the witnesses constructed at the end of C1945.
   In particular the uncorrected truncation error cannot be negligible relative to the constant for the same finite set in that construction.
   Curtail estimates on individual displacements or direct truncation of these tensors unless there is a bound on the error after cancellation in the commutator sum.
   On 26 December 2026 [C1964](../claims/Yin_C_A1964_v1.md#decision-reviewed-finite-coefficients) on [S99](Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) uses ordinary rank **after** summation.
   Even allowing independent matrix entries and adjoint terms, nonzero changes vanishing at infinity give infinite ordinary rank for the indicated witnesses on the product group.
   The rescalings in that proof leave the question of the norm after cancellation open.
   A separate comparison in [C1948](../claims/Yin_C_A1948_v1.md#decision-reviewed-net-transport) uses the sum over all relative positions of the difference of the two local parity traces.
   The least net transport in (1) is the entire kernel trace whenever the coefficient matrices have no common constant kernel.
   This holds even at integral trace one, for example on the kernel of a row with entries a negative group element and the identity.
   An exclusion through nonpositive transport requires a construction specific to the additional equations of a least nonintegral failure.
   The proposed preliminary construction of an operator interchanging ambient parities and asymptotically commuting with the individual translations is also obstructed.
   On the ICC groups of [C1949](../claims/Yin_C_A1949_v1.md#decision-reviewed-ambient-parity), even uniform control of square tails forces a diagonal action up to a vanishing column error.
   Infinitely many square roots of a common element or a sufficiently large free abelian subgroup then rule out the construction, including on the fixed finitely presented test group.
   Curtail the parity comparison unless one can use cancellation for the actual pair of kernel equations and also control the net transport, without imposing these ambient hypotheses.
2. **Retain $n=1$ scalar `C1619(5)` for torsion-free amenable zero-divisor exclusions (`A0002`; joint with [Yin_S_A0010](Yin_S_A0010.md#route)).**
   Apply [C1619 (5)](../claims/Yin_C_A1619_v1.md#statement) directly at $n=1$ (where subprojection inheritance is absent) to tighten minimal-support bounds on [C1092](../claims/Yin_C_A1092_v1.md#statement) half-rank amenable models.

## Evidence Pointers

- Matrix `C1619` inequality, contravariant $GL_n(\mathbb{C})$ boundary collapse, $2\times 2$ zero-scale subprojection-inheritance countermodel on $F_2\times\mathbb{Z}$, and two-comultiplication scalar nilpotent testbed in $D(G*\mathbb{Z})$: [L168](../ledger/Yin_L_A0168_v1.md#subprojection-inheritance), [L169](../ledger/Yin_L_A0169_v1.md#base-blindness-and-two-comultiplications), and [C242](../claims/Yin_C_A0242_v1.md#statement)–[C243](../claims/Yin_C_A0243_v1.md#statement).
- Regular 1D Kneser inequality, scalar comultiplication-Jacobian Betti bound, projection entropy gap, and single-coordinate nearly-orthogonal nullity-one systems: [C935](../claims/Yin_C_A0935_v1.md#statement), [C1618](../claims/Yin_C_A1618_v1.md#statement)–[C1619](../claims/Yin_C_A1619_v1.md#statement), [C1646](../claims/Yin_C_A1646_v1.md#statement), [C1697](../claims/Yin_C_A1697_v1.md#statement), and [C1700](../claims/Yin_C_A1700_v1.md#statement).
- Minimal-witness row expansion, relative-inverse boundary witnesses, stripped-free-direction joint-orbit equations, and $GL_n(\mathbb{C})$ operator scaling: [C157 v2](../claims/Yin_C_A0157_v2.md#statement), [C892](../claims/Yin_C_A0892_v1.md#statement), [C910](../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows), [C912](../claims/Yin_C_A0912_v1.md#decision-reviewed-translate-bounds), [C923](../claims/Yin_C_A0923_v1.md#the-relations-of-a-finite-presentation), [C932](../claims/Yin_C_A0932_v1.md#conditional-dimensions), [C936](../claims/Yin_C_A0936_v1.md#finite-rank-boundaries), [C943](../claims/Yin_C_A0943_v1.md#the-equation-left-on-the-original-group), [C1057](../claims/Yin_C_A1057_v1.md#statement), [C1603](../claims/Yin_C_A1603_v1.md#statement), [L131](../ledger/Yin_L_A0131_v1.md), [L133](../ledger/Yin_L_A0133_v1.md), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), and [L167](../ledger/Yin_L_A0167_v1.md#cross-disciplinary-survey-and-evaluation-of-1d-to-higher-d-localization-and-amplification-mechanisms).
