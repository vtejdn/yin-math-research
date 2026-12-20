---
author: Yin
---
# Berkovich–Sylvester rational-closure sheaves, stalk-amplified KVV functions, and tracial resolvent–kernel unification

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0009_v1](../tasks/Yin_T_A0009_v1.md#contract) | Coordinate the four-layer generator-symmetric noncommutative spectral framework $\mathfrak D_4$ satisfying Axioms `(A1)`–`(A6)` and test it decisively against the `Yin_T_A0004` real-problem touchstone through proofs or sharp separation/classification theorems, organizing adaptable intermediate targets via the Task's flexible working milestones. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | The two regular actions extend through singular inverses. Test the consequences of conditioning on a diagonal subgroup and determine the exact algebraic remainder in the differential. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0013](Yin_S_A0013.md#route) | Supplies the finite-rank right-commutator criterion (C131 v4) and rank-closure versus exact division-closure boundary informing the KVV upper-triangular tangent realization of Axiom `(A5)`. |
| feedback | [Yin_S_A0035](Yin_S_A0035.md#route) | Supplies microstate-free partial-trace resolvent identities on $M_k(\mathbb C)\otimes\mathcal M$ complementing static boundary-residue limits `(A4)`. |
| feedback | [Yin_S_A0049](Yin_S_A0049.md#route) | Supplies the Gaussian-covariance variational representation (C461), bounded-row-sum linear-pencil equivalence (C773), and unrestricted-pencil superlinear loss counterexample (C787) constraining potential–rank variational duality. |

## Breakthrough Target and Mechanism

This main strategy establishes the generator-symmetric noncommutative spectral programme of `Yin_T_A0009_v1` through the four-layer Sylvester–KVV candidate architecture \(\mathfrak D_4\) fixed in [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture), separating intrinsic trace-free noncommutative algebraic geometry from tracial potential analysis after [L110 v6](../ledger/Yin_L_A0110_v6.md#matrix-tower-homomorphism-probe) proved that exact algebra homomorphisms (and formal Taylor–Taylor power-series jets) into pointwise-multiplied scalar matrix towers \(\mathcal T\subseteq\prod_i M_{d_i}(\mathbb C)\) collapse to scalar augmentation on \(\mathbb CV_*\) ([C561](../claims/Yin_C_A0561_v1.md#statement)) while asymptotic norm-quotient MF embeddings into \(\prod_k^{\mathrm{bdd}}M_{d_k}(\mathbb C)/\bigoplus_k M_{d_k}(\mathbb C)\) (which exist on \(C^*_r(F_r)\) by `HT05`) fail to define \(\nu_\tau(\Lambda)\) or \(\mathcal P_\tau(\Lambda)\) modulo \(\bigoplus_k M_{d_k}(\mathbb C)\):
1. **Intrinsic Berkovich–Sylvester base spectrum and Zariski extreme boundary (\(\mathfrak D_1\)–\(\mathfrak D_2\)):**
   The compact convex Sylvester matrix rank space \(\mathcal P(\mathcal A)\) serves as the intrinsic trace-free base spectrum, unconditionally containing Cohn's prime-matrix-ideal Zariski spectrum \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\) in its extreme boundary ([L110 v6 Proposition 1(1)](../ledger/Yin_L_A0110_v6.md#proposition-zariski-extremality-and-tracial-stalk)) and carrying at every \(\rho\in\mathcal P(\mathcal A)\) the universal rational-closure stalk algebra \(\phi_\rho:\mathcal A\rightarrow\mathcal U_\rho(\mathcal A)=\mathcal A_{\Sigma_\rho}/\mathfrak n_\rho\).
2. **Stalk-amplified KVV free NC functions and upper-triangular cotangent calculus (\(\mathfrak D_3\)):**
   Replacing scalar targets \(M_k(\mathbb C)\) by \(M_k(\mathcal U_\rho(\mathcal A))\) makes \(V_{\mathrm{nc}}(\mathcal A;\mathcal U_\rho(\mathcal A))\) faithful at every faithful rank point \(\rho\), dualized over pure complex pencils \(\mathbf M(n)=\bigsqcup_{k\ge 1}M_k(\mathbb C)^{n+1}\) by the \(\rho\)-free locus \(\mathcal Z_\rho(X)=\{\Lambda:\rho(L_X(\Lambda))<k\}\) and stalk resolvent \(\mathbf R_\rho^{(k)}(\Lambda)=\phi_\rho(L_X(\Lambda))^{-1}\in M_k(\mathcal U_\rho(\mathcal A))\), while KVV upper-triangular difference-differential tangents satisfy \(T_{(\pi_1,\pi_2)}V_{\mathrm{nc}}(\mathcal A;\mathcal W)\cong\mathrm{Hom}_{\mathcal A^e}(\Omega^1(\mathcal A),M_{k_1,k_2}(\mathcal W))\) ([L110 v6 Proposition 2](../ledger/Yin_L_A0110_v6.md#proposition-kvv-cotangent-identification)), deriving Axiom `(A5)` directly and preserving right-\(L^0(\mathcal M\bar\otimes\mathcal M^{\mathrm{op}})\) derivation rank across \(\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\) ([L110 v6 Proposition 4(4)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-wstar-versus-rational-generation)).
3. **Tracial resolvent–potential–kernel enhancement, Chebyshev vacuum recovery, and rank-preserving transformation/embedding boundaries (\(\mathfrak D_4\) Realizations I–III):**
   A tracial state \(\tau\) marks \(\operatorname{rk}_\tau\in\mathcal P(\mathcal A)\) with concrete stalk \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)=D_{\mathcal A}\) on unital \(*\)-subalgebras ([L110 v6 Proposition 1(2)](../ledger/Yin_L_A0110_v6.md#proposition-zariski-extremality-and-tracial-stalk)) and projects regularized resolvents via \(\mathbb E_k=\mathrm{id}_{M_k(\mathbb C)}\otimes\tau\) onto \(M_k(\mathbb C)\)-valued KVV NC functions \((\mathcal W_{\tau,\varepsilon}^{(k)},\Theta_{\tau,\varepsilon}^{(k)},\Pi_\tau^{(k)})\) inducing \(\Sigma_{\mathrm{aff}}(X;\tau)=\mathcal Z_{\operatorname{rk}_\tau}(X)\subseteq\Sigma_{\mathrm{pot}}(X;\tau)\subseteq\Sigma_{\mathrm{op}}(X;\mathcal M)\) (respecting the `U(k)` versus metric-transported `\mathrm{GL}_k(\mathbb C)` gauge calibration of `(A1)` and positive-singular-value fiber integral of `(A2)`).
   By [L110 v6 Proposition 3](../ledger/Yin_L_A0110_v6.md#proposition-chebyshev-gns-vacuum-recovery), naive GNS ball compressions match exact vacuum moments up to order \(r\) and recover \(\Pi_\tau^{(k)}(\Lambda)\) unconditionally along any schedule \(\varepsilon_r\downarrow 0\) with \(r\varepsilon_r\rightarrow\infty\) without boundary self-energy; by [L110 v6 Propositions 4–5](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-wstar-versus-rational-generation), \(W^*\)-single-generator packing relies strictly on SOT rank collapse (\(1>\operatorname{rk}_\tau(e_r)=1/n\)), raw group-ring inner rank deviates from \(\operatorname{rk}_\tau\) (`DS78`), and while explicit \(\operatorname{rk}_G\)-preserving embeddings into \(K((t;\tau))\) and \((\mathcal S_m)_{\Sigma_{\mathrm{full}}}\) constructively prove integer von Neumann dimension on \(\mathrm{BS}(m,2m)\), \(\mathrm{Hom}(V_*,\mathbb Z)=0\) collapses all external embeddings on \(V_*\) onto intrinsic Zariski-boundary membership \(\operatorname{rk}_{\tau_{V_*}}\in\mathfrak X_{\mathrm{Zar}}(\mathbb CV_*)\).

The [flexible milestones](../tasks/Yin_T_A0009_v1.md#flexible-milestones) lead to five direct routes.
[S51](Yin_S_A0051.md#route) treats extensions and scaling models, [S52](Yin_S_A0052.md#route) tests the two-sided Fox equations, and [S53](Yin_S_A0053.md#route) compares covariance, trace decomposition and ranks.
[S54](Yin_S_A0054.md#route) treats normal limits and the fixed torsion-free test.
[S55](Yin_S_A0055.md#route) tests the definitions against classical spectral theorems.

## Central Obstruction and Key Open Points

1. **Infrared \((0,\varepsilon_r)\) logarithmic-potential tail and ascending-endomorphism Ore functoriality (`Yin_S_A0051`):**
   With diagonal vacuum recovery of \(\Pi_\tau^{(k)}(\Lambda)\) settled by [L110 v6 Proposition 3](../ledger/Yin_L_A0110_v6.md#proposition-chebyshev-gns-vacuum-recovery) and the cyclic window bound settled by [L110 v6 Proposition 5(2)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings), recovering \(\mathcal P_\tau(\Lambda)\) from finite GNS balls still faces the logarithmic weight \(\int_0^{\varepsilon_r}u^{-1}\,\mathrm du=\infty\), and `(A6)` on \(\mathrm{BS}(1,2)\) requires symmetric pencil-level ascending-endomorphism Ore functoriality without pre-passing to \(\mathbb Z[1/2]\).
2. **Unit-circle adjoint poles in KVV tangents over \(\mathcal B(H)/\mathcal F(H)\) versus \(L^0(\mathcal N(G))\) and \(L^0(\mathcal M\bar\otimes\mathcal M^{\mathrm{op}})\) (`Yin_S_A0052`):**
   Evaluating \(T_{(\pi_1,\pi_2)}V_{\mathrm{nc}}(\mathbb CG;\mathcal W)\) on the one-sided target \(L^0(\mathcal N(G))\) inverts \(1-g\) ([PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001)) and on \(L^0(\mathcal M\bar\otimes\mathcal M^{\mathrm{op}})\) inverts \(1\otimes b^{\mathrm{op}}-b^2\otimes 1\) across rational closures ([L110 v6 Proposition 4(4)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-wstar-versus-rational-generation)), whereas evaluating at \(\pi_1=\pi_2=\bar\rho\) in \(\mathcal Q_{\mathrm{fin}}(\ell^2(G))=\mathcal B(\ell^2(G))/\mathcal F(\ell^2(G))\) hits continuous unit-circle poles of \(\mathrm{id}-\mathrm{Ad}_{\rho_g}\) at \(1\in\mathbb T\).
3. **Matrix-covariance correlation gap and Zariski-boundary membership \(\operatorname{rk}_\tau\in\mathfrak X_{\mathrm{Zar}}(\mathcal A)\) (`Yin_S_A0053`):**
   Restricting covariance test matrices in [C461](../claims/Yin_C_A0461_v1.md#statement) from \(M_k(\mathcal M)_+^\times\) to \(M_k(\mathbb C)_+^\times\otimes 1\) leaves a correlation deficit across non-free relations, and deciding analytically when \(\operatorname{rk}_\tau\in\mathcal P(\mathcal A)\) lands inside \(\mathfrak X_{\mathrm{Zar}}(\mathcal A)=\mathcal P_{\mathbb Z}(\mathcal A)\) confronts the universal \(V_*\) compression of [C561](../claims/Yin_C_A0561_v1.md#statement).

## Next Discriminating Step and Decision Conditions

On 20 December 2026 [C844](../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) and [R799](../audits/reviews/Yin_R_A0799_v1.md#finding) verified the axioms and the separation alternative on a fixed finitely presented torsion-free amalgam.
The missing step for A0004 is still integrality at the regular trace on general groups in its contract.
The distinction between two exact tensor measurements and the finite tests of S54 matters for any attempt at that step.

At Yin's direction the supplemental checks started with [joint spectral inversion, spectral mapping and analytic multiplicity](../ledger/Yin_L_A0114_v1.md).
The [common metric problem](../ledger/Yin_L_A0115_v1.md), [integration in measure](../ledger/Yin_L_A0116_v1.md) and [random sums](../ledger/Yin_L_A0117_v1.md) led to the [stationary method and scalar comparison](../ledger/Yin_L_A0120_v1.md).
[S65](Yin_S_A0065.md#route) led to the [tests on the competing representations](../ledger/Yin_L_A0123_v1.md).
[S68](Yin_S_A0068.md#route) gives [the first cohomology law](../ledger/Yin_L_A0125_v1.md) and [the polynomial column](../ledger/Yin_L_A0126_v1.md).
The [positive-time bound and the initial singular distribution](../ledger/Yin_L_A0118_v1.md) led to the [two-corner tests](../ledger/Yin_L_A0119_v1.md) of [S64](Yin_S_A0064.md#route).
In parallel, the [central polynomial test](../ledger/Yin_L_A0121_v1.md) removes a larger-ring hypothesis in the scalar comparison and yields the [power growth result](../ledger/Yin_L_A0122_v1.md).
The [constraints on the regular translates](../ledger/Yin_L_A0124_v1.md) still permit the independent-coordinate relations.
[S69](Yin_S_A0069.md#route) gives [the exact derivative criterion](../ledger/Yin_L_A0127_v1.md) and [the logarithmic costs](../ledger/Yin_L_A0129_v1.md).
[S70](Yin_S_A0070.md#route) gives [the disintegration and the smooth interval](../ledger/Yin_L_A0128_v1.md).
[S71](Yin_S_A0071.md#route) uses the [conditional law of a projection](../ledger/Yin_L_A0130_v1.md) on the image of a lattice.
[S72](Yin_S_A0072.md#route) gives [the product support inequality](../ledger/Yin_L_A0131_v1.md) and [the exact effect of added free generators](../ledger/Yin_L_A0133_v1.md).
[S73](Yin_S_A0073.md#route) identifies [similarity after a change of metric](../ledger/Yin_L_A0132_v1.md) and [normality with the original involution](../ledger/Yin_L_A0134_v1.md).
[S74](Yin_S_A0074.md#route) gives [all possible limiting eigenvalue probabilities near a given model](../ledger/Yin_L_A0135_v1.md).
The two chosen approximations may agree asymptotically on all relative inverse ranks while their eigenvalue limits differ.
[L136](../ledger/Yin_L_A0136_v1.md) settles the comparison from the original matrices down to the logarithmic moment, and [S75](Yin_S_A0075.md#route) gives [the joint order and its support restrictions](../ledger/Yin_L_A0137_v1.md).
[S76](Yin_S_A0076.md#route) classifies [uniformly comparable normal matrices](../ledger/Yin_L_A0138_v1.md).
[S78](Yin_S_A0078.md#route) identifies [the continuity points of the uniform tests](../ledger/Yin_L_A0139_v1.md), and [S77](Yin_S_A0077.md#route) distinguishes [comparison from intertwining](../ledger/Yin_L_A0140_v1.md).
[L141](../ledger/Yin_L_A0141_v1.md) determines the irreducible partitions on which uniform testing guarantees a simultaneous similarity.
[S79](Yin_S_A0079.md#route) gives [uniformity from fixed tests at an actual target](../ledger/Yin_L_A0142_v1.md).
[S80](Yin_S_A0080.md#route) realizes [the maximal ranks with fixed coefficients and fixed generated C*-algebra](../ledger/Yin_L_A0143_v1.md).
[S81](Yin_S_A0081.md#route) compares [the two ranks on a graph](../ledger/Yin_L_A0144_v1.md).
[S82](Yin_S_A0082.md#route) gives [sharp inequalities for conditioning by dimensions of intersections](../ledger/Yin_L_A0145_v1.md).
[S83](Yin_S_A0083.md#route) describes [the cone of components](../ledger/Yin_L_A0146_v1.md) and [S84](Yin_S_A0084.md#route) gives [its consequences for canonical ranks](../ledger/Yin_L_A0147_v1.md).
[S85](Yin_S_A0085.md#route) gives [the finite splitting and the complete two-arrow rank space](../ledger/Yin_L_A0148_v1.md) and [two matrices for uniform substitution](../ledger/Yin_L_A0149_v1.md).
[S86](Yin_S_A0086.md#route) gives [the exact role of a prescribed support](../ledger/Yin_L_A0150_v1.md).
[S87](Yin_S_A0087.md#route) gives [the conditional atom order and the quadratic test for all internal ranks](../ledger/Yin_L_A0151_v1.md).
[S88](Yin_S_A0088.md#route) and [S89](Yin_S_A0089.md#route) give [all extensions by a central variable](../ledger/Yin_L_A0152_v1.md) and [the distance to normal realizations](../ledger/Yin_L_A0153_v1.md).
[S91](Yin_S_A0091.md#route) proves [unique extension over every field extension of the center](../ledger/Yin_L_A0154_v1.md) for a simple complete regular ring.
[S90](Yin_S_A0090.md#route) identifies [the minimal field of one group](../ledger/Yin_L_A0155_v1.md), and [S92](Yin_S_A0092.md#route) gives [the maximal extensions, two-factor convergence and numerical recovery](../ledger/Yin_L_A0156_v1.md).
[S93](Yin_S_A0093.md#route) gives [the Galois orbit calculation](../ledger/Yin_L_A0157_v1.md), and [S94](Yin_S_A0094.md#route) determines [the central measure and its order](../ledger/Yin_L_A0158_v1.md).
[S95](Yin_S_A0095.md#route) tests this order for all scalar extensions of a fixed tracial rank.
[L159](../ledger/Yin_L_A0159_v1.md) gives the minimal boundary and the free Haar test.
[S96](Yin_S_A0096.md#route) relates maximality to singular variations under differentiation of the coefficients.
[L160](../ledger/Yin_L_A0160_v1.md) gives the first-order test, the differential span and the Taylor limits.
[S97](Yin_S_A0097.md#route) tests elementary divisors with regular noncommutative coefficients on curves.
[L161](../ledger/Yin_L_A0161_v1.md) recovers all ranks on such curves from scalar ideal powers and proves the product formula on invertible matrices over a rational function field with arbitrary ranked coefficients.
[S98](Yin_S_A0098.md#route) and [L162](../ledger/Yin_L_A0162_v1.md) recover the differential span from ordinary finite-rank cycles and the algebraic closure of the rank field from finite lists of vectors.
Compare the conditional law of S71 with the ordinary conditional expectation onto the diagonal subgroup in a direct product.
Determine what remains of the coarse extension before forming the affiliated tensor product.
Keep these supplemental proofs and their reviews separate from the contract chain.

## Evidence Pointers

- Four-layer Sylvester–KVV architecture \(\mathfrak D_1\)–\(\mathfrak D_4\), MF-versus-QD quotient non-invariance repair, `(A1)`/`(A2)` \(2\times 2\) calibrations, Propositions 1–5 (\(\mathcal P_{\mathbb Z}(\mathcal A)\subseteq\partial_e\mathcal P(\mathcal A)\), \(\mathcal U_{\operatorname{rk}_\tau}(\mathcal A)\cong\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)=D_{\mathcal A}\) on unital \(*\)-subalgebras, \(T_{(\pi_1,\pi_2)}V_{\mathrm{nc}}\cong\mathrm{Hom}_{\mathcal A^e}(\Omega^1(\mathcal A),\cdot)\), Chebyshev diagonal GNS vacuum recovery with \(F_2\) \(6\)-versus-\(8\) split, \(W^*\)-single-generator packing versus SOT rank drop and rational derivation bounds on \(G_{\mathrm{sc}}\), and raw inner-rank drops versus four-tier rank-preserving transformations, constructive \(K((t;\tau))\)/semifir integer-dimension embeddings, and \(\mathcal S_{\mathrm{fa}}\) Zariski-boundary collapse), and \(4\times 4\) \(\mathrm{BS}(1,2)/G_{\mathrm{sc}}\) kernel projection: [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture).
- Universal representation-trivial two-generator compression and Sylvester rank localization: [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), [C561](../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations), [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison), [Coh06-U001](../audits/literature/Coh06/Yin_U001.md#coh06-u001), [JZLA20-U001](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), and [FSP26-U001](../audits/literature/FSP26/Yin_U001.md#fsp26-u001).
- Matricial linearizations, free-probability variational capacities, and difference-differential/Fox interfaces: [BMS17-U001](../audits/literature/BMS17/Yin_U001.md#bms17-u001), [GGOW20-U001](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001), [KV12-U001](../audits/literature/KV12/Yin_U001.md#kv12-u001), [PT11-U001](../audits/literature/PT11/Yin_U001.md#pt11-u001), [C131 v4](../claims/Yin_C_A0131_v4.md#decision-prescribed-space), and [C_F0126](../claims/Yin_C_F0126_v1.md#yin_c_f0126).
