---
author: Yin
---
# Signed logarithmic-potential entropy, Gaussian-covariance duality, and amortized linear-pencil bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide individual finiteness and a uniform lower bound at bounded size and coefficient sum on torsion-free groups using regular prediction, integral frames and finite matrices built from the given convolution. Distinguish the full identity-coefficient-three class from signed trinomial squares. For four-entry bipartite tests the uniform question can be confined to $V_0$ while the individual question in general still allows the group to vary. Yin_S_A0110 studies resolvents and Yin_S_A0117 studies scaled commutation and positive Gram chains. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | After C1222 refuted `-C'k` on general boundedly invertible row/column-sum-$\le 3$ pencils over $V_*$ (C773), supply fixed-size singular-tail lower bounds (C608(4)) and restricted fixed-path-list (C736) or single-matrix number-field specialization pencil bounds feeding complex rank continuity (C726, with Yin_S_A0003); direct algebraic zero-product and comultiplication attacks proceed in Yin_S_A0099, Yin_S_A0111, and Yin_S_A0112. |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Compare fixed-size singular-tail costs, single-matrix Gaussian-covariance duality (C461 and C1203), low-spectrum congruence separations (C2495), and fixed-determinant inverse-square tail coefficients (C1852) on Chiodo's universal group $U$, $P_{\mathrm{fp}}$, and $V_0$ (`C2590`), while base-block zero-product and Hopf-square equations (`C1603(9)` and `C2166 v2`) proceed in Yin_S_A0111, Yin_S_A0112, and Yin_S_A0099. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Primary positive lower-bound route I for Priority-1 torsion-free `A0006`. Following L178, coordinate with Yin_S_A0110 on resolvents, Yin_S_A0117 on scaled commutation and Yin_S_A0003 on minimal failure. Prioritize the Brown radius test in C2922, which handles both original quantifiers. By C2919, a uniform additive error in the simultaneous approximation of three volumes already requires the desired bound. Keep real prediction at increasing precision and the coefficient-three and four-entry cases as separate tests. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0035](Yin_S_A0035.md#route) | Consolidates static $t=0$ arithmetic singular-tail and Gaussian-covariance duality obligations as an independent root route after positive-time free-Itô liberation smoothing on $[t_0,\infty)$ completed via C885, C907, and Yin_S_A0063. |
| feedback | [Yin_S_A0110](Yin_S_A0110.md#route) | Hands off active ownership of the L169 Proposition 1 subordination-collapsed integer-Gram pencil $M(c)=(1+c)T_0 T_0^*+EE^*\in M_m(\mathbb Z[G])$ and C2269 walk-delay series to Yin_S_A0110 while sharing C1203(7) all-prime frames, C2013 congruences, and C1894 right-translation specificity. |
| feedback | [Yin_S_A0117](Yin_S_A0117.md#route) | Split off on 1 January 2027 UTC to carry non-unit-modulus scaled rational commutations $PQ=2^{-6}QP$, one-sided contraction pairs, stationary-law denominator primes, and descending positive-Gram counterexample-versus-exclusion tests ([L178](../ledger/Yin_L_A0178_v1.md)). |
| feedback | [Yin_S_A0101](Yin_S_A0101.md#route) | Transfers the Dec 2026 central-expectation and single-infinite-support diagonal replacement barriers (`C2570`–`C2796` on `C2571` and `C2622`) to promoted paused root Yin_S_A0101 ([L178](../ledger/Yin_L_A0178_v1.md#conditional-expectations-and-single-infinite-support-diagonal-replacements)). |
| feedback | [Yin_S_A0025](Yin_S_A0025.md#route) | Retains fixed-size singular-tail state-cost (`C1201`–`C1202`) and all-prime integral-frame (`C1203`) dualities here while consolidating mod-$p^m$ divided residuals and `C2801`–`C2821` equal-weight signed-circuit folding back into paused root Yin_S_A0025. |
| feedback | [Yin_S_A0042](Yin_S_A0042.md#route) | Transfers $D(G)$ six-coordinate binary-entropy bounds (`C2414`–`C2436` and `C2562`) and all-length amenable-edge / Bernoulli permanence (`C2519 v4` and `C2534`–`C2536`) to Yin_S_A0042. |
| feedback | [Yin_S_A0003](Yin_S_A0003.md#route) | Pairs restricted pencil continuity (`C726` and `C736`) and transfers escaping-torsion, coset-kernel, and $\mathcal E(\mathcal T)$ locally indicable cover comparisons (`C2659`–`C2667`, `C2739`–`C2755`, and `C2822`–`C2848`) to Yin_S_A0003. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Generalizes C676 nonnegative submodular heights to amortized heights charging per-translation or per-$\ell^1$ deficits (C769). |
| feedback | [Yin_S_A0050](Yin_S_A0050.md#route) | Supplies exact positive-scale conditional submodularity $\mathcal V_\beta(C\mid S)=\mathcal V_\beta(C(I+e^{2\beta}S^*S)^{-1/2})$ (L163 v1 Proposition 1, qualified in L163 v2) and fixed-alphabet scalar covariance exclusion (C846) for Touchstone `T3`. |

<a id="current-question-and-mechanism"></a>
## Breakthrough Target and Mechanism

This route studies the omitted-zero Fuglede–Kadison logarithm \(\mathcal P_G\) on arbitrary torsion-free discrete groups \(G\), without requiring finite-quotient, amenable or class-\(\mathcal X\) approximation.
The first three mechanisms are summarized in [L178](../ledger/Yin_L_A0178_v1.md#capacity-identity-determinant-mahler-measure-and-discrete-rounded-entropy-compressions).

1. **Right-invariant random-order rounded-Gaussian conditional Shannon entropy and Bernoulli coding (`C1414`, `C1646`, `C2102`, `C2858`–`C2863`).**
   Under right-invariant uniform site priorities $U_x\in(0,1)$, [C1414](../claims/Yin_C_A1414_v1.md#statement) expresses $-\mathrm t\log(X^*X)$ on injective contractions as $\sum_{i=1}^n\mathbb E[-\log d_{o_i}^2]$, while projections at trace distance $a$ from $\mathbb Z$ on torsion-free groups carry determinantal sample entropy at least $-a\log a+10^{-6}a$ ([C1646](../claims/Yin_C_A1646_v1.md#statement)) and stationary incidence-forest cutting bounds small cycle-space cutting losses ([C2102](../claims/Yin_C_A2102_v1.md#decision-reviewed-incidence-forest)).
   [C2858](../claims/Yin_C_A2858_v1.md#finite-observations) discretizes continuous Euclidean prediction into finite-alphabet clipped rounded-Gaussian conditional Shannon entropies $D'_{a,F}$ over finite pasts $F$, recovering $\nu_G(B)$ from the $\log a$ slope and $\mathcal P_G(B)=\lim_{a\to\infty}D_a=\inf_{a\ge 1}D_a$ within uniform error $O(n/a)$, while [C2859](../claims/Yin_C_A2859_v1.md#statement)–[C2863](../claims/Yin_C_A2863_v1.md#statement) convert any $\mathcal P_G(B)<0$ into a finite-window Bernoulli code with strict one-site entropy drop.
2. **Gaussian-covariance, measured-cost, all-prime integral-frame, and Hankel-moment dualities (`C461`, `C1201`–`C1203`, `C2013`–`C2014`, `C2087`).**
   For injective positive $A\in M_k(\mathbb ZG)$, $\mathcal P_G(A)=\inf\{-\operatorname{Tr}_G\log C : C\in M_k(\mathcal N(G))_+^\times,\ \operatorname{Tr}_G(AC)=k\}$ ([C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities)), pairing positive covariances with relative-entropy state extensions $H_{\mathbb C[G]}(\tau_G\mid\varphi)<\epsilon$ ([C1201](../claims/Yin_C_A1201_v1.md#decision-reviewed-measured-cost)–[C1202](../claims/Yin_C_A1202_v1.md#decision-reviewed-energy-ratios)) and all-prime integral-frame infima ([C1203 (7)](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes)).
   One added coordinate over a fixed direct product imposes identity augmentation and fixed-modulus congruence simultaneously ([C2013](../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph)), linear-size repeated blocks recover $\mathcal P_G(A)$ from one inverse norm ([C2014](../claims/Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks)), and rank-$r$ Hankel power-trace moment costs converge to $4\exp(-2\mathcal P_G(A)/r)$ ([C2087](../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost)).
3. **Capacity, identity-determinant, Mahler-measure, and nonsofic two-generator $V_0$ compressions (`C2035`, `C2057`, `C2426`, `C2438`, `C2503`, `C2540`–`C2541`, `C2549`–`C2550`, `C2563`, `C2590`, `C2596`, `C2648`–`C2658`).**
   Unconditionally on torsion-free groups, $\mathcal P_G\ge 0$ holds for observed label count $\le 3$ (and $4$ through width $3$, [C2057](../claims/Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) and [C2063](../claims/Yin_C_A2063_v1.md#decision-reviewed-four-observed-labels)) and commuting selfadjoints with real monic polynomial values of spectral diameter $<4.019$ ([C2426](../claims/Yin_C_A2426_v1.md#decision-reviewed-torus-laws), [C2438](../claims/Yin_C_A2438_v1.md#decision-reviewed-finite-images), and [C2503](../claims/Yin_C_A2503_v1.md#decision-reviewed-diameter)), while sparse positive-power subsequences under an injective rectangular multiplier force $\mathcal P_G>-\infty$ ([C2035](../claims/Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) and [C2051](../claims/Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations)) and positive injective matrices with $\det(X_e)\le 2$ satisfy $\mathcal P_G(X)\in\{0,\log 2\}$ across all sizes $n$ ([C2550 (1)](../claims/Yin_C_A2550_v1.md#decision-reviewed-identity-determinant)).
   [C2550 (2)](../claims/Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) leaves positive injective scalars with identity coefficient three and all other coefficients in $\{0,1,-1\}$.
   [C2651](../claims/Yin_C_A2651_v1.md#decision-reviewed-minimal-trinomial-test) singles out signed trinomials under a separate Mahler measure condition on independent variables.
   [C2866](../claims/Yin_C_A2866_v1.md#statement) detects the trinomial squares by an integral pairing condition on a short vector and settles the sign for three distinct inverse pairs forming a triangle.
   Its cyclic example shows why the larger class still needs attention.
   [C2590 (2)](../claims/Yin_C_A2590_v1.md#decision-reviewed-two-letters) preserves the infimum of each template on $V_0$.
   For [the four-entry bipartite tests](../claims/Yin_C_A2658_v1.md#reductions), $V_0$ alone suffices for uniformity and for individual finiteness on finitely presented groups.
   The unrestricted individual test there permits varying two-generator groups.
4. **Detect the logarithm by the Brown support of an integral matrix.**
   [C2922](../claims/Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) gives an integral matrix \(T_m\) over the wreath product by the integers for which eventual containment in the disk of radius \(m\) detects individual finiteness.
   A common threshold detects uniform bounds, even allowing kernels.
   All positive power traces agree with those of a positive matrix bounded by \(mI\), so use the singular values of powers or the shift degree in the resolvent.

## Central Obstruction and Key Open Points

1. **Right-translation and canonical-trace specificity (`C1894`, `C2484`–`C2491`, `C2652`–`C2655`, `C2856`–`C2857`).**
   Abstract tracial $*$-rings matching cyclic traces on arbitrarily large balls with integer matrix ranks, simultaneous $\mathbb Z$-lattice Gram embeddings, and integer formal determinant series still diverge ([C1894](../claims/Yin_C_A1894_v1.md#decision-reviewed-translated-frames) and [C2652](../claims/Yin_C_A2652_v1.md#decision-reviewed-hermitian-criterion)–[C2655](../claims/Yin_C_A2655_v1.md#statement)).
   Set $K=\mathbb Z[1/2]\rtimes\mathbb Z$ with the doubling action.
   On $\mathbb F_2\times K$, [C2856](../claims/Yin_C_A2856_v1.md#statement) gives a nine-term divergence in faithful traces agreeing with the regular law on arbitrary balls and approaching it in norm.
   [C2857](../claims/Yin_C_A2857_v1.md#statement) uses $\mathbb F_4\times K$ for the factor version with a prescribed finite list of finitely generated infinite-index subgroups in the free group.
   That version has distance two from the regular law.
   Linear-sofic rank ultraproducts kill nontrivial central elements on diffuse hyperbolic torsion-free extensions (C2485 and C2487).
   [C2927](../claims/Yin_C_A2927_v1.md#decision-reviewed-scalar-comparison) gives opposite radius tests on a torsion-free group and a group with torsion even when all matrix norms and ranks over the ring generated by the pencil match.
   The integral modules of finite vectors also agree, while coefficient norms can differ by any prescribed exponential per site for a suitable one-site polynomial.
   [C2928](../claims/Yin_C_A2928_v1.md#decision-reviewed-free-translation) retains matching left and right actions for a proportion of labels tending to one.
   A single free translation reveals exponentially different real measurements even when the arithmetic tests for the resulting scalar have all Smith factors one.
   [C2929](../claims/Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) permits positive words in four generators whose proper subsets freely generate, with a prescribed interval of exact free rank and determinant sign.
   [C2931](../claims/Yin_C_A2931_v1.md#decision-reviewed-proper-actions) gives separate integral and unitary comparisons for every proper subset, keeping the whole signed matrix, its adjoint and the layers.
   These comparisons allow opposite logarithm tests even with all mixed ranks and operator norms matching.
   They cannot use one right intertwiner for all subsets.
   [C2930](../claims/Yin_C_A2930_v1.md#decision-reviewed-cubic-template) recovers both original questions on connected cubic covers with four positive labels, even on injective evaluations.
   Both orientations retain integral left inverses on every finite column restriction, and all word tests up to a prescribed sublinear scale have their free ranks and the integral sign.
   Seek a bound retaining the joint action of all four labels on the full cover, since any argument from these finite tests alone also applies to the divergent case with torsion.
2. **Survival of unbounded group relations under parameter compressions and finite-entropy baselines (`C1222`, `C2495`, `C2602`, `C2801`, `C2861`).**
   Capacity, $\det(X_e)$, and $V_0$ reductions leave group-word relations unrestricted as $c(A)$, $\det(X_e)$, or word length grows (and already at $\det(X_e)=3$ across varying words in $V_0$), detecting sparse-pencil losses $\asymp\log N$ (`C1222`) via graph energies requires $\ge\exp(N^\delta)$ support and energy ([C2602](../claims/Yin_C_A2602_v1.md#decision-reviewed-column-growth)), low-spectrum congruence realizations concentrate $1-1/N$ of mass in $(0,2^{-N}]$ ([C2495](../claims/Yin_C_A2495_v1.md#decision-reviewed-low-spectra)), and because torsion-free groups admit finite $\mathcal P_G(B)<0$ (`C2801`) and uniform finite Bernoulli entropy bounds even without sofic images ([C2861 (3)](../claims/Yin_C_A2861_v1.md#statement)), a single strict coding drop in `C2860` gives no contradiction by itself.

## Next Discriminating Step and Decision Conditions

1. **Control real volume loss under the full equations of the finite arrays.**
   [C2865](../claims/Yin_C_A2865_v1.md#statement) retains the original spectrum below a fixed gap even though every finite row selection has a signed integral section and all output residues from uniform independent inputs remain independent across sites.
   [C2868](../claims/Yin_C_A2868_v1.md#decision-reviewed-prices) reads [C1203 (7)](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) at the initial slopes of two local matrix prices.
   Agreement at any fixed number of valuation levels and even uniform errors of order $u^\alpha$ for every prescribed $\alpha<1$ do not control the slope difference.
   [C2869](../claims/Yin_C_A2869_v1.md#decision-reviewed-approximation-rates) rules out replacing ordinary rank by regular rank in the proposed height test even with just one prime in the denominators.
   A fixed saving in the exponent tests rank continuity, while vanishing savings recover the two original questions.
   [C2870 v2](../claims/Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) gives exact infima over ordinary integral arrays with one dyadic denominator and unit Smith factors at every prime.
   [C2871](../claims/Yin_C_A2871_v1.md#statement) gives equal heights, identical finite prices and arbitrarily close archimedean prices at every fixed sublinear exponent with unbounded difference of initial slopes.
   The convolution sizes grow on a fixed torsion-free group, while the two maps obey a norm comparison on every prescribed interval $1\le p\le p_0<2$ chosen before the construction.
   [C2874](../claims/Yin_C_A2874_v1.md#decision-reviewed-copied-index) recovers the full loss from a fixed positive scale by copying the row set of a maximal minor.
   [C2880](../claims/Yin_C_A2880_v1.md#decision-reviewed-single-column) removes the incidence matrix and needs only the coefficients of each individual column.
   At scale two test the mean increase of Rényi entropy of order one half on the normalized squared coefficients, over all columns of one dyadic orthogonal word on direct copies.
   Its supremum for an injective input $T$ of size $k$ equals twice the logarithm of the largest absolute column sum minus $2\mathcal P_G(T)/k$.
   For arbitrary kernels keep the regularization and correction of C2880 (2).
   A bound depending only on the original size and coefficient sum would handle the uniform question as well.
   Use the equations across the entire word.
   Almost all columns can nearly maximize their absolute norm ratios while still approaching the worst mean Hilbert logarithm.
   [C2875](../claims/Yin_C_A2875_v1.md#decision-reviewed-lift-counts) and [C2879](../claims/Yin_C_A2879_v1.md#decision-reviewed-weighted-lifts) exclude estimates by agreement of two lifts within a signed fiber, sampled uniformly or by magnitude.
   [C2876](../claims/Yin_C_A2876_v1.md#decision-reviewed-height-and-subsets) rules out submodularity on balanced choices and control of the absolute dyadic height by taking more translates.
   [C2919](../claims/Yin_C_A2919_v1.md#decision-reviewed-three-translates) permits simultaneous approximation of two log volumes but the additive deficit for three already detects the whole loss, even retaining all entries of the compressed Gram matrices.
   Set aside methods requiring a uniform additive error for those three on the same input subspace.
   [C2933](../claims/Yin_C_A2933_v1.md#decision-reviewed-output-volume) uses a second orthogonal word on the output and an angle condition to express the original loss as a limit of infima of relative volumes, including for singular inputs.
   [C2934](../claims/Yin_C_A2934_v1.md#decision-reviewed-tree-volumes) shows that the two absolute log volumes per unit must both diverge already on a fixed free group input, for arbitrary integral combinations approximating the range at bounded relative cost.
   [C2951](../claims/Yin_C_A2951_v1.md#decision-reviewed-relative-index) recovers the original loss up to a bounded term from the error in comparing a join to one summand under transport by a finite approximate action with small rank errors.
   A sharp index estimate forces such rank control at small relative lattice cost.
   [C2957](../claims/Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) retains the full questions with a norm gap for every pair of translates, in both orientations, even with arbitrary finite inverse moments in the injective test.
   [C2958](../claims/Yin_C_A2958_v1.md#decision-reviewed-all-elements) rules out subpower bounds in the size on the error in C2951 even at fixed gaps and fixed group.
   A bound using these conditions needs genuine size dependence or additional control on the original input.
   [C2952](../claims/Yin_C_A2952_v1.md#decision-reviewed-separate-selections) permits exact limiting joint volumes on separate subspaces for the free auxiliary action in C2919, even with the output projection condition.
   Requiring small angles for the individual columns at the same time fails already for finitely many relative tests.
   [C2961](../claims/Yin_C_A2961_v1.md#decision-reviewed-shared-paths) rules out avoiding that loss by using any family of shared binary choices in tensor products at sublogarithmic index cost.
   [C2966](../claims/Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) subtracts the contribution of the two constant paths in both comparisons.
   If a finite table forces one label to the identity in normalized Hilbert–Schmidt distance, the full limiting error remains.
   Enlarging the table using [C2964](../claims/Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) ensures this property.
   Otherwise [C2967](../claims/Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) allows a bounded error even for divergent loss, and [C2968](../claims/Yin_C_A2968_v1.md#decision-reviewed-sharp-orders) gives the sharp constant.
   Set aside a bound from this subtraction alone.
   [C2972](../claims/Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) matches all weights simultaneously when no power is forced to the identity.
   [C2973](../claims/Yin_C_A2973_v1.md#decision-reviewed-all-weights) shows that arbitrary tensor correlations add nothing to the worst single weight.
   [C2974](../claims/Yin_C_A2974_v1.md#decision-reviewed-moving-weights) gives logarithmic worst error in the coefficient budget at any other order greater than one.
   Set aside a bound from the full curve of weights for two summands.
   [C2998](../claims/Yin_C_A2998_v1.md#decision-reviewed-tensor-order) recovers the joint moments after normalization by the mean, up to simultaneous reversal, from scalar correlated tensor tests.
   [C2999](../claims/Yin_C_A2999_v1.md#decision-reviewed-two-position) detects the difference of two moment lists by a fixed two-position distribution and separates three-letter mixtures from their one-position data.
   [C3000](../claims/Yin_C_A3000_v1.md#decision-reviewed-three-translates) obstructs vanishing simultaneous error at three translates of one integral shear even with all pairwise table orders infinite.
   [C3001](../claims/Yin_C_A3001_v1.md#decision-reviewed-fourth-table) detects a forbidden projection assignment by scalar fourth moments even in the presence of the specified extra summands.
   [C3002](../claims/Yin_C_A3002_v1.md#decision-reviewed-cyclic-shear) forces a positive error for ordinary single-position volumes with finitely many powers of one shift on an integral six-dimensional shear.
   [C3003](../claims/Yin_C_A3003_v1.md#decision-reviewed-positive-scalar) obtains a positive scalar on an interval independent of the cycle length.
   [C3004](../claims/Yin_C_A3004_v1.md#decision-reviewed-amplified-error) adds the optimal errors exactly and gives logarithmic error in the coefficient sum on one fixed shift with a growing number of powers.
   [C3005](../claims/Yin_C_A3005_v1.md#decision-reviewed-worst-pair) bounds the simultaneous error by the worst pair deficit from the spectral bound.
   [C3006 v2](../claims/Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) permits mixed precisions at the letters and gives a fixed bound on the cubic templates for distinct residues with relative elements in the evaluation group.
   Set aside a lower bound from this product comparison alone.
   [C3007](../claims/Yin_C_A3007_v1.md#decision-reviewed-operator-weights) characterizes bounded excess loss at positive operator weights by one compression to coordinate sum zero.
   [C3008](../claims/Yin_C_A3008_v1.md#decision-reviewed-correlations) controls all correlated paths by the lowest one trace unit of this compression and a choice of phases.
   [C3009](../claims/Yin_C_A3009_v1.md#decision-reviewed-weight-dimension) computes the dimension factor in the leading loss for small overlaps.
   [C3010](../claims/Yin_C_A3010_v1.md#decision-reviewed-integral-enlargement) retains the full determinant questions when this loss divided by the original trace fraction tends to zero.
   [C3011](../claims/Yin_C_A3011_v1.md#decision-reviewed-word-tests) gives small errors at all correlated paths on that enlargement when no two table words are forced to agree.
   Forcing two to agree recovers the original difficulty at a single pair.
   Set aside a lower bound from small comparison errors alone, even at this relative scale.
   [C3046](../claims/Yin_C_A3046_v1.md#decision-reviewed-translate-sums) gives a lower bound of order \(M^{-7}\) for the compression on every list of at most \(M\) distinct translates in the evaluation group, in both orientations of the cubic cover.
   [C3047](../claims/Yin_C_A3047_v1.md#decision-reviewed-cubic-paths) also limits the small spectral mass, giving a comparison per tensor position bounded in terms of the girth alone when no two table words are forced to agree.
   Forcing two to agree still retains both original determinant questions on the same cubic inputs.
   Set aside a bound from this comparison alone even when the size of the list grows.
   For a determinant bound seek an estimate on the equations before separating the two log indices.
   Keep the paired output test for one map separate from joint approximation of its translates.
   Set aside bounds by absolute input height or by selecting only individual translates.
   [C2891](../claims/Yin_C_A2891_v1.md#decision-reviewed-carry-limits) controls all prefixes at once by the difference between the two orders of summing earlier carry contributions in [C2872](../claims/Yin_C_A2872_v1.md#decision-reviewed-carry-information).
   For the tree lift, low priorities cost nothing in this difference.
   Contributions at large distances require at least linearly many conditioning carries even with all earlier residues supplied.
   No bound on their number suffices at a fixed input and precision in the example of C2891 (8).
   Estimate the signed change of dependence across the boundary of the finite observation set when one residue is revealed.
   Keep the full set of carries, the original size dependence and the kernel correction in the noisy version.
   [C2916](../claims/Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) gives the determinant sign for finite conditional Gram spectra over a central torus.
   [C2917](../claims/Yin_C_A2917_v1.md#decision-reviewed-projected-powers) gives a logarithmic bound for torsion-free groups up to a computable excess over geometric mean diameter four, using linear growth of projected supports through a computable time.
   In [C2918](../claims/Yin_C_A2918_v1.md#decision-reviewed-cycle-costs) the rational changes in the cyclic restriction cancel the leading prime loss.
   [C2921](../claims/Yin_C_A2921_v1.md#decision-reviewed-phase-models) leaves arbitrary loss at fixed marginal laws, analytic moments and joint polynomial ranks when integrality is dropped.
   It attains the order \(s\log D/D\) in the sparse phase test with \(s+1\) terms in that larger class.
   Further work on concentration near \(\lambda^D=z\) requires a consequence of the full integral presentation beyond these data.
   [C2920](../claims/Yin_C_A2920_v1.md#decision-reviewed-boundary-weights) controls the closed disk case after removing exact zeros and detects divergence if the kernel dimensions stop growing below the Brown atom.
   In C2922 the corresponding scalar in the regular closure can be replaced by an exact threshold on integral matrices.
   [C2923](../claims/Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) gives an equivalent polynomial bound for the trace moment of order \(1/\log(n+2)\) of the normalized \(n\)-th integral power.
   A fixed positive exponent fails even at one scalar with zero logarithm on a torsion-free group.
   [C2924](../claims/Yin_C_A2924_v1.md#decision-reviewed-windows) identifies the additional spectral windows tested by increasing the order in the independent construction.
   A repeated scalar on the original sites can multiply the effective exponent by the full matrix size.
   [C2925](../claims/Yin_C_A2925_v1.md#decision-reviewed-single-column) converts the exact threshold to one column times one row approximating \(n+2\) copies of the normalized power.
   The change of the regularization bounds the second-order term even at equality.
   [C2926](../claims/Yin_C_A2926_v1.md#decision-reviewed-integer-vector) gives a prescribed integer vector and a positive scalar recursion using the entries of the powers and one free translation.
   Test whether the real squared coefficient sums in that recursion can be controlled by the individual label actions and where finite-place comparisons lose this control.
   [C2932](../claims/Yin_C_A2932_v1.md#decision-reviewed-exponential-copies) computes the error and quantile rates for exponential multiplicities in the independent construction.
   The zero drift lamp gives positive error rates for every fixed positive replication exponent.
   [C2935](../claims/Yin_C_A2935_v1.md#decision-reviewed-single-median) gives the omitted logarithm from the spectral median of one positive integral coefficient at power \(q^2+1\), shift degree \(q\), with one extra scalar coordinate.
   It bounds the deviation from a regularized quantity uniformly in the input, without a common rate for removing that regularization.
   [C3012](../claims/Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) gives the equivalent series of ordinary coefficient norms after a partial augmentation.
   [C3013](../claims/Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) preserves this test with one extra column and simultaneous changes of integral bases through a prescribed interval of translates.
   [C3014](../claims/Yin_C_A3014_v1.md#decision-reviewed-adelic-coefficients) replaces the norm by the archimedean value with a controlled error, but the geometric and finite-place data before pairing are the same as for the prepared zero input.
   [C3015](../claims/Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) retains both questions using a single identity coefficient after augmentation, including at the critical length.
   [C3016](../claims/Yin_C_A3016_v1.md#decision-reviewed-recovery) gives exact recovery even far below that length, with exponentially small effects of discrepancies in late moments on all the ratios there.
   [C3017](../claims/Yin_C_A3017_v1.md#decision-reviewed-moving-term) keeps one varying term with known change in the logarithm.
   [C3018](../claims/Yin_C_A3018_v1.md#decision-reviewed-prescribed-divergence) achieves opposite answers with one varying involution after arbitrarily long exact agreement, with computable integer observations on one group.
   [C3019](../claims/Yin_C_A3019_v1.md#decision-reviewed-log-correction) computes the bounded correction to each finite circuit logarithm.
   [C3020](../claims/Yin_C_A3020_v1.md#decision-reviewed-value-range) prescribes any upper semicomputable nonpositive logarithm along one conjugation orbit with computable integer tests, using torsion.
   [C3021](../claims/Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) uses bounded inverses in the endpoint contraction and keeps a lower bound by charging each operand separately.
   [C3022](../claims/Yin_C_A3022_v1.md#decision-reviewed-return-bounds) gives a lower bound for comparing three free shifts and a bounded-inverse formula for the power.
   [C3023](../claims/Yin_C_A3023_v1.md#decision-reviewed-invertible-size) keeps a bounded inverse at every finite circuit with the indicated marker input.
   [C3024](../claims/Yin_C_A3024_v1.md#decision-reviewed-invertible-orbit) gives an unbounded loss on just one moving entry under the respective rank failure, using the other marker patterns to dominate the mixed terms.
   A general torsion-free bound on these invertible orbits would therefore already prove the rank assertion.
   [C3027](../claims/Yin_C_A3027_v1.md#decision-reviewed-interval) supplies an interval with one varying term and an absolutely summable inverse on torsion-free solvable groups.
   [C3028](../claims/Yin_C_A3028_v1.md#decision-reviewed-all-finite-logarithms) attains all finite logarithms by varying size, with a sublinear size bound for large negative targets.
   [C3029](../claims/Yin_C_A3029_v1.md#decision-reviewed-weighted-intervals) retains the full distribution of the intermediate values as regularization parameters, with error independent of the lower spectral bound.
   [C3030](../claims/Yin_C_A3030_v1.md#decision-reviewed-one-entry-precision) gets prescribed absolute precision with a single entry by making the total mass in the estimate small while retaining an atom at zero.
   [C3031](../claims/Yin_C_A3031_v1.md#decision-reviewed-two-entries) uses a second occurrence of the same conjugate for exact correction.
   The torsion-free version still uses rank failure.
   For one occurrence a correction sharing the same multiplication would require control of the mixed terms even at the smallest scale of the interval in C3027.
   [C3033](../claims/Yin_C_A3033_v1.md#decision-reviewed-total-length) controls whole subgroups of stable letters when the active addresses are disjoint.
   [C3034](../claims/Yin_C_A3034_v1.md#decision-reviewed-single-generator) permits unbounded intervening words around powers of a single generator, with a bound on the number of powers.
   [C3035](../claims/Yin_C_A3035_v1.md#decision-reviewed-all-scales) retains this test through all scales and allows the lamp action to factor through a quotient killing the original data.
   [C3036](../claims/Yin_C_A3036_v1.md#decision-reviewed-measure-separation) gives separation in measure even with unbounded complex parameters, by counting independent coordinates on a limiting graph.
   [C3041](../claims/Yin_C_A3041_v1.md#decision-reviewed-specialization) tracks all the row bases to give one specialization over a normal subgroup for simultaneous rank and volume comparisons.
   [C3042](../claims/Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) gives the sharp bound \(\lceil k/2\rceil\) in the limit for the smooth scalar, and a finite integrated estimate in the locally indicable extension.
   [C3043](../claims/Yin_C_A3043_v1.md#decision-reviewed-finite-specialization) gives finite tests for the specialization, including a computable fraction of the length radius for the groups under consideration.
   [C3044](../claims/Yin_C_A3044_v1.md#decision-reviewed-uniform-integrals) uses the uniform scalar bounds of [C2709](../claims/Yin_C_A2709_v1.md#decision-reviewed-minor-scales) to control the integral up to the sharp rank at those lengths.
   This rules out the growth required by [C2712](../claims/Yin_C_A2712_v1.md#decision-reviewed-reflected-approximation) there.
   [C3045](../claims/Yin_C_A3045_v1.md#decision-reviewed-polynomial-action) gives a rank lower bound from every measurable substitution over the normal subgroup, together with the logarithmic bound up to that rank.
   In particular a nonconstant polynomial in the smooth coefficient between a single column and row has the full estimate.
   [C3061](../claims/Yin_C_A3061_v1.md#decision-reviewed-amplitude) preserves the comparison under the first reflection while prescribing small changes under a second reflection with atomless ratio.
   [C3062](../claims/Yin_C_A3062_v1.md#decision-reviewed-two-entries) uses the exchange of pairs twisted by this reflection.
   Two occurrences already allow arbitrarily slow decay on the positive spectrum at full rank with the adjusted smooth coefficient.
   The group can have an abelian subgroup of index two and the commuting estimates are uniform over these choices.
   [C3063](../claims/Yin_C_A3063_v1.md#decision-reviewed-constant-arc) controls the determinant factor by a smooth nonnegative circle function, provided it has a constant positive arc at zero.
   Its correction keeps the analytic multiplier of that function separate from the function itself.
   [C3064](../claims/Yin_C_A3064_v1.md#decision-reviewed-levels) gives the distance needed to reach a specified value from a flat zero, up to absolute factors.
   [C3065](../claims/Yin_C_A3065_v1.md#decision-reviewed-variable-rank) identifies the series deciding when pointwise ranks on the torus can vary with a finite negative logarithmic moment of given order.
   [C3066](../claims/Yin_C_A3066_v1.md#decision-reviewed-klein-scalar) realizes any scalar rank in \((1/2,1]\) on the Klein bottle group by imposing one central relation on the two-occurrence example.
   The same rank permits a positive count tending to zero arbitrarily slowly at every strict relaxation of the logarithmic Fourier threshold.
   [C3067](../claims/Yin_C_A3067_v1.md#decision-reviewed-real-minors) gives the sharp integer rank criterion at any positive moment order for real coefficients on all the inversion extensions.
   It uses even rank over the formal Laurent field at \(s^2=-1\).
   [C3068](../claims/Yin_C_A3068_v1.md#decision-reviewed-complex-rank) shows why the real assumption matters, by a complex dyadic example of rank one half with a square root positive count and only three powers of the inverted generator.
   [C3069](../claims/Yin_C_A3069_v1.md#decision-reviewed-finite-cosets) forces an open set of full coset rank for one smooth coefficient and \(N\) finite terms on the remaining cosets, already at \(N-1\) continuous derivatives, under its distinct residue condition.
   [C3070](../claims/Yin_C_A3070_v1.md#decision-reviewed-one-input) recovers the single occurrence rank formula under a moment condition at a finite cyclic quotient with the coprimality hypothesis.
   [C3071](../claims/Yin_C_A3071_v1.md#decision-reviewed-character-extensions) passes the test to the action on the lattice and gives simultaneous invertibility over the original lattice when some finite term acts nontrivially.
   [C3072](../claims/Yin_C_A3072_v1.md#decision-reviewed-square-index) separates the open-set question from the moment test with one finite term at square index.
   [C3073](../claims/Yin_C_A3073_v1.md#decision-reviewed-second-coset) gives a sufficient approximation test on a single region of C3066 without duplicating the integral pivot.
   [C3074](../claims/Yin_C_A3074_v1.md#decision-reviewed-unitaries) measures the logarithmic deviation of C1191 with one scalar unitary and recovers absolute size in a two by two test.
   [C3075](../claims/Yin_C_A3075_v1.md#decision-reviewed-trace-column) gives the single scalar test over two central variables with a sharp trace comparison at every cutoff.
   [C3076](../claims/Yin_C_A3076_v1.md#decision-reviewed-opposite-corrections) gives opposite entropy corrections in the angle and in the distribution of Fourier energy.
   [C3077](../claims/Yin_C_A3077_v1.md#decision-reviewed-consecutive-powers) proves strict decrease at all positive frequencies for the finite unitary of [C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers).
   [C3078](../claims/Yin_C_A3078_v1.md#decision-reviewed-finite-observations) gives a finite observation test with increasing accuracy, no kernel input and the two entropy comparisons.
   [C3079](../claims/Yin_C_A3079_v1.md#decision-reviewed-profile) gives the sharp profile criterion on the full spectral interval.
   [C3080](../claims/Yin_C_A3080_v1.md#decision-reviewed-two-points) recovers each positive logarithmic moment up to comparison at two fixed positions while all finite local values equal the geometric value.
   [C3081](../claims/Yin_C_A3081_v1.md#decision-reviewed-least-norm) gives the least real norm through each dyadic scale from the identity reference.
   A bounded forward map on all scales imposes a finite first inverse moment, which is too strong.
   [C3082](../claims/Yin_C_A3082_v1.md#decision-reviewed-exterior-comparison) computes the exponential and residual factors for the zero reference with all scale parameters imposed simultaneously.
   [C3083](../claims/Yin_C_A3083_v1.md#decision-reviewed-integral-shear) attains the real optimum up to constants by one integral shear after changing the auxiliary column.
   The integral basis requirement alone therefore does not control the residual loss in this test.
   [C3084](../claims/Yin_C_A3084_v1.md#decision-reviewed-consecutive-translates) locates the square root number of translates at which even the scalar one fails the enlarged test.
   [C3085](../claims/Yin_C_A3085_v1.md#decision-initial) proposes failure of every such enlargement with window length tending to infinity on the unrestricted class.
   Before relying on it, independently check the narrow band of the cyclic matrices, passage through all the registers and selection of the orders.
   The construction uses torsion.
   The open issue for A0006 is an upper bound or a counterexample for the normalized sum at one translate on torsion-free groups.
   [C3037](../claims/Yin_C_A3037_v1.md#decision-reviewed-coefficient-descent) descends the regular closure over the original coefficient ring and compares the fields in the free product tests.
   [C3038](../claims/Yin_C_A3038_v1.md#decision-reviewed-quotient-groups) gives the two determinant reductions at a common finite denominator for the quotient action, with the original marks unrestricted.
   [C3039](../claims/Yin_C_A3039_v1.md#decision-reviewed-orbit-sums) embeds the zero sums over the kernel orbits into regular modules when the stabilizers are free factors.
   [C3040](../claims/Yin_C_A3040_v1.md#decision-reviewed-induced-actions) obtains these stabilizers for the original induced actions by choosing the extensions on a tree of sites.
   With the same denominator hypotheses on the regular wreath product, the two determinant questions now reduce to that product.
   Test passage from the acting group to its regular wreath product by comparing a matrix with its extreme coefficients in the lamp variables at the actual rank.
   Further use of the coefficient criterion needs an upper bound using torsion-freeness, beyond positivity and separation into independent sites.
   Resume the restriction construction itself only with a way of keeping a net loss after the changes.
2. **Test the remaining short supports.**
   For identity coefficient three, apply the two-coset inequalities of C2866 to configurations outside the isolated triangle and look for the short-vector criterion or a direct estimate when every nonzero integral energy is at least three.
   For two inverse pairs [C2908](../claims/Yin_C_A2908_v1.md#decision-reviewed-six) gives a negative relation through six and bounds the loss even with a kernel except possibly for \(a^2 b a=b^2\) and \(a^2 b^2=ba\) with opposite signs.
   The exceptions require a nonamenable group of finite abelianization and no shorter relation.
   [C2905](../claims/Yin_C_A2905_v1.md#decision-reviewed-radius-nine) forces an additional relation through length eighteen, with many sites identified on the outer sphere if this is sharp.
   Resume this two-pair test only with a way to control the forced quotients.
   The reduction does not bound the number of inverse pairs at larger coefficient sums.
   For unrestricted inputs prioritize the power test in part 1, retaining the conditional dependence question and the simultaneous construction or obstruction in S0117.
   For larger supports start with the forced returns in lengths three to five and test their overlap with the prescribed triangles.
   For trinomial squares use the cross-scale constraints in [Yin_S_A0110](Yin_S_A0110.md#route).
   On [four-entry bipartite matrices](../claims/Yin_C_A2656_v1.md#statement), use simultaneous direction tests, signed returns and [Hankel measurements](../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost) subject to the group quantifiers above.
3. **Coordinate the next choice of method.**
   Keep the $M(c)$ resolvents with [Yin_S_A0110](Yin_S_A0110.md#route) and the $PQ=2^{-6}QP$ and positive Gram chains with [Yin_S_A0117](Yin_S_A0117.md#route).
   If a proposed estimate depends only on ordinary heights growing with the auxiliary dimension, test it first on the sparse invertible family in [C1222](../claims/Yin_C_A1222_v1.md#consequences).
   For the tensor comparison, keep the coefficient support finite and the full regular trace even when testing stability under small perturbations of the columns.

### Curtailed Sub-branches and Reconsideration Conditions

1. **Class-$\mathcal X$ orderable / locally indicable quotients, motion / small-cover trinomial tests, narrow norm shells $\|B\|\le 3/\sqrt 2+2^{-\alpha N}$, metabelian $>2$-moments, and extra unbounded-size normal forms (`C1359 v2`, `C1418`–`C1880`).**
   *Downstream barrier:* $P_{\mathrm{fp}}$ and $V_0$ have no nontrivial class-$\mathcal X$ or sofic quotients ([C1359 v2](../claims/Yin_C_A1359_v2.md#consequences) and [C2590](../claims/Yin_C_A2590_v1.md#decision-reviewed-two-letters)), fixed norm $>3/\sqrt 2$ restores full `A0004` ([C1764](../claims/Yin_C_A1764_v1.md#decision-reviewed-full-norm-tests)), and unbounded-size encodings preserve Higman word-problem complexity.
   *Reconsideration condition:* Work directly on $V_0$ and the $\det(X_e)=3$ / four-entry bipartite benchmarks unless a reduction bounds $N$ or eliminates a quantifier.
2. **Non-equivariant frame bounds, abstract formal-determinant / changed-trace models, unmodified finite-cut tensor densities, and bare strict-entropy-drop arguments (`C1894`, `C2526`, `C2559`–`C2564`, `C2600 v2`, `C2602`, `C2652`–`C2677`, `C2856`–`C2863`; [L178](../ledger/Yin_L_A0178_v1.md)).**
   *Downstream barrier:* Models lacking right-translation equivariance or finite $\mathbb ZG$ support diverge (`C1894`, `C2560`, `C2564`, `C2856`–`C2857`), unmodified finite cuts recover exponentially small rank density (`C2526`), endpoint contact alone keeps bounded inverse trace (`C2600 v2`), and single strict coding savings already occur at finite $\mathcal P_G<0$ (`C2801` and `C2861(3)`).
   *Reconsideration condition:* Require explicit right-translation equivariance, finite $\mathbb ZG$ support, and precision-$a\to\infty$ divergence separation at one fixed matrix.
3. **Heisenberg Weyl encodings, top-layer-$2L$ carries, guarded/commuting interval markers, and one-sided unweighted perfect-group coset cuts (`L173 v3`, `C2170 v2(3)`, `C2179`, `C2214`–`C2250`, `C2288`, `C2653`).**
   *Downstream barrier:* Right-orderability on Heisenberg factors forces $\mathcal P\ge 0$ on simple cubic Weyl encodings ([L173 v3](../ledger/Yin_L_A0173_v3.md#what-the-regular-trace-sees)), top-layer carry erasure holds on `C1114`'s involution counterexample ([C2170 v2 (3)](../claims/Yin_C_A2170_v2.md#statement)), guarded or commuting infinite-order interval replacements have finite/nonnegative logarithms (`C2214`, `C2243`, `C2249`, `C2288`), and perfect-group bypasses defeat one-sided abelian-coset cuts (`C2653`).
   *Reconsideration condition:* Revisit carries only at interior Poisson layers coupled to torsion-freeness; infinite-support diagonal replacements and multi-prime circuits are governed by their paused roots [Yin_S_A0101](Yin_S_A0101.md#route) and [Yin_S_A0025](Yin_S_A0025.md#route).
4. **Scored bases and values at prescribed finite places.**
   [C2881](../claims/Yin_C_A2881_v1.md#decision-reviewed-scored-bases) matches all translated minors through any prescribed order in their zero patterns, valuations and relative unit residues at any prescribed finite set of primes.
   The same input admits two such words whose real means separate without bound along a family of increasing sizes.
   [C2885](../claims/Yin_C_A2885_v1.md#decision-reviewed-oscillation) shows that matching these data at fixed input and multiplicity leaves the entire range of the mean of a concave function of the column energies.
   The corrected range over all multiplicities recovers the original logarithm.
   [C2886](../claims/Yin_C_A2886_v1.md#decision-reviewed-precision) retains the full range even with $o(D)$ relative digits at two through every prescribed order $D^{o(1)}$, where $2^D$ is the final clearing power.
   At order one, $D+2$ such digits recover the real matrix by integer lifting.
   Set aside improvements to this range based only on the data in the first regime.
   Revisit when the estimate uses real sizes, genuinely simultaneous control of all primes, growing precision at odd primes or higher orders tied to the final denominator.
5. **Full restriction of the sparse examples.**
   [C2896](../claims/Yin_C_A2896_v1.md#decision-reviewed-output-divisibility) rules out bounded size with at most linearly many extra coordinates in the index for the prescribed lists of C1222, even after the tree construction and embeddings.
   [C2938](../claims/Yin_C_A2938_v1.md#decision-reviewed-twisted-changes) tests a different presentation using one finite-dimensional twist and both orders of reduction at a table prime.
   Each change separately needs many nonintegral coordinates under the indicated character extensions.
   The cyclic example meets the rank scale and cancels all the real loss.
   [C2939](../claims/Yin_C_A2939_v1.md#decision-reviewed-prime-torsion) uses the algebraic kernel after a quotient to force trace-zero torsion at each denominator prime of \(n/D\), without character extensions.
   The cyclic example allows every such denominator.
   Return to this transfer if a construction retains the loss with these quotient constraints or if a bound can relate the cost of the changes to the full regular logarithm.
   Keep the separate-depth requirement for the unmodified blocks when the algebraic row cokernels agree.
   Reconsider exact compression with a different module, a controlled cost for larger stabilization or a transfer of small subspaces alone.
   The inverses in [C1620](../claims/Yin_C_A1620_v1.md#size-depth-and-inverse-norm) already act in every unitary representation, so the unitary kernel quotient alone cannot detect those examples.

## Evidence Pointers

- Full Dec 2026 – Jan 2027 exploration synthesis, capacity / $\det(X_e)$ / Mahler / $V_0$ reductions, and rounded-Gaussian conditional Shannon entropy: [L178](../ledger/Yin_L_A0178_v1.md#capacity-identity-determinant-mahler-measure-and-discrete-rounded-entropy-compressions), [C2540](../claims/Yin_C_A2540_v1.md#decision-reviewed-capacity-gap)–[C2541](../claims/Yin_C_A2541_v1.md#decision-reviewed-finite-tuples), [C2549](../claims/Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support)–[C2551](../claims/Yin_C_A2551_v1.md#decision-reviewed-stable-order), [C2563](../claims/Yin_C_A2563_v1.md#decision-reviewed-forests), [C2590](../claims/Yin_C_A2590_v1.md#decision-reviewed-two-letters), [C2596](../claims/Yin_C_A2596_v1.md#decision-reviewed-long-paths), [C2640](../claims/Yin_C_A2640_v1.md#decision-reviewed-first-betti-bounds)–[C2651](../claims/Yin_C_A2651_v1.md#decision-reviewed-minimal-trinomial-test), [C2656](../claims/Yin_C_A2656_v1.md#statement)–[C2658](../claims/Yin_C_A2658_v1.md#reductions), and [C2858](../claims/Yin_C_A2858_v1.md#finite-observations)–[C2863](../claims/Yin_C_A2863_v1.md#statement).
- Gaussian-covariance, measured-cost, all-prime integral-frame, congruence-pivot, Hankel-moment, and random-ordering baselines: [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height), [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss), [C1108](../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence), [C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail), [C1201](../claims/Yin_C_A1201_v1.md#decision-reviewed-measured-cost)–[C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames), [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths), [C1359 v2](../claims/Yin_C_A1359_v2.md#consequences), [C1414](../claims/Yin_C_A1414_v1.md#statement), [C1603](../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power)–[C1604](../claims/Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests), [C1646](../claims/Yin_C_A1646_v1.md#statement), [C1852](../claims/Yin_C_A1852_v1.md#decision-reviewed-transient-coefficients), [C1894](../claims/Yin_C_A1894_v1.md#decision-reviewed-translated-frames), [C2013](../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph)–[C2014](../claims/Yin_C_A2014_v1.md#decision-reviewed-repeated-blocks), [C2035](../claims/Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy), [C2051](../claims/Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations), [C2053](../claims/Yin_C_A2053_v1.md#decision-reviewed-primitive-walks), [C2057](../claims/Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights), [C2063](../claims/Yin_C_A2063_v1.md#decision-reviewed-four-observed-labels), [C2087](../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost), [C2102](../claims/Yin_C_A2102_v1.md#decision-reviewed-incidence-forest), [C2151](../claims/Yin_C_A2151_v1.md#decision-reviewed-reflection-walks), [C2154](../claims/Yin_C_A2154_v1.md#decision-reviewed-path-count), [C2426](../claims/Yin_C_A2426_v1.md#decision-reviewed-torus-laws), [C2438](../claims/Yin_C_A2438_v1.md#decision-reviewed-finite-images), [C2495](../claims/Yin_C_A2495_v1.md#decision-reviewed-low-spectra), [C2503](../claims/Yin_C_A2503_v1.md#decision-reviewed-diameter), [C2602](../claims/Yin_C_A2602_v1.md#decision-reviewed-column-growth), [C2856](../claims/Yin_C_A2856_v1.md#statement)–[C2857](../claims/Yin_C_A2857_v1.md#statement), [L163 v1](../ledger/Yin_L_A0163_v1.md#proposition-exact-finite-scale-identities), [L163 v2](../ledger/Yin_L_A0163_v2.md#triangular-elimination-on-supports), [L168](../ledger/Yin_L_A0168_v1.md#cohomology-and-variational-reduction), [L169](../ledger/Yin_L_A0169_v1.md#subordination-collapse-to-g), and [L173 v3](../ledger/Yin_L_A0173_v3.md#what-the-regular-trace-sees).
