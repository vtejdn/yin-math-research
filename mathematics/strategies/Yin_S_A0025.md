---
author: Yin
---
# Combining prime factorizations while controlling the size and coefficients of a single operator

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide how far simultaneous modular factorizations can lower the omitted-zero logarithmic determinant at fixed size, at bounded coefficient norm, and on a single integral matrix, separately for general and torsion-free groups. |

## Route

| Field | Value |
| --- | --- |
| disposition | paused |
| priority | Paused as an independent root route (with no subroutes, updated via L178) after C1108 and C1114 refuted universal single-matrix determinant class on finitely presented groups with torsion, C1222 realized arbitrary decreasing integrable logarithmic singular-value depth lists on sparse boundedly invertible pencils over $V_*$, C2801 upgraded C1108's short integer circuits to equal residual weights $a_b=1$, and C1273–C1298, C2488–C2513, C2575, C2661–C2663, C2680–C2686 v2, and C2802–C2821 exposed dense-subgraph coverage, program-transport, $\Omega(P^\eta/\log P)$ dividing-relation / private-coordinate, and all-table-prime $Q$-denominator stable-splitting barriers; active torsion-free positive lower-bound and rational-scaling tests proceed in Yin_S_A0049, Yin_S_A0110, and Yin_S_A0117, and this route reopens only for a mechanism supplying $\ge\Omega(P^\eta/\log P)$ independent dividing relations or bypassing the all-table-prime $Q$-denominator splitting barrier of `C2814`–`C2821`. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0013](Yin_S_A0013.md#route) | Promoted from Yin_S_A0013 to an independent root route for multi-prime simultaneous compression and linear-circuit complexity, while single-prime $p$-adic completions proceed in Yin_S_A0037. |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#route) | Refuting the uniform $-C_G k\log(2+\|A\|_{\ell^1})$ bound led to combining rank-deficient factorizations across distinct primes. |
| feedback | [Yin_S_A0023](Yin_S_A0023.md#route) | Spectral mass near rational values of large denominator lowers $\mathcal P_G$ only when multi-scale realization overhead stays sublinear in the accumulated negative logarithm. |

<a id="current-question"></a>
<a id="comparing-the-two-evaluations"></a>
<a id="powers-of-the-error-in-a-modular-inverse"></a>
<a id="relations-over-the-completion-at-a-prime"></a>
<a id="a-shorter-lift-using-distinct-products"></a>
## Breakthrough Target and Mechanism

The [split prime construction in C1108](../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) gives injective matrices on finitely presented torsion-free groups whose negative logarithms divided by their circuit sizes grow faster than every power of the logarithm of those sizes.
The total logarithm of the pivots remains small because each table uses only its own primes.
[Finite differences and binary shifts](../claims/Yin_C_A1107_v1.md#decision-reviewed-convolution) pay for the integral quotient.
[Signed recovery with deterministic colors](../claims/Yin_C_A1110_v1.md#decision-reviewed-recovery) saves a power in the number of translations and in the additions between them.
This resolves the unrestricted question about one matrix by [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template).
[C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) preserves injectivity during the circuit comparison by imposing both first-return equations.
On general groups this gives a scalar with an explicit tail in a finite presentation.
The conditional torsion-free version still uses the half projection and retains a matrix.

[C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) removes the singular central pivot using two free copies.
On one fixed finitely presented torsion-free group, the smallest singular values of sparse boundedly invertible pencils can have any prescribed decreasing integrable list of logarithmic depths in the rescaling there.
This removes a possible restriction on the shape of the loss in growing matrix sizes.
It leaves the problem of implementing a sequence of such pencils in one matrix.

There is a separate source of heavy tails even with determinant one.
[C1220](../claims/Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) sends a centered logarithm with negative tail \(c/t^2\) to one with tail asymptotic to \(c\log(t)/t^2\) by a single wreath product.
The coefficient for an asymmetric stable law in the associated walk requires the order of the beta factors in [C1224](../claims/Yin_C_A1224_v1.md#decision-reviewed-asymmetric-loss).
[C1223](../claims/Yin_C_A1223_v1.md#decision-reviewed-wreath-depth) puts every finite depth in one two-generator torsion-free elementary amenable group and evaluates the logarithmic loss as the depth grows.
At depth \(N\) the mean negative logarithm is asymptotic to \((\log N)/2\).
A geometric mixture with ratio \(\sin(\pi a)/(\pi a)\) has critical order \(1+a\), with divergence at equality for every \(0<a<1\).
[C1226](../claims/Yin_C_A1226_v1.md#decision-reviewed-logarithmic-power) computes the correction by a power of \(\log t\).
[C1229](../claims/Yin_C_A1229_v1.md#decision-reviewed-amplitude) gives the exact leading coefficient and shows that the conditional depth of a singular value below \(e^{-t}\) has normal fluctuations of size \(\sqrt{\log t}\).
[C1228](../claims/Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) realizes the critical exponent with any prescribed power of \(\log t\) up to constant factors by a single integral element of an elementary amenable group.
It uses one commutator to test how many of the sampled positions are allowed.
The associated walk has a stationary potential even for asymmetric inputs, including the two endpoints of the exponent interval, by [C1227](../claims/Yin_C_A1227_v1.md#decision-reviewed-reflected-potential).
[C1231](../claims/Yin_C_A1231_v1.md#decision-reviewed-counter) reaches critical order one with a finite logarithmic integral by making the length of the interval exponential in a binary string length.
The counter needs both the independent bit projections and a reversible update.
[C1232](../claims/Yin_C_A1232_v1.md#decision-reviewed-depth-recovery) identifies all bounded local limits of the rescaled mixture at growing wreath depth.
The Gaussian convolution is injective on its admissible measures, so even the amplitude of a possible oscillation is constrained by the distribution of depths.

A second construction fixes the integral word and varies periods.
[C1233](../claims/Yin_C_A1233_v1.md#decision-reviewed-computable-rates) gives arbitrarily slow decay of \(tF_B(t)\) along a sequence even in solvable groups separated by finite \(2\)-groups.
Here \(F_B(t)\) is the mass of \((0,e^{-t})\) for the integral Gram element \(B\).
[C1234](../claims/Yin_C_A1234_v1.md#decision-reviewed-tunable-loss) produces an exponential law on the scale of a first return, with a choice of two periods that tunes its rate to any small positive target up to vanishing relative error.
[C1235](../claims/Yin_C_A1235_v1.md#decision-reviewed-coded-periods) allows a different pair for each binary string.
Infinite periods can change the logarithmic determinant, with an explicit interval of values in the single-coordinate case.
Using only finite periods keeps that determinant constant.
For a geometric length and independent fair bits [C1236](../claims/Yin_C_A1236_v1.md#statement) tests the desired tail \(f(t)\) by counting the large terms of \(e^j f(e^j)\).
Every decreasing regularly varying tail with index below \(-1\) is possible and conditioning on the small spectrum recovers a gamma law for the rate.
For index \(-1\) the count can exclude integrable tails in this family.
[C1237](../claims/Yin_C_A1237_v1.md#decision-reviewed-critical-tails) removes that restriction for index \(-1\).
Every eventually decreasing integrable target of that index occurs with a common word and constant logarithmic determinant.
A prefix specifies the number of digits of a counter, while each carry needs to read only a prefix of geometrically distributed length.
The growth of the mean logarithm with the length of an interval cancels the reciprocal length in its start weight.
The resulting counts are mixtures of exponentials.
[C1243](../claims/Yin_C_A1243_v1.md#decision-reviewed-threshold-shift) selects one position in each interval and concentrates the large part of the inverse on one column times one row.
The two column estimates in [C1242](../claims/Yin_C_A1242_v1.md#decision-reviewed-counter-graphs) keep the displacement of the logarithmic threshold bounded in passing to a group ring element.
Every eventually nonincreasing nonnegative integrable tail occurs up to that displacement and an exponentially small error in mass.
In particular the equivalent \(F_B(t)\sim f(t)\) holds whenever \(f(t+1)/f(t)\rightarrow1\).
For tails with jumps it remains to determine how accurately one can place the jumps themselves.
Any promotion to the torsion-free case has to account for the projections used to count or delimit the depth.

Three earlier estimates delimit the remaining torsion-free problem.
- **Growing-complexity spectral accuracy (`C761`, `C762`):** On single finitely presented groups satisfying all-power modular stable finiteness $\mathrm{SF}_+^\infty$, positive integral matrices $K\equiv I_t\pmod r$ achieve prescribed Mahler-measure loss $\log\delta\le\mathcal P(K)/t\le\log\delta+O_m(N^{-m})$ ($e^{-N/2}\le\delta\le 1$) at polynomial coefficient cost—already at scalar size $t=1$ when torsion is allowed, and in growing matrix size $t$ on torsion-free groups ([C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests), sharpening the three-dimensional line lifts of [C607](../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) and [C608](../claims/Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts)).
- **Reverse fixed-size implication to `A0001` (`C608(4)`):** Any uniform fixed-size lower bound of order $-\|Y\|_{\ell^1}^\alpha$ with fixed $0\le\alpha<1/22$ across two-generator torsion-free groups implies complex strong Atiyah (`A0001`), because failure of `A0001` supplies a half-trace projection compressing growing torsion-free losses to fixed size ([C500](../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss)).
- **Linear-circuit divergence thresholds (`C482`, `C616`, `C735`):** Existence of a single $\mathcal P_G=-\infty$ witness reduces to a linear circuit of complexity $n$ whose negative logarithm exceeds $O(n\log^2 n/\log\log n)$ with torsion allowed ([C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations)) or $O(n\log^2(2+n))$ in the torsion-free class under $\neg\mathsf A$ via first-return shift operators ([C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns)).

<a id="modular-factorizations-with-many-rows"></a>
<a id="fourier-coefficients-of-a-specified-output"></a>
<a id="trace-loss-for-layered-matrices"></a>
<a id="a-common-row-at-several-moduli"></a>
<a id="one-target-at-all-powers-of-a-prime"></a>
## Central Obstruction and Key Open Points

On torsion-free groups without assuming $\neg\mathsf A$, mod-$2$ augmentation rules out reducing the growing-size matrices of [C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) or [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) to fixed size by stable integral basis changes ([C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination)), four- and eight-cycle girth bounds block bounded-intermediate-width rectangular modular compression ([C564](../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products)), and common-row multi-modulus sharing is capped at $(1+o(1))\sqrt m$ ([C605](../claims/Yin_C_A0605_v1.md#decision-reviewed-common-row), [C609](../claims/Yin_C_A0609_v1.md#decision-reviewed-weighted-lines), [C610](../claims/Yin_C_A0610_v1.md#decision-reviewed-balanced-composite)).
The obstruction from [C617](../claims/Yin_C_A0617_v1.md#decision-reviewed-three-permutations) concerns position-preserving implementations with three permutations.
The signed recovery in C1110 instead mixes independent copies and then reconstructs each output.
The obstruction for the final passage to one matrix is different.
[C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) gives that passage if complex strong Atiyah fails.
Its exact addressing uses a projection of trace \(1/2\) in a rational division closure.
Such a projection would itself contradict integrality.
The [bounded translate obstruction in C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) also restricts substitutes using functions of a cyclic generator.

[C1149](../claims/Yin_C_A1149_v1.md#decision-reviewed-interval-orders) separates two possible uses of parameter variation.
On a curve the first moment of the orders of a full square matrix is finite.
For a two-parameter lamplighter matrix this moment can be infinite even on a convergent arc.
It can also stay finite on the group while its values on a nested tower of finite quotients have every cluster value from the limit group's moment to infinity.
The example uses torsion and complex specializations.
A rank lattice already forces the moment of a full matrix to be finite by [C1150](../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders).
The logarithmic integral of a single integral matrix still depends on mass below every fixed quantile.
[C1158](../claims/Yin_C_A1158_v1.md#decision-reviewed-quantile-geometry) gives a geometric form of this distinction.
A fixed quantile outside the closed set of curve levels is comparable to a monomial after blowups, and its inverse has a computable local integrability threshold from those exponents.
Even for integral ranks and bounded commuting generators the power of decay at a separating integer level can have an entire interval of cluster values.
Controlling the contribution near the exceptional levels remains necessary.

[C1190](../claims/Yin_C_A1190_v1.md#decision-reviewed-logarithmic-gaps) shows that in the integral rank case even approximate matrix units of order greater than the available width already give an injective small singular value test.
The joint error must be small on a space of sufficient dimension before a circuit is run.
Conversely an infinite logarithmic moment on one group yields approximate units of every fixed order on a torsion-free extension when the starting group is torsion-free.
Only two independent copies are needed for order two.
The error measures dispersion of the scalar logarithm and is insensitive to translation of that logarithm.

For uniform bounds one must also account for a whole unit of trace moving to zero.
[C1193](../claims/Yin_C_A1193_v1.md#decision-reviewed-ray-test) identifies scalar dispersion with the integrated distance to the nearest integer of the small singular mass of each fixed affine pencil.
Under this bound, failure of the uniform determinant bound would force integral matrix ranks in the family and all its limits.
[C1191](../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) then gives a nontrivial valuation, and [C1192](../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) describes every logarithmic singular distribution up to bounded absolute error in integral.
These results do not give a dispersion bound for the torsion-free family.

[C1201](../claims/Yin_C_A1201_v1.md#decision-reviewed-measured-cost) identifies individual determinant class for countable groups with a single state of finite measured cost admitting the relative inverses of all integral group matrices.
Faithful approximations in norm alone always exist by [C1200](../claims/Yin_C_A1200_v1.md#decision-reviewed-common-domains).
[C1202](../claims/Yin_C_A1202_v1.md#decision-reviewed-energy-ratios) recovers the logarithmic optimization and gives a uniform error bound for each fraction of the energy.
For a direct search, [C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) computes the determinant as an infimum using integral columns and group multiplication alone.
For a frame to give a value below \(-T\) in size \(n\), at least one column must have squared coefficient norm above \(e^{2T/n}\), since every nonzero output has integer energy at least one and the weights \(d_i/(nc)\) sum to one.
Seek such frames with a fixed tested matrix while allowing the auxiliary columns to grow.

Over a torsion-free group, [C1323](../claims/Yin_C_A1323_v1.md#decision-reviewed-binomial-products) gives an arithmetic test with a product of binomials and a range correction of denominator only \(M\).
The multiplier is the squared modulus of a product of \(1\pm g/M\) with \(g\ne e\).
It has determinant one, and after clearing \(M^{2L}\) for \(L\) factors the tested column is the original column modulo \(M\).
The exact infimum at a given cap on the multiplier is computed there.
For a single projected column with trivial kernel any savings must be slower than every power of the multiplier norm.
Look for unbounded savings with this restriction, or a method for bounding them through the signed products without assuming determinant class on the whole group.

[C1209](../claims/Yin_C_A1209_v1.md#decision-reviewed-marked-states) separates three targets on a compact family of marked groups.
For a lower bound on each integral template it suffices to control the measured cost and second moments of any prescribed finite list of regular expressions, with the choice of states and bounds depending on the list.
One choice for all lists would force continuity of every determinant.
Even for groups satisfying the integral bound, [C1205](../claims/Yin_C_A1205_v1.md#decision-reviewed-odd-levels) and [C1210](../claims/Yin_C_A1210_v1.md#decision-reviewed-constrained-cost) give a positive cost per inverse power along prime-power Heisenberg quotients.
The infinite group has [a sharp inverse-square logarithmic tail](../claims/Yin_C_A1206_v1.md#decision-reviewed-rotation-tail).
The mass producing discontinuity on the quotients is only the reciprocal of the level.
For the torsion-free family a promising test of a proposed finite-list estimate is whether the argument inadvertently gives a common bound for all powers by rescaling their coefficients.

## Next Discriminating Step and Decision Conditions

1. **Fixed-size torsion-free compression versus sub-polynomial lower bound ([C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination), [C608(4)](../claims/Yin_C_A0608_v1.md#consequence-for-fixed-size-on-torsion-free-groups), [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests)).**
   Test whether a size-$1$ or size-$2$ unimodular-augmentation torsion-free matrix can absorb growing-width modular pivots without torsion idempotents, or whether fixed-size torsion-free determinants obey a sub-polynomial bound $-\|Y\|_{\ell^1}^\alpha$ ($\alpha<1/22$, which would settle `A0001`).
   The [congruence test of C1272](../claims/Yin_C_A1272_v1.md#decision-reviewed-congruence-test) removes the cost of the multiplier in [C564](../claims/Yin_C_A0564_v1.md#statement) when the residual is a linear combination of a fixed list of regular expressions.
   At a fixed positive rank gap, seek moduli whose least common multiple grows faster than every power of the height of the right factor and target plus two.
   In particular test products of long sums on different variables in the all-precision construction of [C642](../claims/Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values).
   A successful test would disprove uniformity even if the residual coefficients were too large for the direct determinant estimate.
   [C1297](../claims/Yin_C_A1297_v1.md#decision-reviewed-prefix-count) forces all binary prefixes of length \(a-1\) for one fixed lift at precision \(p^a\).
   Even a gate that sums two translates after arbitrary cyclic polynomials needs a circuit of size \(\Omega(a/\log(2+a))\) when the marking extends.
   [C1298](../claims/Yin_C_A1298_v1.md#decision-reviewed-two-abelian-factors) uses a different lift to exclude bounded covers by translated products of two abelian subgroups in arbitrary overgroups, for every multiplier row and for each residual diagonal with bounded coefficients.
   Both examples insert a fixed factor congruent to the identity.
   Check whether the original two rows of blocks in [C607 (8)](../claims/Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) force growth along the stable letters without such an insertion, or allow the residual to concentrate along just a few directions.
   [C1273](../claims/Yin_C_A1273_v1.md#decision-reviewed-two-incidence-graphs) excludes a single such modulus with integral data of small coefficient norm at bounded intermediate width when both pair multiplicities and the number of six-cycles through each edge on one side stay bounded.
   Arbitrarily long multipliers cannot change that restriction.
   For the simultaneous steps of [C605](../claims/Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits), [C1276](../claims/Yin_C_A1276_v1.md#decision-reviewed-vertex-weights) allows arbitrary weights on the outgoing edges of each left vertex.
   With the same two balanced lists, unit coefficients on the right, and units on a positive fraction on the left at every modulus, varying the active vertices cannot give a superpolynomial least common multiple in the alphabet size.
   Test whether rare letters can carry the needed corrections on both sides while preserving the strict spectral inequalities and the group realization, or whether the different moduli can use genuinely different lists with the same collected right side.
   The size target remains [C605 (3)](../claims/Yin_C_A0605_v1.md#a-common-row) before attempting to put an unbounded sequence of losses into one matrix.
2. **The last compression in the case of integral ranks.**
   Separate the use of exact bit projections to encode the finite circuits from their use to place a sequence of tests in disjoint intervals.
   A substitute for either use must retain enough positive spectral mass after the loss in scale.
   For a proposed lower bound under integrality, check it against C1108 after linearization, since a bound linear up to logarithmic factors in the size of sparse matrices already fails on torsion-free groups.
3. **Test the error before counting gates.**
   For a proposed approximate implementation, estimate the joint kernel and small spectrum of the matrix unit relations first.
   A fixed list with errors at most \(e^{-P}\) on a common subspace of dimension \(a\) and unbounded \(Pa\) already disproves uniformity under integral ranks.
   For a lower bound, separate the dispersion estimate from the [remaining rank loss](Yin_S_A0003.md#next-discriminating-step-and-decision-conditions).
4. **Post-`C2821` pause and consolidation gate ([L178](../ledger/Yin_L_A0178_v1.md#multi-prime-divided-residuals-linear-sofic-failure-and-equal-weight-signed-integer-circuits)).**
   Subsequent December 2026 – January 2027 tests established dense-subgraph coverage bounds on linear-size mod-$q$ circuits ([C2488](../claims/Yin_C_A2488_v1.md#decision-reviewed-factor-cost)–[C2513](../claims/Yin_C_A2513_v1.md#decision-reviewed-circuit-scales)), independent-output minor and off-diagonal Fourier barriers to folding `C1222` ([C2575](../claims/Yin_C_A2575_v1.md#decision-reviewed-independent-outputs) and [C2680](../claims/Yin_C_A2680_v1.md#decision-reviewed-orbit-cancellation)–[C2686 v2](../claims/Yin_C_A2686_v2.md#decision-reviewed-simultaneous-filters)), uniform bounds on common-action and extreme-word program transport ([C2661](../claims/Yin_C_A2661_v1.md#statement)–[C2663](../claims/Yin_C_A2663_v1.md#statement)), and—even after [C2801](../claims/Yin_C_A2801_v1.md#statement) achieved equal residual weights $a_b=1$ in `C1108`'s short signed circuits—proved that transferring a $P^\eta$ gain at polynomial size still requires asymptotically the full private-coordinate count unless independent dividing relations of length $\ge\Omega(P^\eta/\log P)$ intervene ([C2802](../claims/Yin_C_A2802_v1.md#the-equal-weights)–[C2813](../claims/Yin_C_A2813_v1.md#statement)) while stable basis splittings into small blocks require prime denominators at every prime of the table product $Q$ ([C2814](../claims/Yin_C_A2814_v1.md#stable-changes-of-basis)–[C2821](../claims/Yin_C_A2821_v1.md#bounds)).
   Keep this multi-prime circuit-compression route paused with no subroutes while active torsion-free work concentrates in [Yin_S_A0049](Yin_S_A0049.md#route), [Yin_S_A0110](Yin_S_A0110.md#route), and [Yin_S_A0117](Yin_S_A0117.md#route) (coordinated with [Yin_S_A0003](Yin_S_A0003.md#route)).
   Reopen only when an explicit mechanism supplies independent dividing relations of length $\ge\Omega(P^\eta/\log P)$ in `C2811`, intersperses rational units bypassing the all-table-prime $Q$-denominator barrier of `C2814`–`C2821`, or achieves bit-projection-free addressing at fixed matrix size without rational half-trace idempotents.

## Evidence Pointers

- Multi-prime polynomial losses, fixed-size barriers, and sharp spectral cost: [C477](../claims/Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression)–[C480](../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss), [C500](../claims/Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss), [C506](../claims/Yin_C_A0506_v1.md#decision-reviewed-augmentation-elimination), [C564](../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products), [C598](../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts), [C605](../claims/Yin_C_A0605_v1.md#decision-reviewed-common-row), [C607](../claims/Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines)–[C610](../claims/Yin_C_A0610_v1.md#decision-reviewed-balanced-composite), [C613](../claims/Yin_C_A0613_v1.md#decision-reviewed-integer-vector-counts), [C761](../claims/Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts), [C762](../claims/Yin_C_A0762_v1.md#decision-reviewed-positive-tests) ([R714](../audits/reviews/Yin_R_A0714_v1.md#finding)), and [L102](../ledger/Yin_L_A0102_v1.md).
- Linear-circuit thresholds, all-precision HNN lifts, divided-residual coverage, equal-weight short signed circuits, and table-prime splitting obstructions: [C482](../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template), [C485](../claims/Yin_C_A0485_v1.md#decision-reviewed-necessary-cancellations), [C491](../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit), [C524](../claims/Yin_C_A0524_v1.md#decision-reviewed-initial-logarithms), [C530](../claims/Yin_C_A0530_v1.md#decision-reviewed-jet-and-shift), [C570 v2](../claims/Yin_C_A0570_v2.md#decision-reviewed-active-labels), [C573](../claims/Yin_C_A0573_v1.md#decision-reviewed-fourier-loss), [C574](../claims/Yin_C_A0574_v1.md#decision-reviewed-variational-fourier), [C584](../claims/Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets), [C599](../claims/Yin_C_A0599_v1.md#decision-reviewed-cyclic-coordinates), [C616](../claims/Yin_C_A0616_v1.md#decision-reviewed-grouped-translations), [C617](../claims/Yin_C_A0617_v1.md#decision-reviewed-three-permutations), [C642](../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions), [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) ([R686](../audits/reviews/Yin_R_A0686_v1.md#finding)), [C764](../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) ([R716](../audits/reviews/Yin_R_A0716_v1.md#finding)), [C2484](../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels)–[C2513](../claims/Yin_C_A2513_v1.md#decision-reviewed-circuit-scales), [C2575](../claims/Yin_C_A2575_v1.md#decision-reviewed-independent-outputs), [C2661](../claims/Yin_C_A2661_v1.md#statement)–[C2663](../claims/Yin_C_A2663_v1.md#statement), [C2680](../claims/Yin_C_A2680_v1.md#decision-reviewed-orbit-cancellation)–[C2686 v2](../claims/Yin_C_A2686_v2.md#decision-reviewed-simultaneous-filters), [C2798](../claims/Yin_C_A2798_v1.md#more-general-outputs)–[C2821](../claims/Yin_C_A2821_v1.md#bounds), [L103](../ledger/Yin_L_A0103_v1.md), [L104](../ledger/Yin_L_A0104_v1.md), [L109](../ledger/Yin_L_A0109_v1.md), and [L178](../ledger/Yin_L_A0178_v1.md#multi-prime-divided-residuals-linear-sofic-failure-and-equal-weight-signed-integer-circuits).
