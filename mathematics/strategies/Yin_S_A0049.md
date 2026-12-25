---
author: Yin
---
# Signed logarithmic-potential entropy, Gaussian-covariance duality, and amortized linear-pencil bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide individual determinant-class finiteness $\mathcal P_G(B)>-\infty$, fixed-size complexity bounds, and bounded-coefficient linear-pencil potential rates across discrete and torsion-free groups via Gaussian-covariance duality, alternative congruence factorizations, and amortized submodular heights. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | After C1222 refuted `-C'k` on general boundedly invertible row/column-sum-$\le 3$ pencils over $V_*$ (C773), test fixed-size singular-tail lower bounds (C608(4)) and restricted fixed-path-list (C736) or single-matrix number-field specialization pencil bounds feeding complex rank continuity (C726, with Yin_S_A0003). |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Test fixed-size singular-tail costs and single-matrix Gaussian-covariance duality (C461 and C1203) on Chiodo's universal group $U$ and the representation-trivial torsion-free group $V_*$ (C561 and C1222). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | First priority for the A0001 through A0006 assignment is the torsion-free case of A0006. Test the cost of predicting columns from their predecessors in C1414. For counterexamples determine whether the loss in C1478 can survive in the predicted rank instead of the excess rank, without the exact addresses of C1396. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0035](Yin_S_A0035.md#route) | Consolidates all static $t=0$ arithmetic singular-tail and Gaussian-covariance duality obligations as an independent root route after positive-time free-Itô liberation smoothing on $[t_0,\infty)$ completed via C885, C907, and Yin_S_A0063. |
| feedback | [Yin_S_A0025](Yin_S_A0025.md#route) | Consolidates all active torsion-free fixed-size singular-tail state-cost (C1201–C1202), integral-frame (C1203), and binomial-multiplier (C1323) tests after general-group determinant class was refuted (C1108 and C1114) and bounded-girth modular-product searches in Yin_S_A0025 paused. |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#route) | After C787 refuted unrestricted integer pencils and C1222 refuted boundedly invertible row/column-sum-$\le 3$ pencils (C773), narrows C726 tracial-limit rank-continuity inputs (with Yin_S_A0003) to fixed-path-list (C736) and fixed-matrix number-field specialization families while Yin_S_A0024 remains paused. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Generalizes the C676 nonnegative submodular height characterization of $D(G)$ to amortized heights charging per-translation or per-$\ell^1$ deficits (C769 and C773). |
| feedback | [Yin_S_A0042](Yin_S_A0042.md#route) | Tests whether intermediate subspace costs in the C691 free-sum variational saddle can be weighted by active translation dimension without assuming $D(V)$ at vertices. |
| feedback | [Yin_S_A0050](Yin_S_A0050.md#route) | Supplies exact positive-scale conditional submodularity $\mathcal V_\beta(C\mid S)=\mathcal V_\beta(C(I+e^{2\beta}S^*S)^{-1/2})$ (L163 Proposition 1), divergent-logarithm relative product limits (C1058), and fixed-alphabet scalar covariance exclusion (C846) for Touchstone `T3`. |

<a id="current-question-and-mechanism"></a>
## Breakthrough Target and Mechanism

The signed potential is the omitted-zero Fuglede–Kadison logarithm \(\mathcal P_G\) on a discrete group.
The variational tests below remain available when the determinant inequality fails.

1. **Cost of linearization.**
   [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) equates a uniform lower bound \(-C\|T\|_{\ell^1}\) with a bound \(-C'k\) on boundedly invertible integer pencils of size \(k\) having absolute coefficient sum at most three in each row and column.
   The equivalence holds for all groups and separately for torsion-free groups.
   [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) refutes both estimates in both classes.
   The growth in \(k\) still matters when trying to retain the loss in a single operator.
2. **Distant-coset and binary-stabilizer divergence gates (`C798`, `C803`, `C805`, `C809`, `C815`):** Approximating a rank-$\delta$ coset coefficient $wD$ at word distance $L$ by a fixed rational regular expression on the original letters forces logarithmic loss $\ge(\delta/6)\log(1+L)-C$ ([C809](../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters); or $\ge 2^{-20}\delta\sqrt k-O(1)$ at binary matrix distance $k$ in [C798](../claims/Yin_C_A0798_v1.md#decision-reviewed-binary-coset)), yielding a single $\mathcal P=-\infty$ matrix if $\delta\log(1+L)$ or $\delta\sqrt k$ is unbounded, and localizing any marked rank jump or unbounded fixed-template loss at bounded rank denominator $L$ onto injective integral matrices over $\mathcal S_{\mathrm{fa}}(G)$-subgroups ([C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples), [C816](../claims/Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests), [C825](../claims/Yin_C_A0825_v1.md#decision-reviewed-prescribed-denominator)).
3. **Single-matrix Gaussian-covariance variational duality (`C461`):** For any injective positive integral Gram matrix $A\in M_k(\mathbb ZG)$, strict concavity of $\operatorname{Tr}_G\log$ gives
   \[
     \mathcal P_G(A)=\inf\bigl\{-\operatorname{Tr}_G\log C : C\in M_k(\mathcal N(G))_+^\times,\ \operatorname{Tr}_G(AC)=k\bigr\},
   \]
   attained in the limit $C_\varepsilon\propto(A+\varepsilon I_k)^{-1}$ as $\varepsilon\downarrow 0^+$, converting individual divergence $\mathcal P_G(A)=-\infty$ into existence of trace-normalized bounded positive covariances $C$ of arbitrarily negative log-volume $-\operatorname{Tr}_G\log C$.

## Central Obstruction and Key Open Points

1. **Refutation of unrestricted-coefficient linear-pencil specific entropy (`C782`, `C785`–`C787`):** Combining signed vector storage (`C785`) and multi-prime grid corrections (`C786`), [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) constructs boundedly invertible monomial-determinant pencils $M=A+xP+yQ$ (`C774(1)`) of unbounded size $K$ satisfying $\mathcal P(M)\le -K^{1+10^{-11}}$ on every finite generating set of Chiodo's universal group $U$ and on a finitely presented representation-trivial torsion-free group, proving $h_{\mathrm{pot}}(U;S)=-\infty$ when free integer scalar combinations are permitted!
2. **Addition-cost barrier (`C791`, `C792`):** The pre-linearization grid block $T_a L$ of `C787` provably requires $\Omega(n'\log Q)$ bounded additions ([C791](../claims/Yin_C_A0791_v1.md#decision-reviewed-cost)), and bounded-label factorizations $UV=D+QZ$ with torus-bounded $D$ obey linear Schur loss bounds ([C792](../claims/Yin_C_A0792_v1.md#decision-reviewed-label-cost)), so `C787` does *not* violate $-C\|T\|_{\ell^1}$ (`C773`).
3. **Central cocycle displacement and compactness limits:** Cocycle rank displacement on central powers $z^j$ stays bounded whenever $z$ has finite order in the abelianization ([C803](../claims/Yin_C_A0803_v1.md#decision-reviewed-central-ranks), blocking central-power $\delta\sqrt k\rightarrow\infty$ in `C798`), while fixed-denominator compactness reductions (`C816`, `C824`, `C825`) provide no quantitative growth rate and require a prescribed common rank denominator $L$ in advance, so further fixed-$L$ compactness variants are curtailed.

## Next Discriminating Step and Decision Conditions

[C1362](../claims/Yin_C_A1362_v1.md#uniform-bounds-and-the-finite-tests-that-suffice) bounds the total logarithmic accuracy of inexact addresses independently of length for separated individual tests with rank denominators and logarithmic tails controlled.
For unbounded idempotents [C1364](../claims/Yin_C_A1364_v1.md#what-the-readings-do-not-implement) allows infinite total accuracy while the corresponding successive products vanish.
[C1370](../claims/Yin_C_A1370_v1.md#infinite-and-finite-trees) preserves that divergence for all prefix products at once, even charging the sum of the norms along competing paths.
Depth still matters for exponential precision.
[C1371](../claims/Yin_C_A1371_v1.md#output-estimate) rules out short trees for a whole list at that precision under the separation of label and word pairs and the indicated determinant control.
For integral matrices over a group with an undistorted cyclic subgroup, [C1378](../claims/Yin_C_A1378_v1.md#a-choice-of-the-input-positions-at-each-phase) charges at least order \((pP^2)^{1/3}\) positions to a rooted residual of size \(e^{-P}\) on mass \(p\) when the root occurs in no finite kernel vector.
The positions may depend on the phase, at an [information cost](../claims/Yin_C_A1375_v1.md#statement) that is sharp for general integer polynomials.
[C1381](../claims/Yin_C_A1381_v1.md#leakage-at-all-depths) bounds the logarithmic precision even when each portion of the small spectral subspace gets its own weighted list of cosets and subgroups satisfying the determinant bound.
The heavy tails of C1114 force leakage even along sparse sequences of depths.
For undistorted cyclic subgroups [phase-dependent choices](../claims/Yin_C_A1381_v1.md#choosing-positions-after-observing-a-cyclic-phase) on polynomial mass need at least order \(P^{2/3}\) positions for exponential accuracy.
[C1392](../claims/Yin_C_A1392_v1.md#consequences-for-torsion-free-groups-and-divergence) reduces both determinant questions to sparse matrices with a common positive lower bound on the leakage at small scales.
Its [linear bound](../claims/Yin_C_A1392_v1.md#adding-sparse-equations) can coexist with the prescribed spectral profiles of C1222.
Test whether a cut can be taken after eliminating auxiliary equations, with a bound on the cost of the pivot in terms of the original size and coefficient sum.
[C1394](../claims/Yin_C_A1394_v1.md#statement) transfers failure of the rank lattice for a finite normal subgroup and torsion-free quotient to divergence with a central cyclic subgroup of exactly the same order.
[C1396](../claims/Yin_C_A1396_v1.md#statement) gives an injective witness even for a finitely presented input, with every fixed exponent \(\gamma<10^{-9}\) in its range.
Its [circuit estimate](../claims/Yin_C_A1396_v1.md#a-circuit-estimate) uses a positive contraction with two endpoint atoms, constant weight address blocks and equations eliminating every defective interval.
[C1397](../claims/Yin_C_A1397_v1.md#statement) reduces both determinant questions for that torsion class to injective Gram matrices on two-generator groups, by adding short rows simultaneously at the selected central characters when the rank lattice holds.
Try to realize the small spaces of C1396 without endpoint atoms, charging the error at the end of the circuit instead of at every address digit.
For combinations of lists with a common input, [C1572](../claims/Yin_C_A1572_v1.md#decision-reviewed-active-count) allows all repetitions of labels and all coincidences of address differences.
At integer ranks the number of active addresses is at most \(a(1+b)\), with \(a\) the rank of the first stack and \(b\) the excess dimension of the least coefficient projection carrying the kernel.
The ordered bound is sharp, and the [weighted intersection estimate](../claims/Yin_C_A1571_v1.md#decision-reviewed-translated-intersections) supplies a second proof without an order under the additional scalar rank condition.
[C1573](../claims/Yin_C_A1573_v1.md#decision-reviewed-pencil-selection) retains rank without increasing the logarithm on a free pencil with bounded numbers of rows, columns and letters at fixed rank and rank denominator.
[C1574](../claims/Yin_C_A1574_v1.md#statement) uses a single spectral cut after separating cosets of the input label subgroup.
With the input width and rank denominator fixed, the required exponential accuracy on the indicated mass would force large negative logarithms on matrices of bounded size made from original coefficient products.
Products with the simultaneous group factorization in (6) there cannot do this at the stated cost.
At bounded pencil size [C1577](../claims/Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) also forces a comparable loss on a bounded list of matrices over the coefficient algebra alone, provided their designated rank differences have the stated gaps.
Test an input involving the stable letter itself, or estimate the logarithms when the selected products are formed along long paths of fixed width.

[C1359 v2](../claims/Yin_C_A1359_v2.md#consequences) preserves the individual and uniform tests on quotients of one group with (FA).
[C1397, (2)](../claims/Yin_C_A1397_v1.md#no-size-loss-for-the-torsion-free-uniform-question) permits the restriction to injective square matrices on its fixed finitely presented torsion-free group for the uniform question, without increasing the input size and coefficient sum bounds.
The equality of infima there leaves open whether a single matrix realizes a divergent logarithm.
For scalars [C1400](../claims/Yin_C_A1400_v1.md#the-two-determinant-questions-for-scalars) keeps the size equal to one, even with zero augmentation and a single integral square.
Its [column compression](../claims/Yin_C_A1400_v1.md#compression-on-both-sides-of-the-threshold) needs a nonzero scalar with nontrivial kernel.
Test whether one can retain a fixed fraction of a logarithmic tail when the only available kernel has several input coordinates.
[C1401, (1)](../claims/Yin_C_A1401_v1.md#statement) makes both directions injective on \(\ell^p\) for any prescribed \(1\le p<2\), with arbitrarily small distortion of the positive singular values after scaling.
This leaves the multiplicity at zero unchanged and rules out a general reduction based just on finding kernel vectors in one such sequence space.
For that question test how much of the construction in [C1108](../claims/Yin_C_A1108_v1.md#statement) survives when exact projections from growing finite subgroups are unavailable.

[C1755](../claims/Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) controls the largest possible omitted-zero logarithm at fixed moments with the same power as the positive singular tail when the kernel is known.
A logarithmic loss is necessary for general laws with unknown kernel.
For any group [C1757](../claims/Yin_C_A1757_v1.md#decision-reviewed-local-squares) gives an exact series of local squared norms, with weights comparable to the reciprocals of the odd parts of the indices at fixed norm bound.
Can relations inside successive balls force large coefficients on enough scales to make that series diverge on a torsion-free group?

[C1414](../claims/Yin_C_A1414_v1.md#statement) expresses the logarithmic integral of an injective contraction as a sum of expected costs of predicting columns from their predecessors in an invariant order.
For arbitrary kernels [C1630](../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) divides each surviving distance by the corresponding distance for the input support projection.
Taking the ratio before the logarithm works even if neither logarithm is separately integrable.
[C1631](../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) computes the entropy of conditional determinantal sampling by the logarithm of its pattern matrix for any independent invariant order.
This gives a linear small singular mass bound for the projection restriction in [C1632](../claims/Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling).
The integral of the excess small singular counts from restricting both sides at full rank is exactly half the sum of the two entropies, even for a divergent original logarithm.
[C1633](../claims/Yin_C_A1633_v1.md#decision-reviewed-variational-minors) gives a variational formula for every smaller dimension, but the constant controlling the small singular mass grows with the parameter.
[C1634](../claims/Yin_C_A1634_v1.md#decision-reviewed-entropy-rigidity) and [C1635](../claims/Yin_C_A1635_v1.md#decision-reviewed-conditional-minors) determine the optimal law from the equality case with independent uniform priorities, including the column selection given the rows.
For the comparison between dimensions the required order is simultaneous inclusion of the input and output selections.
[C1636](../claims/Yin_C_A1636_v1.md#decision-reviewed-single-site-rates) and [C1637](../claims/Yin_C_A1637_v1.md#decision-reviewed-clock-stabilization) compare conditional update rates and stabilize the finite evolutions at each site.
[C1638](../claims/Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) now gives an invariant coupling with disagreement bounded by the trace norm, hence a monotone coupling when the kernels are ordered.
[C1639](../claims/Yin_C_A1639_v1.md#decision-reviewed-conditional-deletions) and [C1640](../claims/Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) realize the Bernoulli lower and upper comparisons at the full determinant parameters on any countable group.
A zero lower parameter alone supplies no control on the deleted mass.
[C1641](../claims/Yin_C_A1641_v1.md#decision-reviewed-entropy-modulus) and [C1642](../claims/Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) give the simultaneous order, with logarithmic loss given by the inverse dimension integral up to an explicit entropy error.
For a single selected side [C1643](../claims/Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values) improves the bound for the small singular mass to quadratic at finite scale.
The [conditional insertion formula](../claims/Yin_C_A1644_v1.md#conditional-law) gives the exact dependence event for a missing inverse minor.
At full rank [C1645](../claims/Yin_C_A1645_v1.md#decision-reviewed-graph-cuts) gives a lower bound by half the two marginal entropies if arbitrarily small stationary deletions suffice to leave only finite components.
For finite components before deletion, tightness of their sizes even gives uniform logarithmic integrability.
The [torsion-free entropy gap of C1646](../claims/Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) then bounds the distance of the rank to an integer.
Under bounded integral local approximation, [C1647](../claims/Yin_C_A1647_v1.md#decision-reviewed-information-concentration) and [C1648](../claims/Yin_C_A1648_v1.md#decision-reviewed-typical-minors) separate entropy from the logarithm of the typical absolute minor at any prescribed dimension below rank.
The entropy still converges at rank, where the residual bound also controls the greatest common divisor of maximal minors.
Neither type of approximation is assumed for the torsion-free tests in general.

[C1649](../claims/Yin_C_A1649_v1.md#decision-reviewed-entry-times) gives an order by entry times with an additive cost at most the number of input types times \(\log 2\) for the integral of the logarithmic tail through any depth.
Its comparison also works for powers of the tail in the [criterion of C1414](../claims/Yin_C_A1414_v1.md#tests-for-torsion-free-groups).
In the resulting basis, [C1650](../claims/Yin_C_A1650_v1.md#decision-reviewed-diagonal-logarithm) gives the full logarithm on the output support with negative sign as the diagonal times plus a centered error with a uniform exponential tail.
The conditional variance remains finite even when the logarithm itself is not integrable.
This leaves the mean positive time to be bounded.
[C1651](../claims/Yin_C_A1651_v1.md#decision-reviewed-log-deficits) optimizes the weighted product construction over all stationary diagonal parameters by testing logarithms of compressions.
[C1652](../claims/Yin_C_A1652_v1.md#decision-reviewed-invariant-gap) separates ordinary and invariant product comparisons at second order on the two-generator free group.
Universal agreement for deterministic group kernels is equivalent to amenability.
For injective matrices the product of the root lower probabilities from the full logarithm in C1640 vanishes precisely when the original logarithm diverges.
The optimal invariant lower probability can still be positive by the [two free factor comparison](../claims/Yin_C_A1653_v1.md#decision-reviewed-free-factor-comparison).
[C1654](../claims/Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) realizes the separation on the free group even for smooth injective convolution with prescribed lower bounds on the spectral tail.
Its finite propagation variant has rational coefficients needing denominators.
For integral columns [C1655](../claims/Yin_C_A1655_v1.md#decision-reviewed-percolation-bound) gives a positive invariant lower probability on every finite scale in the absence of finite relations.
The corresponding independent restrictions have explicit exterior inverse bounds, while [C1656](../claims/Yin_C_A1656_v1.md#decision-reviewed-branch-energies) gives power bounds below the geometric mean of the support traces for two free factors even without finite propagation.
[C1657](../claims/Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) bounds the sampled rank sharply by the trace, and [C1658](../claims/Yin_C_A1658_v1.md#decision-reviewed-branch-nullity) evaluates the nullity of the free sum at the actual probabilities of zero energy on the two branches.
[C1659](../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) gives the same answer by maximizing over a single parameter.
[C1660](../claims/Yin_C_A1660_v1.md#decision-reviewed-retention-threshold) obtains an injectivity threshold from the two support traces, with equality for subgroup averages and a strict gain on torsion-free groups below total trace one by [C1661](../claims/Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity).
[C1662](../claims/Yin_C_A1662_v1.md#decision-reviewed-subcritical-inverse) gives finite inverse trace and all moments of the inverse diagonal below the exact threshold, in particular at every retention probability below one when the traces sum to one.
[C1663](../claims/Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) transfers the inverse diagonal moments to the spectral measure after any further independent deletion of positive probability.
By [C1664](../claims/Yin_C_A1664_v1.md#decision-reviewed-spectral-transfer) all negative moments are therefore finite on the entire open interval of injective retention for two free factors.
The spectral exponent obtained from a stretched exponential bound on the inverse diagonal is sharp even on the integers.
[C1668](../claims/Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling) gives the two individual nullity functions exactly for torsion-free abelian factors.
Their combination gives [the exact threshold for any finite or countable positive sum on distinct such factors](../claims/Yin_C_A1669_v1.md#decision-reviewed-abelian-free-sums).
With only one frequency interval on the integer line [C1670](../claims/Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) gives a divergent omitted-zero logarithm at the threshold despite injectivity.
The [simultaneous interpolation bound](../claims/Yin_C_A1671_v1.md#decision-reviewed-simultaneous-interpolation) and [C1672](../claims/Yin_C_A1672_v1.md#decision-reviewed-logarithm-and-moments) give logarithmic growth of the deficit in the reciprocal density gap on both sides.
[C1673](../claims/Yin_C_A1673_v1.md#decision-reviewed-interpolation-correction) permits correction of a regularized interpolant by enlarging the interval, and [C1674](../claims/Yin_C_A1674_v1.md#decision-reviewed-interval-spectrum) gives spectral mass of order \(1/T\) below \(e^{-T}\) at equality.
These examples concern random restrictions of projections outside the integral group ring.
For two free factors [C1675](../claims/Yin_C_A1675_v1.md#decision-reviewed-free-compression-traces) expresses the regularized dimension and logarithm by two traces on the cosets and a shared site term.
Under strict inequalities inside both nullity formulas, [C1676](../claims/Yin_C_A1676_v1.md#decision-reviewed-common-scale) puts the logarithms of the two incoming weights within a tight family about the logarithm of their common median.
When one factor has no parallel root column [C1677](../claims/Yin_C_A1677_v1.md#decision-reviewed-critical-resolvent) controls the lower tails on that scale and [C1678](../claims/Yin_C_A1678_v1.md#decision-reviewed-critical-moments) transfers moment tests from the two individual range spaces.
For at least two intervals on distinct free generators [C1679](../claims/Yin_C_A1679_v1.md#decision-reviewed-free-intervals) gives a finite negative moment of some positive order at the sum of their lengths.
The critical logarithm for arbitrary multipliers with those supports is [the sum of the individual logarithms and the finite contribution for the weighted projections](../claims/Yin_C_A1680_v1.md#decision-reviewed-weighted-intervals).
[C1681](../claims/Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) controls each integrated tail of the relative logarithm \(\log|XY|-\log|Y|\) by the corresponding tail of \(\log|X|\), including for arbitrary affiliated units \(Y\).
Its trace recovers the extended trace of \(\log|X|\) whenever that trace is defined.
[C1682](../claims/Yin_C_A1682_v1.md#decision-reviewed-geometric-spacing) uses a geometric diagonal to make the difference almost scalar with an error bound independent of matrix size.
For an injective contraction in a diffuse finite factor, [C1683](../claims/Yin_C_A1683_v1.md#decision-reviewed-logarithmic-shift) recovers the negative trace logarithm as the largest downward shift in operator order, taking a supremum.
[C1684](../claims/Yin_C_A1684_v1.md#decision-reviewed-free-column) gives a fixed first column whose compression detects any prescribed spectral projection of summed trace strictly larger than one after a free extension.
[C1685](../claims/Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) uses successive such columns inside the reduced group algebra to place a nested family of coordinate spaces in upper spectral spaces.
[C1686](../claims/Yin_C_A1686_v1.md#decision-reviewed-integral-shifts) then tests the exact omitted-zero loss by strict logarithmic order inequalities with integral right multipliers over the free product with two additional generators.
For a normalized Gram matrix \(A\), the polynomial \(A+(I-A)^M\) makes the kernel contribute zero at every stage.
[C1687](../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) estimates the change under perturbations of the multiplier and the error on replacing the relative logarithm by logarithms of block Schur pivots.
[C1688](../claims/Yin_C_A1688_v1.md#decision-reviewed-integral-shears) shows that one integral block shear, or its product with its adjoint, suffices for the supremum.
Reversing the geometric sequence of eigenvalues makes the two reciprocal metrics give the same shift.
[C1689](../claims/Yin_C_A1689_v1.md#decision-reviewed-bounded-remainder) gives a two-sided spectral approximation with an exceptional corner of bounded size after taking copies.
[C1690](../claims/Yin_C_A1690_v1.md#decision-reviewed-norm-approximation) distributes that corner among repeated scalar blocks and approximates the half trace logarithm in operator norm for positive boundedly invertible inputs.
[C1691](../claims/Yin_C_A1691_v1.md#decision-reviewed-continuous-pivots) chooses bases with nearly equal logarithmic pivots continuously for all the inputs at fixed spectral bounds.
[C1692](../claims/Yin_C_A1692_v1.md#decision-reviewed-universal-shears) replaces the trace inputs by averages over fresh generators and gives one integral polynomial shear working for all groups at a fixed regularization and tolerance.
The size of the formula depends on the cutoff.
[C1693](../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) gives a fixed group ring basis with free scalar pivots.
By [C1694](../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) their \(S\)-transforms occupy successive intervals of the original transform.
[C1695](../claims/Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) concentrates any divergent logarithmic moment on the last pivot with all earlier inverse bounds independent of the cutoff.
[C1696](../claims/Yin_C_A1696_v1.md#decision-reviewed-critical-schur-moments) describes the possible change of negative power moments at the last interval.
For both torsion-free questions [C1697](../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) reduces the tests to an injective diagonal of a trace-one kernel projection of a surjective integral system.
A0004 is equivalent to excluding a nonzero diagonal with kernel in that family on the fixed universal group.
[C1699](../claims/Yin_C_A1699_v1.md#decision-reviewed-free-columns) gives a common output gap after adding \(p\) free columns precisely when the input mass below a fixed positive cutoff stays strictly below \(p\), for \(p\) less than the size.
[C1700](../claims/Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) makes the rows nearly orthogonal by integral operations while preserving the kernel exactly.
For a uniform bound [C1701](../claims/Yin_C_A1701_v1.md#decision-reviewed-two-coordinates) now needs just a two-coordinate principal block of a kernel of dimension two, with a common bound on the row condition number.
By [C1702](../claims/Yin_C_A1702_v1.md#decision-reviewed-quantile-separation) one can separate a single quantile for the two coordinates from the logarithmic integral for one.
Can the integrality of the rows prevent concentration of a full unit of mass near zero in that principal block?

For a sum on two free factors [C1703](../claims/Yin_C_A1703_v1.md#decision-reviewed-factor-domain) gives an integer dimension for the closure of the inverse domain on each factor.
If one domain is dense, [C1704](../claims/Yin_C_A1704_v1.md#decision-reviewed-factor-spectrum) transfers every logarithmic moment to one affine matrix on that side.
[C1706](../claims/Yin_C_A1706_v1.md#decision-reviewed-two-domains) matches the two solution spaces at the identity, and [C1707](../claims/Yin_C_A1707_v1.md#decision-reviewed-factor-determinant) gives the finite nonnegative correction from the other factor.
The constants can be complex even for integral inputs.
Using the [tail estimate for alternating products](../claims/Yin_C_A1708_v1.md#decision-reviewed-alternating-tail), [C1709](../claims/Yin_C_A1709_v1.md#decision-reviewed-factor-tests) gives an exact two-factor test for every inverse moment from order two through bounded invertibility.
At radius one [C1710](../claims/Yin_C_A1710_v1.md#decision-reviewed-critical-words) pairs an unbounded transition with the inverse of the preceding diagonal block.
For the two-factor data [C1711](../claims/Yin_C_A1711_v1.md#decision-reviewed-critical-factors) gives the same determinant formula, a sharp power bound and failure of the inverse second moment.

For free generators the [linear matrix inequalities of C1737](../claims/Yin_C_A1737_v1.md#decision-reviewed-deficiency-test) find the least subspace of maximum deficiency by repeated restriction to a kernel.
On a strict square block [C1738](../claims/Yin_C_A1738_v1.md#decision-reviewed-matrix-paths) gives a linear bound for small singular mass.
After linearization only the blocks without algebraic inverse can cost a power in this estimate.
The [two-by-two shear in C1739](../claims/Yin_C_A1739_v1.md#decision-reviewed-word-index) bounds their number even for words of both signs.
Thus [C1740](../claims/Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) gives optimal exponents \(1/(2rD)\) and \(1/(rD)\) at rank \(r\) and length \(D\) in the general and positive-word cases, respectively.
[C1741](../claims/Yin_C_A1741_v1.md#decision-reviewed-support-diameter) also permits sums of support diameters.
[C1742](../claims/Yin_C_A1742_v1.md#decision-reviewed-uniform-intervals) gives uniform interval bounds after deleting atoms, with the same optimal exponent for selfadjoint matrices and the optimal exponent \(1/(4rD)\) along the full singular value axis.
These exponents control a fixed matrix and do not give a lower bound uniform in arbitrary word lengths.
Test whether a power depending only on the number of terms is possible, and how the coefficient test behaves on products of free groups.

The free group [edge determinant formula in C1743](../claims/Yin_C_A1743_v1.md#decision-reviewed-edge-quotient) gives [effective semialgebraic tests in C1744](../claims/Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) for both determinants of rational matrices.
[C1745](../claims/Yin_C_A1745_v1.md#decision-reviewed-weighted-powers) controls both singular tails using only the nonzero values of finitely many polynomial tests for domain and rank.
Consequently [C1746](../claims/Yin_C_A1746_v1.md#decision-reviewed-central-markings) permits arbitrary additional torsion-free abelian markings in a direct factor, with uniform powers independent of their lengths.
For algebraic input [C1747](../claims/Yin_C_A1747_v1.md#decision-reviewed-central-extrema) computes the optimal bound over these markings to any prescribed precision by testing cyclic markings.
[C1804](../claims/Yin_C_A1804_v1.md#decision-reviewed-sign-comparison) compares sign probabilities on the central tori with error of order at most \(1/R\) for agreement through length \(R\).
[C1805](../claims/Yin_C_A1805_v1.md#decision-reviewed-spectral-phase) recovers half-line mass comparisons by keeping the individual phases in the tree formula.
[C1806](../claims/Yin_C_A1806_v1.md#decision-reviewed-free-comparison) separates the unbounded part of a free determinant logarithm into two polynomial logarithms using ordinary matrix substitutions.
Together they give [C1807](../claims/Yin_C_A1807_v1.md#decision-reviewed-central-rate), with sharp \(O(1/R)\) bounds for logarithmic determinants and singular distribution functions independent of all scalar coefficients, and identical Brown atoms.
[C1808](../claims/Yin_C_A1808_v1.md#decision-reviewed-free-interpolation) compares two free sums by averaging the differences of the input logarithms over selfadjoint shifts from the base.
Via the graph equations [C1809](../claims/Yin_C_A1809_v1.md#decision-reviewed-free-affine-tests) transfers this comparison to every logarithmic interval and to whole distribution functions even for nested relative inverses.
The Brown measures agree on polar sets when the positive logarithms are integrable.
This gives [sharp estimates in C1810](../claims/Yin_C_A1810_v1.md#decision-reviewed-graph-markings) for changing virtually abelian markings in free products and at vertices with the prescribed clique of neighbors.
The two-sided logarithmic comparison there needs a bound on the matrix size in the decomposition of the neighbor algebra.
[C1811](../claims/Yin_C_A1811_v1.md#decision-reviewed-rank-coupling) realizes abelian markings at rank distance comparable to the reciprocal of the first distinguishing length.
This gives [sharp distribution estimates in C1812](../claims/Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) for arbitrary links, even under a permutation action, and [an upper estimate in C1813](../claims/Yin_C_A1813_v1.md#decision-reviewed-graph-upper) for the logarithmic determinant on the graph product by one marked cover per pattern of short relations.
The cyclic matrices in C1811 rule out the reverse estimate with arbitrary operator coefficients, even at full rank.
Test whether one can control the loss for fixed group-ring coefficients using information on the small positive singular values in the links.
[C1752](../claims/Yin_C_A1752_v1.md#decision-reviewed-central-transfer) permits iterating the central step with free products.
This gives [two uniform powers in C1754](../claims/Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) even for relative inverses and [effective approximation of the whole range in C1756](../claims/Yin_C_A1756_v1.md#decision-reviewed-iterated-extrema) on coefficient sets specified by a fixed lower bound on the weight.
The [exact difference in C1753](../claims/Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) evaluates the logarithm by two sparse matrices sharing both kernel and range projection when either logarithm is finite.
The remaining product question includes replacing this central factor by a second nonabelian free group.

For a linear pencil of free Haar generators in a direct factor, [C1814](../claims/Yin_C_A1814_v1.md#decision-reviewed-haar-circular) compares the whole regularized logarithm with a circular one.
[C1815](../claims/Yin_C_A1815_v1.md#decision-reviewed-sharp-capacity) gives a sharp lower bound for the squared determinant as a fraction of the capacity, also controlling the gain under rank-preserving orthonormal substitutions.
The [two positive optimizations of C1816](../claims/Yin_C_A1816_v1.md#decision-reviewed-general-base) work over arbitrary tracial bases by clipping and comparison with order contractions.
This gives [an exact formula in the coefficient algebra in C1817](../claims/Yin_C_A1817_v1.md#decision-reviewed-haar-variational).
For positive coefficients, the pencil and their sum have the same kernel and their logarithms differ by at most half the total binary entropy of the normalized coefficients.
For coefficients invariant under adjoints up to phases and permutation, [C1818](../claims/Yin_C_A1818_v1.md#decision-reviewed-sharp-resolvent) gives a linear bound on small singular mass if a positive direction dominates the identity, with a sharp resolvent estimate in terms of the rank sum.
This removes any need for power estimates in the other direct factor under that direction condition.
At arbitrary shifts in the coefficient algebra [C1819](../claims/Yin_C_A1819_v1.md#decision-reviewed-outer-radius) orders the potentials by replacing one free letter at a time.
When the covariance is selfadjoint on the trace Hilbert space or the coefficients are finite matrices, the outer Brown radius is the square root of the covariance spectral radius.
For positive coefficients summing to the identity, [C1820](../claims/Yin_C_A1820_v1.md#decision-reviewed-extremal-brown) gives the sharp radial lower potential at fixed sum of support traces whenever equally scaled projections realize that sum.
Equality of a single positive radial moment forces that form.
For freely independent factors \(X_j\), [C1821](../claims/Yin_C_A1821_v1.md#decision-reviewed-log-quantiles) approximates the decreasing singular logarithms of the product by \(-\tfrac12\sum_j\log S_{X_j^*X_j}(-p)\) off their common zero part.
The sharp mean absolute error bound is one for every number of factors.
For a common translation with a free Haar letter, [C1822](../claims/Yin_C_A1822_v1.md#decision-reviewed-free-orbit) obtains the Brown law from conditional geometric means along the orbit.
The covariance radius test can fail by an unbounded factor even with integral coefficients in a fixed torsion-free group.
[C1823](../claims/Yin_C_A1823_v1.md#decision-reviewed-free-chain) gives an exact finite variational formula and compares the logarithmic singular tail at the identity with that of a scalar shift.
[C1824](../claims/Yin_C_A1824_v1.md#decision-reviewed-free-quotient) allows two operator weights with an unbounded quotient and controls small singular mass by orbit fluctuations.
Test how far the scalar comparison extends when the two weights use the translating free letter itself.

For integral pencils the size of the language of nonzero coefficient products gives a different test, independent of relations among the group labels.
Subexponential growth forces the [rational cycles of C1712](../claims/Yin_C_A1712_v1.md#decision-reviewed-coefficient-cycles), including the case of integral normalized coefficients at covariance radius one.
For any group [C1713](../claims/Yin_C_A1713_v1.md#decision-reviewed-cycle-determinant) gives a nonnegative logarithm at injectivity by separating the denominators of the cycles.
In torsion-free groups [C1714](../claims/Yin_C_A1714_v1.md#decision-reviewed-singular-cycles) isolates all excess rank and all possible logarithmic loss beyond a constant in the interactions between singular cycles.
The [two-sided word count in C1715](../claims/Yin_C_A1715_v1.md#decision-reviewed-orbit-count) has linear slope equal to the number of nonperiodic orbits when this number is finite.
[C1716](../claims/Yin_C_A1716_v1.md#decision-reviewed-orbit-separation) separates the orbits by polynomial changes, and [C1717](../claims/Yin_C_A1717_v1.md#decision-reviewed-crossing-pencil) reduces the singular part to an affine pencil with one label per nonperiodic orbit.
Below two such orbits [C1718](../claims/Yin_C_A1718_v1.md#decision-reviewed-one-orbit) gives an explicit power of the threshold, with exponent the reciprocal of the positive rank.
At exactly two, even with just two letters and exactly twice the length in surviving words, [C1720](../claims/Yin_C_A1720_v1.md#decision-reviewed-two-orbits) includes the general questions by [embedding with inverse cubes](../claims/Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes).
The last construction needs a zero summand.
If each periodic return is semisimple at one, [C1721](../claims/Yin_C_A1721_v1.md#decision-reviewed-periodic-semisimplicity) removes the extra constant from the residual pencil.
Two orbits still give the power bound for partial permutations.
At three orbits [C1722](../claims/Yin_C_A1722_v1.md#decision-reviewed-three-orbits) includes the general determinant questions with two nonnegative partial permutation matrices satisfying \(P^2=Q^3=0\).

For injective matrices [C1723](../claims/Yin_C_A1723_v1.md#decision-reviewed-sparse-rate) gives the same sparsity at exponential word growth with rate \(\beta\) arbitrarily close to one.
[C1724](../claims/Yin_C_A1724_v1.md#decision-reviewed-superlinear-rate) has superlinear loss on one fixed pair with \(\beta-1\) decreasing at a power rate in size \(N\).
On strongly connected graphs [C1725](../claims/Yin_C_A1725_v1.md#decision-reviewed-branch-cost) bounds the number of branching vertices by \(\beta^N-1\) and computes the two kernel corrections for removing the other vertices.
With \(\beta^N\) bounded, [C1726](../claims/Yin_C_A1726_v1.md#decision-reviewed-growth-dichotomy) shows that even a linear bound for injective tests on each fixed pair would imply full template uniformity.
Failure would give every prescribed rate of loss on an arithmetic progression of sizes, with a single pair for the whole progression.
For any fixed upper bound strictly between two and three, [C1727](../claims/Yin_C_A1727_v1.md#decision-reviewed-trinomial-interval) identifies the first interval with the question for \(1-u-v\).
[C1732](../claims/Yin_C_A1732_v1.md#decision-reviewed-marked-orders) gives a nonnegative logarithm when \(u,v,v^{-1}u\) have at least two infinite orders in one three-dimensional motion image with finite linear part.
Even when no order is assumed, [C1731](../claims/Yin_C_A1731_v1.md#decision-reviewed-local-motions) gives the bound when the motion criterion or the earlier local tests apply in every nontrivial subgroup on at most two generators.
Can this be proved for every torsion-free marked pair with an infinite virtually abelian image, without conditions on other subgroups?

In the regular operator norm, [C1761](../claims/Yin_C_A1761_v1.md#decision-reviewed-branching-bound) rules out a branch going far from a line when the norm is at most \(3/\sqrt2\).
Consequently [C1762](../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) gives nonnegative logarithms over all groups and a finite list of integral singular laws at fixed size over torsion-free groups.
[Odd subdivisions](../claims/Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) give [the unrestricted tests](../claims/Yin_C_A1764_v1.md#decision-reviewed-full-norm-tests) at every larger fixed bound even in the full norm.
At square size \(N\) the [smallest excess for a negative logarithm](../claims/Yin_C_A1765_v1.md#decision-reviewed-critical-norm) lies between two exponentials in \(-N\).
The [successive cuts of C1766](../claims/Yin_C_A1766_v1.md#decision-reviewed-long-chains) and [projection formula of C1767](../claims/Yin_C_A1767_v1.md#decision-reviewed-concentration) reduce the possible loss at excess at most \(e^{-cN}\) over torsion-free groups to a bounded size and support with at most exponential coefficient sum for each fixed \(c>0\).
For signed inputs the least norm excess with noncyclic closed walk group is of order \(2^{-N/2}\) by [C1775](../claims/Yin_C_A1775_v1.md#decision-reviewed-two-returns).
Its [four-port classification](../claims/Yin_C_A1774_v2.md#decision-reviewed-four-ports) leaves three possible central graphs.
By the [two-label comparison of C1776](../claims/Yin_C_A1776_v1.md#decision-reviewed-two-terms) and the [matching tables of C1777](../claims/Yin_C_A1777_v1.md#decision-reviewed-two-ratios), at excess at most \(2^{-\alpha N}\) with \(\alpha>1/3\) only the negative square can give a loss.
The scalar \(u+va+wb+zab\) then has \(uz/(vw)=-1\) or \(2\), and the list of coefficient choices is bounded at excess \(O(2^{-N/2})\).
The [two-vertex layers in C1778](../claims/Yin_C_A1778_v1.md#decision-reviewed-two-layers) give [exactly the primes two and three in C1779](../claims/Yin_C_A1779_v1.md#decision-reviewed-two-primes).
The [stability argument of C1780](../claims/Yin_C_A1780_v1.md#decision-reviewed-stable-pairs) and the [exclusion in C1781](../claims/Yin_C_A1781_v1.md#decision-reviewed-prime-factors) keep this restriction for finite attachments.
[C1782](../claims/Yin_C_A1782_v1.md#decision-reviewed-kernel-price) and [C1783](../claims/Yin_C_A1783_v1.md#decision-reviewed-realization) give the lower bound and matching realizations including the logarithmic cost of the kernel.
Throughout \(1/3<\alpha<1/2\), [C1784](../claims/Yin_C_A1784_v1.md#decision-reviewed-first-signed) reduces the determinant tests in both directions to two tables scaled by coprime pairs of signed integers supported on these primes.
A linear lower bound in the size is equivalent to a logarithmic lower bound in the coefficient height.
The [row choice in C1785](../claims/Yin_C_A1785_v1.md#decision-reviewed-cyclic-rows), [half-turn calculation in C1786](../claims/Yin_C_A1786_v1.md#decision-reviewed-half-turn) and [multiplier argument in C1787](../claims/Yin_C_A1787_v1.md#decision-reviewed-four-markings) settle all but four cyclic markings on an infinite metabelian quotient of the subgroup generated by the labels.
[C1788](../claims/Yin_C_A1788_v1.md#decision-reviewed-inverse-pairs) reduces these four logarithm tests to two inverse pairs with an explicit coefficient transformation and a factor from the ordinary determinant of the table.
A negative ordinary logarithm there forces finite abelianization of the normalized support subgroup.
Determine whether the remaining scalar tests admit a uniform bound without an infinite quotient.

For nonnegative inputs [C1768](../claims/Yin_C_A1768_v1.md#decision-reviewed-two-branches) bounds separation of all surviving branches from below and [C1769](../claims/Yin_C_A1769_v1.md#decision-reviewed-short-shapes) leaves a bounded number of signed terms without a denominator.
The [six rates in C1770](../claims/Yin_C_A1770_v1.md#decision-reviewed-discrete-rates) distinguish negative logarithms that persist at large size from a single negative logarithm at a matrix with kernel.
In particular the uniform question on torsion-free groups is equivalent to a constant lower bound for each exponential cap at sufficiently large sizes.
At excess \(2^{-\alpha N}\) with \(1/6<\alpha\le1/3\), [C1771](../claims/Yin_C_A1771_v1.md#decision-reviewed-first-exponents) reduces the question exactly to signed scalar trinomials.
The [leading norm correction of C1772](../claims/Yin_C_A1772_v1.md#decision-reviewed-spectral-edge) gives a chain of length \(l\) the weight \(2^{-l/2}\).
The [short relation tests in C1773](../claims/Yin_C_A1773_v1.md#decision-reviewed-short-relations) force an infinite metabelian quotient when too many short cycles coexist.
At girth ten this holds with four free cyclic classes at perimeter ten or four at perimeter twelve.
For every torsion-free group [C9 v9](../claims/Yin_C_A0009_v9.md#decision-reviewed-one-fifth) bounds the mass of the closed singular interval \([0,1/100]\) by strictly less than one fifth for every signed trinomial.
When \(a^3=b^2\) and \(T=1+a\pm b\), [C1858](../claims/Yin_C_A1858_v1.md#decision-reviewed-central-words) gives either a nonnegative ordinary logarithm or 120 distinct words modulo the common power.
In the latter case the [nine Bessel bounds of C1859](../claims/Yin_C_A1859_v1.md#decision-reviewed-nine-tests) share thirteen scalar parameters.
[C1860](../claims/Yin_C_A1860_v1.md#decision-reviewed-common-power-mass) bounds the kernel by less than \(253/10000\) and the mass on \([0,10^{-10}]\) by less than \(1/39\).
Can the exchange forced at the ends of words control the integral of the small positive tail when longer words may represent the same coset?
For varying real coefficients, [C1861](../claims/Yin_C_A1861_v1.md#decision-reviewed-angular-criterion) bounds the mass at angles where the compression cannot assign strictly positive weights to all three roots.
[C1862](../claims/Yin_C_A1862_v1.md#decision-reviewed-coefficient-regions) gives the exact coefficient regions of full angular exclusion inside the strict triangle for the two markings under its hypotheses.
With a common cube and square the resulting lower bound is the logarithm of the coefficient norm minus 22.
In the second marking the loss can also depend logarithmically on the ratio between the least coefficient modulus and the difference between the two coefficients on adjacent powers.
When they coincide, [C1871](../claims/Yin_C_A1871_v1.md#decision-reviewed-weighted-sums) gives the exact logarithm of \(1+a-t b\) under two separate tests for returns, both valid in the presentation with the single relation \((ba)^2=a^3\).
For a difference of two matrix polynomials [C1870](../claims/Yin_C_A1870_v1.md#decision-reviewed-unitary-comparison) checks positivity at roots of unity and compares the difference with one unitary minus the identity.
If only words in a subgroup can return, [C1872](../claims/Yin_C_A1872_v1.md#decision-reviewed-return-subgroup) keeps the terms there and bounds the correction on the kernel.
For signed permutation matrices with Haar laws, [C1873](../claims/Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) gets an exact incidence Gram formula for the difference of two inverse binomials on torsion-free groups.
Thus [C1874](../claims/Yin_C_A1874_v1.md#decision-reviewed-integral-coefficients) removes the word test entirely for integral coefficients with positive root values, giving a nonnegative omitted logarithm on torsion-free groups and a square root bound independent of the sizes and degrees.
[C1881](../claims/Yin_C_A1881_v1.md#decision-reviewed-signed-incidence) uses sparse random roots on infinite components to give a nonnegative omitted logarithm for signed incidences with finite stabilizers.
[C1882](../claims/Yin_C_A1882_v1.md#decision-reviewed-incidence-quotients) uses the column scales of these incidences to control both kernel contributions in a quotient.
This gives a nonnegative omitted logarithm and a linear count off zero on every discrete group for differences of inverse binomials whose two steps have only paths and cycles of infinite order return.

For signed partial permutations with \(P^2=Q^3=0\), [C1875](../claims/Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) proves a nonnegative omitted logarithm and a uniform linear bound off zero for \(I-P-Q+Q^2\).
A change by \(u\) in the last coefficient moves the kernel at most quadratically in the presence of a gap, with a distribution estimate even without a gap.
[C1876](../claims/Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting) realizes \(u^2B(u)\) for every integral matrix polynomial as the exact Schur complement, with a uniform gap at zero for bounded term counts per row and column.
[Two regularizations in C1877](../claims/Yin_C_A1877_v1.md#decision-reviewed-two-regularizations) recover the omitted logarithm and its infimum per coordinate over any family by a limit using only positive definite inputs.
[C1878](../claims/Yin_C_A1878_v1.md#decision-reviewed-small-coefficient) gives superlinear loss on a fixed finitely presented torsion-free group after changing the scalar coefficient by \(\exp(-\Theta(M^\gamma))\) for some \(\gamma>0\) at size comparable to \(M\), even after clearing the denominator on the entire matrix.
The sizes still grow.
For arbitrary path lengths with \(P^{a+1}=Q^{b+1}=0\), [C1879](../claims/Yin_C_A1879_v1.md#decision-reviewed-sharp-geometric) gives a sharp lower bound of \(\log(m+1)/m\) per unit of nullity for the alternating geometric sums with a single constant term, where \(m=\min(a,b)\).
Among sums of two path polynomials with the same constant and linear terms, [C1880](../claims/Yin_C_A1880_v1.md#decision-reviewed-path-coefficients) proves this is the only choice giving a lower bound linear in size.
One sequence of signed pairs suffices for superlinear loss at every other real choice.
Can one still classify the possibilities when the polynomial includes mixed words in the two steps?

For a directed walk with nonnegative weights, [C1883](../claims/Yin_C_A1883_v1.md#decision-reviewed-directed-edges) decreases chosen edges while lowering the initial diagonals at constant full logarithm below the regular spectral radius threshold.
At radius at most one this gives a lower bound from cycles of infinite order return.
On torsion-free groups [C1884](../claims/Yin_C_A1884_v1.md#decision-reviewed-critical-walks) obtains a nonnegative omitted logarithm for integral weights when no singular component reaches another, including every strongly connected graph.
Two levels of singular components can realize every integral matrix.
[C1885](../claims/Yin_C_A1885_v1.md#decision-reviewed-line-bound) compares the self-adjoint inverse trace with the integer line using just one nonzero entry at an infinite order group element and gives a square root bound at the edge for multiple types.
[C1889](../claims/Yin_C_A1889_v1.md#decision-reviewed-noncyclic-edge) gives a linear bound for noncyclic torsion-free returns, also for singular values via comparison of the real part.
At a critical scalar matrix the degree \(k-1\) in the largest diagonal entry is sharp for \(k\) types.
[C1886](../claims/Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) counts exits along the lift to bound the logarithmic return series on every group under just the exponential bound on closed walks.
The only divergence comes from finite strongly connected components with eigenvalue one.
[C1887](../claims/Yin_C_A1887_v1.md#decision-reviewed-return-growth) identifies the full logarithm under sublinear positive logarithmic growth of powers of the actual matrix and extends the omitted bound under the radius condition to arbitrary groups.
[C1888](../claims/Yin_C_A1888_v1.md#decision-reviewed-critical-examples) realizes the return threshold and sublinear logarithmic growth together with arbitrarily large operator spectral radius and one uniform power estimate on the disk.
[C1890](../claims/Yin_C_A1890_v1.md#decision-reviewed-directed-returns) bounds the partial sums of directed returns off critical finite components by a constant times the square root of the length under the closed walk growth condition alone.
For torsion-free groups the optimal power of the diagonal product is one half at fixed size and edge count.
[C1891](../claims/Yin_C_A1891_v1.md#decision-initial) proposes a lower bound from changes of weights by a potential, with a construction of the potential at recurrence when all edges inside type components are returnable.
The convexity and recurrence arguments await independent inspection.
Can the power hypothesis be removed for the full logarithm if there is no critical finite component, or can the Brown measure outside the disk make the estimate fail?

[C1789](../claims/Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) identifies the logarithm for stationary scalar weights on two levels of an infinite cyclic quotient and transfers fluctuation bounds to the small singular values.
For a torsion-free abelian kernel and at most \(s\ge2\) terms per level, [C1790](../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) gives uniform logarithmic moments of every order below \(1/(1-1/(2(s-1)^2))\).
For fixed labels and action, [C1791](../claims/Yin_C_A1791_v1.md#decision-reviewed-orbit-count) gives every order below two.
With two arbitrary free group polynomial weights and a separate free letter on the translating edge, [C1825](../claims/Yin_C_A1825_v1.md#decision-reviewed-free-weights) gives the same supremum for fixed labels and action.
For varying abelian labels and action a uniform moment strictly above one survives with fixed word bounds, by semialgebraic tests on the resolvent of the quotient.
[C1792](../claims/Yin_C_A1792_v1.md#decision-reviewed-local-levels) bounds the logarithmic determinant error from relations of length at most \(R\) by \(C_s R^{-1/(2(s-1)^2)}\), with optimal order for \(s=2\).
[C1798](../claims/Yin_C_A1798_v1.md#decision-reviewed-log-coupling) constructs common trigonometric approximations of sparse logarithms on subgroups with matching short relations.
[C1802](../claims/Yin_C_A1802_v1.md#decision-reviewed-relative-translations) gives a sharp relative small-value estimate under a short translation.
[C1803](../claims/Yin_C_A1803_v1.md#decision-reviewed-conditional-drift) uses symmetric differences to bound the absolute conditional drift in mean by the reciprocal of the tested length.
For monomial substitutions [C1799 v2](../claims/Yin_C_A1799_v2.md#decision-reviewed-sharp-mahler) gives an error in logarithmic Mahler measure of order at most \(1/t\), with \(t\) the ratio of shortest new relation to support diameter.
The same order works for convex Lipschitz tests of several logarithms, although the mean absolute change of two logarithms under any joint coupling can cost an additional factor \(\log t\).
A trinomial with three fixed exponents and varying integral coefficients forces the order \(1/t\) for the mean.
[C1800](../claims/Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) bounds the number of distinct orbit points in a box of \(r\) arbitrary labels by \(O_r(M^{r-1}\log(2M))\) for radius \(M\).
Together these estimates give [C1801](../claims/Yin_C_A1801_v1.md#decision-reviewed-three-per-level), with uniform moments of every order below \(1/(1-1/(2(s-2)))\) for \(s\ge3\) and determinant error of order at most \(R^{-1/(2(s-2))}\) up to logarithms.
For three terms per level the supremum of the uniform moment orders is exactly two.
[C1854](../claims/Yin_C_A1854_v1.md#decision-reviewed-periodic-coefficients) bounds orbit sums for linear motion with arbitrary periodic coefficients by counting the possible periods in a subspace of bounded dimension.
[C1855](../claims/Yin_C_A1855_v1.md#decision-reviewed-four-per-level) combines this with a four-phase estimate before specializing the labels.
For four terms per level the supremum of uniform logarithmic moment orders is also two, and agreement through length \(R\) controls the determinant logarithm to \(O(R^{-1/2}(1+\log R)^{5/2})\).
For a smooth test at scale \(s\) on five rotating vectors with lengths in a fixed positive interval, [C1856](../claims/Yin_C_A1856_v1.md#decision-reviewed-five-phase-maxima) bounds the sum of squared Fourier maxima over separate phase choices by \(O((1+\log(1/s))^3)\) when at least three speeds occur.
The angular Jacobian loss is offset by narrowing the Fourier box in directions perpendicular to two signed coefficient vectors.
Consequently [C1857](../claims/Yin_C_A1857_v1.md#decision-reviewed-five-per-level) gives the supremum two with five terms when the ratio of coefficient moduli within each five-term weight is bounded.
Can one keep the exponent with arbitrarily small coefficients on the fastest moving characters?
[C1826](../claims/Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) improves the orbit bound to \(O_r(M^{r-1})\) for \(r\ge2\).
Outside the subgroup \(P=\bigcup_{k,m\ge1}\ker(\alpha^m-I)^k\) the count is only logarithmic.
[C1827](../claims/Yin_C_A1827_v1.md#decision-reviewed-exponent-patterns) gives the sharp uniform bound of order \((1+\log M)^{s-1}\) on normalized minimal exponent patterns of length \(s\ge3\) at algebraic units of infinite order.
[C1828](../claims/Yin_C_A1828_v1.md#decision-reviewed-short-relations) then bounds the number of ordered minimal time patterns modulo \(P\) by a polynomial in \(1+\log M\), for each fixed relation length and generator count.
For \(P=0\), [C1829](../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) gives uniform summability of cumulants of every order under power approximation by Fourier polynomials in these boxes.
It gives diffusive moment bounds even for varying actions, and independent Gaussian block limits for a fixed action and observable.
[C1830](../claims/Yin_C_A1830_v1.md#decision-reviewed-interval-gain) distributes the interval penalty across lengths and gives the exact small drift limit from Gaussian block limits.
Consequently [C1831](../claims/Yin_C_A1831_v1.md#decision-reviewed-inverse-square) gives the sharp uniform inverse square bound with no logarithmic loss for \(P=0\) in the two-level family of C1825, including scalar weights.
For fixed weights and action the leading coefficient is half the integral of the asymptotic variance over quantiles of zero drift.
[C1832](../claims/Yin_C_A1832_v1.md#decision-reviewed-endpoint-slopes) computes the endpoint slopes of the mean logarithmic quantile for nonscalar quotient modulus.
[C1833](../claims/Yin_C_A1833_v1.md#decision-reviewed-inverse-cube) gives an inverse cube law for these weights, uniform over the relative scaling for the fixed pair.
At interior logarithmic radius \(u\) the coefficient is \(\pi^2 V^2/(6h)\) with \(V\) the asymptotic variance and \(1/h\) the logarithmic radial Brown density.
The integral example \(1-(1-x)U(v_1+v_2)\) has coefficient \(\pi^6/972\).
At fixed labels the logarithmic time span bound of [C1834](../claims/Yin_C_A1834_v1.md#decision-reviewed-zero-variance) gives a transfer function with all finite moments whenever the variance vanishes.
[C1835](../claims/Yin_C_A1835_v1.md#decision-reviewed-moment-test) then gives all logarithmic moments at that drift.
With positive variance the test for order \(k>2\) is integrability of \(|y-u|^{2-k}\) for the logarithmic Brown radius \(y\).
[C1836](../claims/Yin_C_A1836_v1.md#decision-reviewed-volume-leading-term) obtains the leading term of a one-parameter semialgebraic volume by rearrangements and minimizing faces.
At each finite logarithmic boundary with positive variance, [C1837](../claims/Yin_C_A1837_v1.md#decision-reviewed-boundary-asymptotics) gives a positive constant times \(t^{-2-\beta}(\log t)^{-m\beta}\) to leading order, with rational \(\beta\ge1\) and integer \(m\ge0\).
[C1838](../claims/Yin_C_A1838_v1.md#decision-reviewed-realized-boundaries) realizes every pair on a fixed finitely presented torsion-free group, with either behavior at every rational critical order at least three.
[C1839](../claims/Yin_C_A1839_v1.md#decision-reviewed-conditional-blocks) conditions the cumulant argument on the subgroup \(P\) of characters with polynomial orbits after passing to a power.
The remaining block sums have Gaussian limits with random invariant variance.
For \(1<\rho\le2\), [C1840](../claims/Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) reduces the uniform \(O(t^{-\rho})\) estimate in both directions to the interval gain of the conditional mean on a finite dimensional torus.
When only periodic characters contribute to that mean, the uniform inverse square estimate loses at most a squared logarithm and the exact fixed-operator limit uses only the components of zero drift.
[C1841](../claims/Yin_C_A1841_v1.md#decision-reviewed-small-variance) controls cumulant rates and interval gains even for variance as small as any fixed inverse power of the cost.
When a common period fixes \(P\) in the module generated by the labels, [C1842](../claims/Yin_C_A1842_v1.md#decision-reviewed-weighted-criterion) gives the moment criterion using the distribution of absolute drift divided by variance, weighted by variance.
[C1843](../claims/Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) recovers the small argument asymptotic of this distribution from any regularly varying logarithmic singular tail, and conversely.
[C1844](../claims/Yin_C_A1844_v1.md#decision-reviewed-period-approximation) represents coefficients from the field generated by real periods to power accuracy by rational functions averaged on tori, up to a common positive multiplier.
[C1845](../claims/Yin_C_A1845_v1.md#decision-reviewed-logarithmic-ray) and [C1846](../claims/Yin_C_A1846_v1.md#decision-reviewed-prescribed-means) use a simple zero in two logarithmic coordinates to prescribe the power of the resulting small conditional means.
On a fixed finitely presented torsion-free metabelian group [C1847](../claims/Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) gives integral elements with either behavior at every critical logarithmic moment \(2+\beta\) with \(\beta>0\) algebraic over that field, including \(2+\pi\).
[C1848](../claims/Yin_C_A1848_v1.md#decision-reviewed-independent-exponents) realizes \(t^{-2-\beta}(\log t)^\gamma(\log\log t)^h\) up to asymptotic proportionality for independently prescribed \(\gamma\) algebraic over the same field and nonnegative integer \(h\).
For a moving lamp with inward drift, [C1849](../claims/Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) gives an integrable error in the inverse square law uniformly to zero drift.
With an arbitrary positive contraction on an independent factor, [C1850](../claims/Yin_C_A1850_v1.md#decision-reviewed-log-recovery) then recovers both its kernel dimension and its omitted logarithm from an injective pencil of determinant one.
[C1851](../claims/Yin_C_A1851_v1.md#decision-reviewed-uniform-moments) transfers uniform lower bounds to corrected second moments and exhibits superlinear uncorrected moments even at bounded row and column cost on a fixed finitely presented torsion-free group.
On the conjugacy orbit of C413 the [cutoff test in C1852](../claims/Yin_C_A1852_v1.md#decision-reviewed-transient-coefficients) has sharp alternatives of vanishing and saturation, including for the logarithmic average of the coefficient.
The [two-way transfer in C1853](../claims/Yin_C_A1853_v1.md#decision-reviewed-inverse-square-transfer) gives the leading constant for regularly varying tails.
It yields a finite second logarithmic moment at threshold two already on the metabelian group of C1847 and examples with arbitrary finite strings of iterated logarithms in a fixed finitely presented torsion-free group.
Can the uniform estimate for every \(\rho<2\) be obtained when the conditional mean includes nonconstant polynomial motion?

For a general bounded \(X\), [C1863](../claims/Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) estimates the small singular mass of \(I-X\) by the large values of a weighted sum of squares and a positive trace series.
[C1864](../claims/Yin_C_A1864_v1.md#decision-reviewed-critical-power-exponents) proves sharpness for polynomial growth, including cyclic integral realizations at selected exponents.
Under sublinear growth of the positive logarithms of powers, [C1865](../claims/Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) gives the boundary logarithm from power traces and a separate estimate for its tail integral.
With vanishing positive power traces and square norm growth at most \(C\exp(C n^\beta)\), \(0<\beta<1\), [C1866](../claims/Yin_C_A1866_v1.md#decision-reviewed-stretched-exponential) obtains the sharp logarithmic tail order \(t^{-1/\beta}\).
By [C1867](../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers), uniform convergence of the normalized positive logarithms of powers to their limiting rates characterizes uniform integrability of the negative logarithms on the product with the circle, given uniform integrability of the positive logarithms at the first power.
[C1868](../claims/Yin_C_A1868_v1.md#decision-reviewed-angular-tails) shows that the additional condition for uniformity at all angles concerns only the Brown probabilities near the circle.
[C1869](../claims/Yin_C_A1869_v1.md#decision-reviewed-angular-sharpness) attains the angular loss even with vanishing positive power traces.
For integral matrices in degree one of a cyclic grading, can the convergence of these growth rates be estimated using only finite portions of the group and uniform estimates on the coefficients?
For finite cyclic quotients [C1793](../claims/Yin_C_A1793_v1.md#decision-reviewed-winding) controls cancellation of the two products when their ratio on a circle has nonzero winding exponent and the remaining factors have no zeros or poles in the open disk.
For any torsion-free marking \((u,x)\) with pairwise commuting \(u\)-conjugates of \(x\), [C1794](../claims/Yin_C_A1794_v1.md#decision-reviewed-cyclic-moments) therefore gives all uniform normalized logarithmic moments below two on three distinct labels \(1,u,ux\).
[C1795](../claims/Yin_C_A1795_v1.md#decision-reviewed-cyclic-locality) preserves the sharp \(R^{-1/2}\) rate with no hypothesis on the order of the cyclic quotient.
[C1796](../claims/Yin_C_A1796_v1.md#decision-reviewed-orbit-separation) separates a single orbit point with \(O(1+\log d)\) derivatives for a period \(d\), permitting zeros and poles on both sides of the unit circle.
Consequently [C1797](../claims/Yin_C_A1797_v1.md#decision-reviewed-arbitrary-polynomials) gives the same moments and rate for arbitrary \(f(x)-u g(x)\) of bounded degree with commuting conjugates of \(x\).
Can orbit separation handle two different labels with relations between their conjugates?
[C1447](../claims/Yin_C_A1447_v1.md#decision-reviewed-window-increments) recovers the regularized determinant on any group by finite sets of rows, with an explicit error depending only on the norm bound, column count, radius and regularization.
[C1461](../claims/Yin_C_A1461_v1.md#decision-reviewed-deletion-moments) gives a bounded error down to reciprocal radius for local choices of subsets matching a finite list of trace moments.
With a uniform positive lower bound on the selected distances to spans at every degree it excludes a kernel and bounds the ordinary logarithm.
A kernel or a strict logarithmic loss produces a finite polynomial obstruction, though an obstruction need not imply loss.
The missing uniformity as the regularization vanishes concerns the dependence on the radius.
Weighting this cost by a positive power of the fraction still to be revealed tests a power of the small spectral tail.
[C1417](../claims/Yin_C_A1417_v1.md#statement) preserves the unweighted test after adjoining a free tree boundary and independently erasing output coordinates at fixed density, even though finitely supported integral vectors now span the kernel after closure.
Compare the costs for deleting inputs and outputs, taking the new atom at zero into account.

For right-orderable groups [C1418](../claims/Yin_C_A1418_v1.md#statement) forces a cancellation among perfect matchings on every maximum square of a negative example.
The union of the cancelling matchings has trivial label on all its cycles.
[C1419](../claims/Yin_C_A1419_v1.md#statement) resolves cancellation in sums of rational functions on abelian cosets by compatible projections to the fraction fields and finite truncation identities.
[C1420](../claims/Yin_C_A1420_v1.md#statement) gives both determinant bounds of A0006 when deleting one row and one column leaves abelian blocks up to translations and permutations.
The integer coefficient loss is at most logarithmic in the largest coefficient at fixed size and number of terms.
Full-rank block minors with the indicated binomial factors give the nonnegative bound.
[C1421](../claims/Yin_C_A1421_v1.md#statement) cuts a right quotient by a finite decomposition of the division equation.
It extends the comparison and the zero test to sums of translated fractions from different Ore domains, including group algebras of amenable subgroups.
[C1422](../claims/Yin_C_A1422_v1.md#statement) therefore gives individual finiteness for the same border around amenable blocks and a computable uniform bound for blocks of bounded derived length.
[C1423](../claims/Yin_C_A1423_v1.md#decision-reviewed-support-intersections) needs common denominators only on the pairwise overlaps that carry the cancelled parts.
For two by two matrices [C1424](../claims/Yin_C_A1424_v1.md#decision-reviewed-two-columns) needs just one amenable intersection of two support difference groups in a row or column.
[C1425](../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) permits ordered cosets and reduces the joint full-rank and lower-bound problem for scalars to finitely generated subgroups without any nontrivial right-orderable image.
[C1426](../claims/Yin_C_A1426_v1.md#decision-reviewed-division-coefficients) proves the intersection comparison over a right-orderable quotient with division coefficients on the kernel.
[C1427](../claims/Yin_C_A1427_v1.md#decision-reviewed-quotient-matrices) tests the three matrix forms in the quotient and charges the logarithmic loss to finitely many matrices over the kernel.
At bounded derived length of the required quotient subgroups or intersections, [C1428](../claims/Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) gives a computable bound on the sizes and coefficient sums needed for the rank and logarithm tests there.

[C1446](../claims/Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) handles finite cancellation on ordered cosets without requiring the stabilizer to be normal.
[C1448](../claims/Yin_C_A1448_v1.md#decision-reviewed-single-window) bounds the logarithmic loss for two rows by a single stabilizer determinant and a choice of one scalar cost per subtraction.
For a trivial stabilizer and integer entries, [C1449](../claims/Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) gives a nonnegative bound after at most two subtractions followed by separation.
By [C1462](../claims/Yin_C_A1462_v1.md#decision-reviewed-divided-row), for a loss in its last scalar determinant some prime must occur at least to the fourth power in a multiplier denominator, and the points using that prime must escape every single coset of an amenable subgroup.
One divided row supported on the negative cone with an invertible constant can suffice at every precision.
By [C1453](../claims/Yin_C_A1453_v1.md#decision-reviewed-valuation-lift), a Hughes-free division ring over the residue group algebra of a locally indicable group lifts through every discrete valuation with that residue field.
[C1454](../claims/Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) excludes all powers of a prime when the affected points lie on one subgroup coset, the order is Conradian on every conjugate and the subgroup has that division ring over the prime field.
At fixed matrix size and number of group terms [C1455](../claims/Yin_C_A1455_v1.md#decision-reviewed-uniform-valuations) gives a single integer of polynomial size in the coefficient norm controlling the entire torsion length at all such primes on a locally indicable group.
[C1456](../claims/Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) gives finite tests for subgroup identities and leading expressions, including when both the group and the field vary.
Can the loss at higher prime powers occur without these subgroup hypotheses?

[C1450](../claims/Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) handles infinite cancellation when the shared terms lie on finitely many right cosets of one subgroup on which the order is two-sided.
Different subgroups suffice when their contributions after multiplying back the denominators overlap only finitely above the cut.
[C1451](../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) obtains rational interval restrictions and finite expressions for prescribed leading labels in a Conradian order.
[C1452](../claims/Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) thus permits Conradian restrictions on the subgroups used in C1450.
With the order hypothesis on all their conjugates, finitely many decompositions also exclude every gap in the image of the leading map.
[C1457](../claims/Yin_C_A1457_v1.md#decision-reviewed-mixed-borders) gives a computable lower bound logarithmic in the coefficient norm for bordered matrices combining arbitrary scalar denominators and blocks from such subgroups.
The support differences of each pair of denominators must generate groups whose intersection lies in the prescribed family, with distinct members intersecting trivially.
By [C1458](../claims/Yin_C_A1458_v1.md#decision-reviewed-series-independence), on a Conradian group a rational series supported on finitely many right cosets of one subgroup is rational on each coset.
[C1459](../claims/Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) uses independence over arbitrary series of a subgroup to construct compatible projections, in particular on any two subgroups with Conradian restrictions.
[C1460](../claims/Yin_C_A1460_v1.md#decision-reviewed-reachable-bounds) now gives uniform logarithmic control for a covering of common reachable positions, with two subgroups permitted to have arbitrary intersection.
For any number of subgroups, can simultaneous projections be extended when two incomparable proper intersections inside one member have no common normal subgroup with amenable quotient?
The remaining question over arbitrary right orders includes shared supports with no such covering.

[C1463](../claims/Yin_C_A1463_v1.md#decision-reviewed-bounded-replacements) controls infinite cancellation above any fixed label by grouping series tails at their lower cuts.
It needs common denominators only for the stabilizers of nonempty proper cuts.
With cofinal order-preserving left translations, [C1464](../claims/Yin_C_A1464_v1.md#decision-reviewed-division-at-cuts) obtains division on series through arbitrary nested inversions and a finite logarithmic bound for every matrix of full row or column rank there.
For a deficient matrix the remaining obstruction is the analytic value of the block that vanishes on series.
[C1465](../claims/Yin_C_A1465_v1.md#decision-reviewed-valuation-at-cuts) gives all prime powers for the two-row sign test under the same translation condition and amenability at all nonempty proper cuts.
[C1466](../claims/Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) identifies the analytic rank on the indicated class of subgroups by maximality of the series rank.
Full lifts of circle groups with amenable right-orderable point stabilizers supply the orders.
This includes the real projective group acting on the projective line, with the equality of ranks so far obtained on the stated subclass of subgroups.
[C1467](../claims/Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) proves uniqueness and stable flatness of a strongly Hughes-free division ring on that class.
[C1468](../claims/Yin_C_A1468_v1.md#decision-reviewed-two-degree-lift) recovers the exact residue division ring using the first two homological degrees, even without an order.
[C1469](../claims/Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) gives the analytic comparison and explicit logarithmic bounds over a division ring on a normal subgroup.
Only the quotient is ordered, and recurrence of every finite set of comparisons at both ends suffices in place of cofinal order-preserving translations.
On the class of C1466 this gives individual determinant class for the group if the kernel has integral ranks and determinant class.
[C1470](../claims/Yin_C_A1470_v1.md#decision-reviewed-affiliated-recognition) handles rank comparison in the minimal corners using only the indicated abstract division rings on the class.
[C1471 v2](../claims/Yin_C_A1471_v2.md#decision-reviewed-projected-comparison) passes determinant class from the kernel to the group with a finite denominator on the kernel and both order conditions on the quotient.
Its row projections also prove the equal-level comparison for arbitrary affiliated coefficients, even when the regularized integrals are infinite.
[C1472](../claims/Yin_C_A1472_v1.md#decision-reviewed-labeled-localization) gives finite proofs of invertibility from the same labeled matrices that control the logarithm.
[C1473](../claims/Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) gives a uniform estimate on extensions with the same marked ordered quotient, or a compact family of them, when the kernel ranks have a common denominator.
In a neighborhood it controls all but an arbitrarily small part of the positive mass using that denominator only on finitely many kernel matrices.
It controls all positive mass if the tested matrix itself has that denominator.
[C1474](../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) gives two finite section inequalities for a regularized logarithm and a Sylvester rank at increasing logarithmic scales.
[C1475](../claims/Yin_C_A1475_v1.md#decision-reviewed-approximate-kernel-ranks) now obtains the partial bound uniformly on all locally indicable quotients.
Even approximate agreement of the tested kernel ranks with the prescribed grid suffices.
For bounded word lengths in a free basis of a free quotient we can now control the whole integral.
[C1575](../claims/Yin_C_A1575_v1.md#decision-reviewed-finite-filtrations) confines the necessary dimension gaps to a computable list, even for real dimensions.
[C1576](../claims/Yin_C_A1576_v1.md#decision-reviewed-stack-depths) bounds the negative logarithmic integral of a free stack simultaneously at every truncation depth.
[C1577](../claims/Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) therefore gives the entire bound and the exact rank using finitely many kernel matrices, with no denominator hypothesis on the remaining kernel matrices.
For unbounded lengths the [moving leading coefficients of C1578](../claims/Yin_C_A1578_v1.md#decision-reviewed-moving-leading-terms) reduce this problem to [exact vanishing of the complementary Schur blocks in C1579](../claims/Yin_C_A1579_v1.md#decision-reviewed-upper-bound-transfer).
[C1580](../claims/Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) proves vanishing when the limiting quotient is built from amenable groups by tree actions and directed unions.
[C1581](../claims/Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) gives algebraic conditions on leading coefficients sufficient for the argument.
[C1582](../claims/Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) computes the exact rank from finitely many kernel ranks in a neighborhood of any effectively closed family in this class.
Under the same type of finite rank gap assumptions, [C1583](../claims/Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) bounds both logarithmic tails on the whole positive spectrum.
The bound uses the untruncated negative logarithmic integrals in the kernel.
[C1584](../claims/Yin_C_A1584_v1.md#decision-reviewed-residual-series) covers arbitrary products of free groups, and products of right-angled Artin groups with a common bound on the number of colors.
[C1585](../claims/Yin_C_A1585_v1.md#decision-reviewed-circle-defects) compares the clipped integrals by allowing singular inputs to inversion and charging their rank defects.
[C1586](../claims/Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) encodes the descent at several degree scales in finite calculations to which this comparison applies.
[C1587](../claims/Yin_C_A1587_v1.md#decision-reviewed-linear-loss) therefore gives the comparison at every common truncation depth, with a linear cost in discarded mass for rank errors on the finite list.
For every locally indicable quotient [C1588](../claims/Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) keeps the constant and logarithmic tests fixed at arbitrarily high accuracy.
Only the extra rank tests and their tolerance depend on the desired accuracy.
Can we remove all extra tests when the initial rank hypotheses hold exactly?

A different test for free inputs keeps all subspaces of a finite-dimensional base.
[C1607](../claims/Yin_C_A1607_v1.md#decision-reviewed-free-concentration) compares small singular counts of arbitrary free sums with those of the summands at compatible scalar centers.
For a stack of free measurements [C1613](../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) compares every count with the largest dimension deficit of their restrictions to a common subspace.
[C1616](../claims/Yin_C_A1616_v1.md#decision-reviewed-fixed-integrals) permits fixing the subspace throughout a truncated logarithmic integral, and over arbitrary bases gives a positive form test with bounded additive cost.
[C1609](../claims/Yin_C_A1609_v1.md#decision-reviewed-free-graphs) preserves the infimum of the full logarithm on replacing an arbitrary free graph by a graph over the base.
[C1612](../claims/Yin_C_A1612_v1.md#decision-reviewed-product-loss) controls the cost of products even when the right factor has a kernel.
[C1615](../claims/Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) transfers power decay at arbitrary input dimension and on a fixed graph ball.
For coefficients in a torsion-free abelian group [C1614](../claims/Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) gives uniform criteria through finite patterns of coefficients of ordinary minors.
The [lower semicontinuous count estimates in C1750](../claims/Yin_C_A1750_v1.md#decision-reviewed-lower-counts) allow the ranks of individual trials to drop.
[C1751](../claims/Yin_C_A1751_v1.md#decision-reviewed-free-products) then controls the entire positive spectrum for free products of inputs satisfying those estimates.
For a completely arbitrary free substitution [C1758](../claims/Yin_C_A1758_v1.md#decision-reviewed-free-guarantees) controls the top mass given by the minimum base rank, charging one upper tail of the substitution.
Test how much of the remaining positive spectrum can be controlled from the ranks and small singular values of linear tests on the substitution.

[C1476](../claims/Yin_C_A1476_v1.md#decision-reviewed-positive-mass) recovers the full omitted-zero integral of a bounded positive operator by taking the top mass predicted by its rank in relative Følner sections.
This works even if the normalized ranks of the sections do not converge to that rank.
[C1477](../claims/Yin_C_A1477_v1.md#decision-reviewed-sharp-sections) bounds the error in the lower comparison by half the excess rank for singular values of a whole row section.
For the opposite comparison the logarithmic integral on the full section gives a lower bound on the integral on the corresponding covered mass of the original matrix.
If these masses approach the original rank, a uniform normalized lower bound on the sections transfers without a Følner hypothesis.

For a Hughes-free division ring on a locally indicable group, [C1432](../claims/Yin_C_A1432_v1.md#decision-reviewed-double-cosets) resolves exact linear relations between two subgroup division rings by balancing over the intersection on each double coset.
The [descent with arbitrary coefficients in C1433](../claims/Yin_C_A1433_v1.md#decision-reviewed-diagonal-flatness) also detects each vector separately under the diagonal action.
[C1435](../claims/Yin_C_A1435_v1.md#decision-reviewed-pure-double-cosets) gives simultaneous independence on all double cosets with arbitrary module coefficients.
For the [marked losses of C1239](../claims/Yin_C_A1239_v1.md#the-conormal-module-and-the-individual-values), [C1434](../claims/Yin_C_A1434_v1.md#decision-reviewed-normal-tor) identifies the first self-Tor with scalar extension from any normal subgroup having locally indicable quotient.
Can one obtain lower bounds for the singular values in these comparisons, including when a relation approaches zero without vanishing?

For a locally indicable quotient, [C1436](../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) preserves the finite rank denominator of the kernel.
[C1437](../claims/Yin_C_A1437_v1.md#decision-reviewed-corner-logarithms) proves that determinant class on the kernel then suffices for determinant class on the group, with no division hypothesis on the kernel.
At a common denominator across a family, [C1438](../claims/Yin_C_A1438_v1.md#decision-reviewed-moving-corners) compares ranks using two orders of compression, and [C1439](../claims/Yin_C_A1439_v1.md#decision-reviewed-corner-tables) gives finite tests for leading terms even at changing cyclic quotients.
This gives [a computable list of kernel matrices in C1440](../claims/Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) controlling the entire negative logarithmic integral of any one word matrix, including with moving complex coefficients.
The uniform question is therefore equivalent for these families and their kernels.
[C1589](../claims/Yin_C_A1589_v1.md#decision-reviewed-projection-traces) replaces the common denominator by a lower bound for relative ranks on central summands of the rank closure of the kernel.
[C1590](../claims/Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) extends the estimates to conditional ranks on any central algebra contained in the kernel algebra.
The same tests and constants apply on a diffuse center.
In particular a uniform bound on the scalar nilpotence index of the complex regular closure suffices.
Under this bound [C1591](../claims/Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) puts the required central supports in one subgroup of finite abelianization with computably bounded generating words.
[C1592](../claims/Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) then compares the clipped integrals with a finite list on such a subgroup, even controlling moments of order below one.
A bound on the number of short generators with these properties cannot force bounded displacement on products of trees.
[C1601](../claims/Yin_C_A1601_v1.md#decision-reviewed-optimal-displacement) gives optimum \(2n+2\) for eight indispensable generators on a fixed finitely presented torsion-free group.
Test fixed matrices in its first Higman factor on the two markings related by conjugation by \(t^n\).
Without this hypothesis [C1593](../claims/Yin_C_A1593_v1.md#decision-reviewed-one-row-radius) uses approximate grid tests there for a prescribed mass loss.
Its fixed one-row increments can be measured first to choose the radius for full transfer from exact grid tests.
Can the radius in that assertion be bounded without these measurements?

For a subgroup containing the kernel of a locally indicable quotient, [C1596](../claims/Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) computes the support after expectation by a join in \(mB\) copies at size \(m\) and scalar nilpotence bound \(B\).
It uses [C1594](../claims/Yin_C_A1594_v1.md#decision-reviewed-least-cosets) and [C1595](../claims/Yin_C_A1595_v1.md#decision-reviewed-semisimple-cosets) to keep the expression on the subgroup.
[C1598](../claims/Yin_C_A1598_v1.md#decision-reviewed-computable-least-cosets) computes the least quotient coset without a specified representative.
[C1597](../claims/Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) bounds negative logarithms for repeated subgroup expectations and positive eliminations by a finite list on the kernel.
Can one obtain the needed projection estimates for a general stack by applying these operations only a bounded number of times, independently of the input displacements?

For every group [C1599](../claims/Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) detects the groupoid generated by the kernel projection of a positive group-ring matrix at the finitely many positions of the matrix itself.
The same pairing on the positive spectrum bounds the integral on scales where the strong negative pairings allow a proper deletion.
For the exact kernel [C1600](../claims/Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) gives an identity for affine actions and an order comparison with the Laplacian of a finite generating set in the full group algebra.
[C1602](../claims/Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) bounds its constants by fixed spectral quantiles on direct powers, polynomially in height for locally indicable groups.
Uniform comparison is equivalent by [C1604](../claims/Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) to both integrality in finite presentations and marked rank continuity.
[C1603](../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) isolates failure of the first by geometric nullities on a fixed matrix with just one moving power.
[C1608](../claims/Yin_C_A1608_v1.md#decision-reviewed-free-coordinate) gives the two tests by individual and uniform logarithmic bounds on injective differences of a kernel coordinate and its free conjugate.
The [two-column formula in C1759](../claims/Yin_C_A1759_v1.md#decision-reviewed-two-columns) transfers divergent truncated logarithmic moments of an injective weight with leading factor \(4\nu(A)-1\) when the summed nullity of the first input is strictly between one quarter and one half.
For injective tests on the universal group [C1760](../claims/Yin_C_A1760_v1.md#decision-reviewed-gap-equivalence) identifies A0004 with individual determinant class on that family, or with a gap at zero for just the cyclic weight.
Uniform lower bounds per column of the weight at bounded complexity of the first input also give marked continuity.
[C1611](../claims/Yin_C_A1611_v1.md#decision-reviewed-atomless-replacement) obstructs recovering projections from the moving power alone after preserving its geometric nullities.
For independent lamps with free shifts [C1610](../claims/Yin_C_A1610_v1.md#decision-reviewed-independent-lamps) gives an additive logarithmic bound, with an exact correction by the projection model when the sum of the lamp ranks is at most one.
For arbitrary shifts and one matrix at each site, [C1625](../claims/Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) identifies the optimal comparison cost with that of a family of ordinary determinants.
For rational torus lamps [C1626](../claims/Yin_C_A1626_v1.md#decision-reviewed-rational-lamps) gives uniformity even in the exponents at fixed coefficients, provided the universal rank test holds.
For homogeneous units with a unique extremal sum of degrees, [C1627](../claims/Yin_C_A1627_v1.md#decision-reviewed-exposed-border) bounds the full integral from below by one bordered determinant and the selected unit logarithms when the fixed table has integral ranks.
The [successive projections of C1629](../claims/Yin_C_A1629_v1.md#decision-reviewed-successive-supports) give a comparison at every threshold without integrality, paying for any missing rank times the truncation depth.
Can a sequence of projections achieve bounded total cost when no single choice gives the whole rank?
On positive spectral scales [C1618](../claims/Yin_C_A1618_v1.md#decision-reviewed-compressed-derivatives) bounds the squared norm of the compressed derivative by the threshold times the trace norm of the squared displacement multiplier.
[C1619](../claims/Yin_C_A1619_v1.md#decision-reviewed-betti-mass) uses all independent translates on the small singular space and the dimension of regular cocycles to bound its trace.
Two distinct nonidentity marks give a power bound above half the rank of the relation matrix.
Can one improve this to control the integral below that mass when the large negative pairings already generate the full groupoid?

For [the sparse pencils](../claims/Yin_C_A1222_v1.md#statement), [C1416](../claims/Yin_C_A1416_v1.md#statement) excludes a bounded number of types on full coset restrictions and on the specified windows even with the stated errors.
[C1620](../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) gives loss growing faster than the total coefficient sum with inverses absolutely summable at every exponential word weight.
The [perfect virtually abelian group of C1622](../claims/Yin_C_A1622_v1.md#decision-reviewed-weighted-substitution) allows a different perturbation on the two diagonal blocks.
Thus [C1623](../claims/Yin_C_A1623_v1.md#decision-reviewed-unimodular-weights) imposes a signed monomial as the commuting determinant while retaining inverses at all weights up to a power of the size.
Can the loss be realized with a finite group-ring inverse over the rationals?

[C1478](../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) realizes the losses of C1222 by routing the sparse matrices in a fixed solvable torsion-free quotient and using a boundary of two adjacent levels.
A single gapped integral column on a finitely presented torsion-free group has every normalized logarithmic limit up to its global value along increasing exhaustive Følner sequences over an infinite subgroup.
The whole loss beyond that global value occurs on the smallest excess mass of C1477.
Thus no control of the uncut logarithm follows even from a gap and a fixed template.
Can a comparable loss be forced on the predicted mass, for instance by an invariant choice of rows and columns?
[C1479](../claims/Yin_C_A1479_v1.md#decision-reviewed-boundary-test) gives an exact boundary test for complementary idempotents of finite propagation.
[C1480](../claims/Yin_C_A1480_v1.md#decision-reviewed-cyclic-sections) gives convergence for every group-ring matrix along intervals in a cyclic quotient when the kernel has a finite rank denominator and determinant class.
Allowing all Følner sequences then asks for a linear lower bound on sections of every fixed matrix over all finite subsets of the line.
[C1481](../claims/Yin_C_A1481_v1.md#decision-reviewed-chebyshev-sections) expresses this obstruction in one family by the sum of logarithmic integrals at the eigenvalues of a finite path.
Even ordinary compressions can fail with real coefficients, with arithmetic determining convergence for the scalar family.

[C1482](../claims/Yin_C_A1482_v1.md#decision-reviewed-path-tests) puts the uniform problem over all torsion-free markings on one specific sequence of sets on the line for matrices over the group of C413 times a cyclic group.
The unnormalized loss below a constant times reciprocal path length is equivalent up to a bounded additive error to the loss on the original conjugacy orbit.
The tested mass stays bounded and the extra sites beyond a single interval have vanishing density.
A bound on the loss divided by the number of sites would therefore still miss the required estimate.
Can a uniform lower bound be obtained from the two fixed endpoint maps after removing the unitary transport?

[C1483](../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) replaces a sparse square matrix by the unweighted biadjacency of a connected cubic cover at linear cost for any fixed prescribed girth.
[C1621](../claims/Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) detects the group of return labels in every exact full restriction by testing one eigenspace in all representations.
The examples of [C1624](../claims/Yin_C_A1624_v1.md#decision-reviewed-norm-restrictions) have superlinear logarithmic losses, inverses on every regular \(\ell^p\) space with \(1<p<\infty\), and no such restriction of index greater than one throughout a full norm neighborhood, even after fixed invertible changes and stabilization.
For the augmented systems of [C1628](../claims/Yin_C_A1628_v1.md#decision-reviewed-common-spaces), injectivity of nonzero integral scalars on torsion-free groups prevents transport of any fixed positive proportion of the small space to a window of bounded complexity under the specified coordinate changes.
With suitable identity summands even the common loss per coordinate tends to zero while that of the source tends to infinity.
Can one transfer the small spectrum of the unaugmented system by allowing a bounded sum of translations on each input?
[C1484](../claims/Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) retains the full scaled logarithmic profile of C1222 with girth proportional to the logarithm of the number of vertex types.
[C1485](../claims/Yin_C_A1485_v1.md#decision-reviewed-cubic-limits) realizes every limit up to the tree value, including negative infinity, on the same sequence of bases with one finitely presented torsion-free deck group.
The nonidentity labels can be confined to a fixed set of at most \(N^{1-\delta}\) positions for some \(\delta>0\), where \(N\) counts vertices on one side.
The exact short return probabilities and the vanishing proportion of labeled edges therefore give no lower bound for the normalized logarithm.
For a whole column section with one color per term and full incidence at each column, [C1735](../claims/Yin_C_A1735_v1.md#decision-reviewed-color-paths) bounds the normalized small singular mass by \(10s\) at threshold \(s\) for scalar coefficients of square sum one when endpoints determine short paths and the color sequences repeat sufficiently little.
[C1736](../claims/Yin_C_A1736_v1.md#decision-reviewed-free-colors) bounds the loss from the free comparison by a constant times the reciprocal path length.
[C1738](../claims/Yin_C_A1738_v1.md#decision-reviewed-matrix-paths) allows matrix coefficients with no shrunk subspace and a stronger condition on repetitions.
Thus a compression using such paths needs repeated readings, short cycles or a failure of the coefficient condition.
[C1487](../claims/Yin_C_A1487_v1.md#decision-reviewed-ordinary-columns) eliminates the ordinary columns and controls the residual coefficients by the denominator of a projection restricted to the affected rows.
In particular the loss is at most linear in graph size for a bounded number of exceptional columns on groups with a locally indicable subgroup of bounded index.
[C1488](../claims/Yin_C_A1488_v1.md#decision-reviewed-fixed-inverse) identifies the uniform assertion for torsion-free groups with convergence to the tree value for ordinary bases approaching that value, keeping the inverse entries at the chosen edges fixed while the labels vary.
Fixing the labels as well tests the individual assertion for finitely presented torsion-free groups.
[C1489](../claims/Yin_C_A1489_v1.md#decision-reviewed-inverse-realization) shows that the triple sum identities are the only restrictions on these rational entries.
[C1490](../claims/Yin_C_A1490_v1.md#decision-reviewed-height-and-size) identifies linear loss at boundedly many variable edges with the logarithmic height estimate at fixed support.
The first new obstruction already involves a rational linear combination of three group elements.
[C1491 v2](../claims/Yin_C_A1491_v2.md#decision-reviewed-extreme-products) handles the case of two coincident residues when the kernel acts nontrivially by increasing bijections.
It factors the whole extreme product coefficient, with [the constant coset included](../claims/Yin_C_A1491_v2.md#why-the-identity-coset-enters-the-comparison).
[C1492](../claims/Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) realizes three sets of scores by a character on a finite abelian cover.
[C1493](../claims/Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) retains exactly the union of optimal permutations and [C1494](../claims/Yin_C_A1494_v1.md#decision-reviewed-generating-difference) deals with the even orders having a generating difference up to one marking.
[C1495](../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) resolves the cancellation there by a weighted common power identity.
Thus a trinomial whose normalized labels generate a torsion-free group with infinite metabelianization is injective with nonnegative logarithm for Gaussian integer coefficients.
In the one-column case of C1488 this controls the logarithm directly after clearing denominators by the ordinary determinant.
[C1496](../claims/Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) compares with optimal assignments on any finite cover and evaluates components with vertex degrees at most two.
For dihedral quotients [C1497](../claims/Yin_C_A1497_v1.md#decision-reviewed-dihedral-covers) forces precisely such components by ruling out even alternating ties.
The abelian and dihedral hypotheses together amount to an infinite planar isometry image by [C1498](../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images).
[C1499](../claims/Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) lifts the selection to three homogeneous blocks with invertible affiliated coefficients over a normal subgroup.
For integral scalar inputs meeting three cosets, [C1500](../claims/Yin_C_A1500_v1.md#decision-reviewed-three-cosets) transfers a lower bound from size four over that subgroup, assuming integral ranks at the same size, with at most triple the coefficient sum.
[C1501](../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) now needs only a nonzero real character on a subgroup of index at most four, and [J15](../computations/programs/Yin_J_A0015/readme.md) leaves four lines at index five.
On each line [C1502](../claims/Yin_C_A1502_v1.md#decision-reviewed-three-paths) retains three paths and compares a new triple at exactly the same regularization.
The total absolute value of the individual logarithms grows by a factor at most three against a trace factor of at least five.
Hence [C1503](../claims/Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) gives the nonnegative integral bound for three terms whenever every nontrivial two-generator subgroup has such a small cover or a nontrivial ordered coset set.
For an irreducible three-dimensional action [C1728](../claims/Yin_C_A1728_v1.md#decision-reviewed-solid-motions) and [J16](../computations/programs/Yin_J_A0016/readme.md) reduce finite linear images to eight lines.
[C1729](../claims/Yin_C_A1729_v1.md#decision-reviewed-complementary-covers) resolves three for scalar coefficients by a braid identity and a second cover when a five-column cycle cancels.
On the other five [C1730](../claims/Yin_C_A1730_v1.md#decision-reviewed-square-descent) replaces one or both normalized generators by their squares, possibly retaining two triples.
[C1731](../claims/Yin_C_A1731_v1.md#decision-reviewed-local-motions) uses separate regularization parameters at the embeddings so the nonzero integer norm of the pivot product controls every branch.
[C1734](../claims/Yin_C_A1734_v1.md#decision-reviewed-normal-criteria) applies this to low-rank virtually abelian images and certain finite extensions of locally indicable groups.
For arbitrary square supports [C1605](../claims/Yin_C_A1605_v1.md#decision-reviewed-relator-flows) gives a sufficient bound on the relator flows in a single cover to retain a matching after few changes.
It suffices to control the flows with few negative entries off the initial matching.
[C1606](../claims/Yin_C_A1606_v1.md#decision-reviewed-triangle-quotients) gives a positive circulation after deletion of isolated edges and parallel pairs for every Euclidean or hyperbolic triangle quotient with its standard marking.
The determinant comparison uses only infinite order of the three differences upstairs.
Can the positive circulation be realized for arbitrary generators of the same triangle groups?
[C1526](../claims/Yin_C_A1526_v1.md#decision-reviewed-fixed-weights) chooses one probability vector on the three labels for every coefficient choice, using maps of the simplex with Lipschitz constant at most \(3/5\) in each replacement.
For sums of ordered products of varying pairs the cost involves only the two endpoint coefficients and the individual homogeneous terms, even when they do not commute.
For larger covers test how the comparison behaves when two branch columns share a row of degree two or an entire alternating cycle has identity return.
For a direct order argument, the required invariant extension cannot be assumed even for a deterministic partial order on a free group, as illustrated in [Alp26](../audits/literature/Alp26/readme.md#unaudited-discovery-overview) building on [GLM24](../audits/literature/GLM24/readme.md#unaudited-discovery-overview).

1. **The loss in fixed size.**
   [C1108](../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) obtains the power saving by using different prime sets at different pivots, with a common triangular computation of the integral divisions.
   [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) gives a negative answer to the bounded-row and bounded-column question even on \(V_*\) with a fixed pair of labels, bounded invertibility and monomial commuting determinant.
   Its step function example gives one depth at which the rescaled negative logarithms concentrate in integral.
   A fixed-size torsion-free construction must retain enough of the small singular subspace when the auxiliary coordinates are removed.
   With a bounded number of occupied entry and label pairs, [C1271](../claims/Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) limits the loss to a computable multiple of the logarithm of the coefficient norm plus two on groups with a locally indicable subgroup of bounded index.
   In a family of integral ranks a faster loss at bounded support forces the same failure on injective matrices on finitely generated subgroups with finite abelianization.
   Test whether these subgroups permit an unbounded denominator at bounded support, including when the coefficients on only one side are bounded.
   [C1319](../claims/Yin_C_A1319_v1.md#decision-reviewed-reversible-orbit) reaches the determinant by reversible column operations and controls the intermediate norms.
   Under a norm cap, [C1320](../claims/Yin_C_A1320_v1.md#decision-reviewed-contraction-rate) computes the exact power exponent of the best contraction from the largest loss of rank in a limit.
   For a torsion-free group, [C1321](../claims/Yin_C_A1321_v1.md#decision-reviewed-correlation-descent) allows monotone descent on the original group.
   [C1322](../claims/Yin_C_A1322_v1.md#decision-reviewed-single-column) reduces both failures to unbounded weighted sums of squared correlations along paths of a single column.
   Test whether growth can be excluded for paths restricted by the subgroups generated by the successive translations, including paths that alternate between such subgroups.
   The rate formula leaves open arbitrarily slow divergence at continuous rank.
   [C1325](../claims/Yin_C_A1325_v1.md#decision-reviewed-division-products) gives exact algebraic tests over all torsion-free groups in terms of scalar product identities in division rings.
   [C1326](../claims/Yin_C_A1326_v1.md#decision-reviewed-regularizations) separates a single exclusion at the identity from the bounds at inverses.
   A scalar commutator equal to one half in a rational regular closure would give [at least square root growth](../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) in a fixed integral matrix.
   [C1330](../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) and [C1331](../claims/Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) show why integral matrix ranks, faithfulness on the complex group algebra and exact trace tests on finitely many prescribed infinite-index subgroups do not rule this out.
   Determine which consequences of the regular trace prevent scalar commutators for fractions and more general products, or construct an actual group with the required relation.
   For products with separate identifications of the marginal laws use also [the sharp overlap condition](../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs).
   With the common subgroup in [C1333](../claims/Yin_C_A1333_v1.md#decision-reviewed-intermediate-groups), the stronger [positive map estimate](../claims/Yin_C_A1332_v1.md#decision-reviewed-positive-maps) applies even after selecting injective double coset parts.
   [C1334](../claims/Yin_C_A1334_v1.md#decision-reviewed-balanced-products) rules out a nonunit modulus for all finite supports under the indicated support and injection conditions.
   For an additive commutator equal to the identity, [C1335](../claims/Yin_C_A1335_v1.md#decision-reviewed-heisenberg-cost) forces an infinite product supremum with at least logarithmic growth of the total loss in logarithmic depth.
   [C1336](../claims/Yin_C_A1336_v1.md#decision-reviewed-weyl-division-ring) attains this order for the two operators together.
   Even excluding the product at one in a tracial division ring does not suffice in [C1340](../claims/Yin_C_A1340_v1.md#decision-reviewed-separated-products).
   Its valuation detects a nonzero element of negative value.
   Test whether every such loss in an abstract embedding admitting the scalar exclusion can be detected by a valuation or a smaller rank while keeping a faithful group action on reduction.
   In particular distinguish the effect of the two conjugacy classes on a residue trace from their effect on the original ranks.
   With extra free letters, [C1341](../claims/Yin_C_A1341_v1.md#decision-reviewed-bounded-rank) rules out any smaller normalized matrix rank already on the bounded part of the actual regular closure.
   In particular no nontrivial valuation of a division closure can stay nonnegative on that entire part.
   The nonregular example continues to have divergent logarithmic integral under these restrictions.
   [C1441](../claims/Yin_C_A1441_v1.md#decision-reviewed-cyclic-cut) detects the full logarithmic obstruction on the original group by a first Tor over a single cyclic shift on a wreath product.
   At depth \(R\), a geometric sum of length \(\lceil R\rceil+4\) retains the loss even after separate large projection cuts on its two factors.
   The cyclic algebra acts freely on the coefficient algebra, but unrestricted affiliated coefficients can still give nonzero Tor.
   Can the rationality of the input move the cyclic denominator past the separated coefficients into the logarithmic ring?
2. **Dimension costs in free products.**
   A universal linear bound without any assumption at the vertices is impossible, since each factor embeds with its regular spectral measures preserved.
   [C1274](../claims/Yin_C_A1274_v1.md#decision-reviewed-free-cuts) separates the exact logarithmic costs of projected rows on the factors from a continuous remainder under stabilization of ranks on a finite flag.
   [C1275](../claims/Yin_C_A1275_v1.md#decision-reviewed-uniform-products) compares the whole positive tail with finitely many vertex tests for a fixed graph with finite edge groups, and uniformly on families with locally constant ranks over the indicated field.
   With finitely many rank values per test, decide whether the field in C1275 can force an extra loss at one factor, or whether the separated markings can be replaced by words of growing syllable length.
   Under this hypothesis and algebraicity of all the limit fields, failure on a fixed mixed word matrix in the separate markings already requires failure on a fixed integral test at a vertex.
   For an arbitrary common central subgroup the [single amalgam comparison of C1284](../claims/Yin_C_A1284_v1.md#decision-reviewed-central-small-spectrum) uses products of the vertex centers as measurable functions.
   [C1285](../claims/Yin_C_A1285_v1.md#decision-reviewed-commuting-copies) gives a different uniform comparison with commuting copies, by testing linear independence at both ordinary and exponential cutoffs.
   [C1286](../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) determines every height on a torsion-free abelian subgroup from primitive exterior coordinates and supplies common minimizers when the two centralizer conditions hold.
   [C1287](../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) charges just the coefficient ranks and edge traversals in this case, under the determinant sign at the vertices.
   [C1288](../claims/Yin_C_A1288_v1.md#decision-reviewed-invisible-edges) includes embeddings invisible to all sofic quotients.
   [C1289](../claims/Yin_C_A1289_v1.md#decision-reviewed-index-cost) induces the metric to a finite-index subgroup and pays at most half the logarithm of each index per traversal.
   For an arbitrary cyclic subgroup in a torsion-free vertex, the case still to test is that of unbounded sizes of finite conjugacy orbits.
   Determine whether an estimate independent of the indices can be proved, or whether the dependence on them can lower the determinant without bound for a single fixed word matrix.
   With [C1292](../claims/Yin_C_A1292_v1.md#decision-reviewed-change-of-inputs) one can compare a free sum over any base to a matrix with a change of inputs commuting with the base.
   A finite list of free letters suffices to make the nullities agree under the commutant and rank assumptions.
   [C1293](../claims/Yin_C_A1293_v1.md#decision-reviewed-centralizer-edges) uses this for nonabelian edge groups identified by centralizers.
   [C1294](../claims/Yin_C_A1294_v1.md#decision-reviewed-graph-products) transfers division and determinant class from direct products to graph products, with a uniform test for bounded numbers of vertex letters.
   Test whether the number of copies of a vertex group can be bounded independently of the matrix when automorphisms have finite orbits off the identity.
   In this approach to an arbitrary amalgam one still needs compatible embeddings in a group where selected logarithms are already controlled.
   [C1295](../claims/Yin_C_A1295_v1.md#decision-reviewed-compatible-heights) gives the coefficient-independent cost for compatible groups satisfying the sign and its orbit conditions.
   [C1296](../claims/Yin_C_A1296_v1.md#decision-reviewed-mixed-logarithms) gives the iteration with a fixed factor and a single two-generator test of individual finiteness under the mixed division assumption.
   [C1313](../claims/Yin_C_A1313_v1.md#decision-reviewed-vertex-comparison) compares to any homomorphism injective on the vertices when the rank is retained, and gives a passage to intersections with a common rank denominator on the approximating graphs.
   [C1314](../claims/Yin_C_A1314_v1.md#decision-reviewed-finite-quotients) recovers the original rank after a finite quotient twist by combining right translation symmetry with the Fourier supports at each new matrix position.
   [C1315](../claims/Yin_C_A1315_v1.md#decision-reviewed-simultaneous-edges) permits arbitrary intersections and equalizers under the simultaneous hypotheses there.
   With complex rank integrality the [free group on a permutation set in C1316](../claims/Yin_C_A1316_v1.md#decision-reviewed-orbit-quotients) extends the tests to all subgroups in elementary amenable images and in the larger class specified there.
   With no compatible ambient realization [C1317](../claims/Yin_C_A1317_v1.md#decision-reviewed-two-tails) gives power and logarithmic bounds from two dimension inequalities over the entire base algebra.
   [C1318](../claims/Yin_C_A1318_v1.md#decision-reviewed-amalgam-tails) verifies them for a sum across an edge with one trivial conjugate intersection and a distinct inverse double coset, using one of three tests on the remaining data.
   For a stable letter plus any vertex operator, [C1617](../claims/Yin_C_A1617_v1.md#decision-reviewed-stable-letter) separates the two small singular spaces after conditional expectation onto the edge.
   A reversing symmetry gives a sharp resolvent bound and linear spectral decay even for arbitrary edge algebras.
   Can one iterate the separation estimate across different subspaces of the edge in the absence of symmetry?
   Determine whether, when every edge subgroup is malnormal in each adjacent vertex, separating the subspaces of equality in the rank formula for a general stack leaves the required strict excess on small and intermediate projections.
   [C1344](../claims/Yin_C_A1344_v1.md#decision-reviewed-ordered-volumes) gives a different test using logarithmic volumes modulo bounded errors and a finite list of possible dimensions.
   [C1345 v2](../claims/Yin_C_A1345_v2.md#decision-reviewed-logarithmic-incidences) requires agreement of the optimizing subspaces only at each incidence.
   With complex coefficients [C1346](../claims/Yin_C_A1346_v1.md#decision-reviewed-logarithmic-extensions) establishes this agreement using copies and a fold through a quotient, and [C1347 v2](../claims/Yin_C_A1347_v2.md#decision-reviewed-tree-products) applies it to arbitrary graphs of virtually locally indicable groups.
   [C1442](../claims/Yin_C_A1442_v1.md#decision-reviewed-relative-flatness) gives the required derivation extensions, and [C1443](../claims/Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) recovers the rank filtrations from the kernel at a finite total denominator.
   Thus [C1444](../claims/Yin_C_A1444_v1.md#decision-reviewed-local-denominators) transfers complex determinant class in both directions even when denominators are finite only on each finitely generated subgroup.
   With a single denominator it also compares logarithmic filtrations at every subgroup.
   [C1445](../claims/Yin_C_A1445_v1.md#statement) obtains the denominator for a hierarchy of quotients from the inverse images of their finite subgroups.
   This removes the need to know any denominator on the extension in advance for torsion-free quotients in that hierarchy.
   [C1348](../claims/Yin_C_A1348_v1.md#decision-reviewed-uniform-rank-loci) and [C1349](../claims/Yin_C_A1349_v1.md#decision-reviewed-moving-regular-ring) identify the ranks and subgroup rings in the algebraic ultraproduct even with moving coefficients under the polynomial estimates.
   [C1350](../claims/Yin_C_A1350_v1.md#decision-reviewed-point-subgroups) permits different points at successive crossings and controls the logarithms for the addition maps.
   This gives [a uniform logarithmic bound](../claims/Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) on products of trees at bounded displacements and bounded indices of locally indicable subgroups in tuple stabilizers.
   Already for one tree and a fixed integral template, can the displacement bound be dropped, or can longer paths force unbounded losses?
   Test whether one can control the subgroup of the marking by rational characters of the vertex groups, even if stabilizers of the subgroup are infinitely generated.
   For an arbitrary edge group, seek a bound on the number of relevant crossings from the relations forcing finite abelianization.
3. **Gaussian-covariance, measured-cost state, and integral-frame test families on a single injective Gram matrix ([C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C1201](../claims/Yin_C_A1201_v1.md#decision-reviewed-measured-cost)–[C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames), [C1323](../claims/Yin_C_A1323_v1.md#decision-reviewed-binomial-products)).**
   Test explicit sequences of bounded positive covariances $C_m\in M_k(\mathcal N(G))_+^\times$ normalized by $\operatorname{Tr}_G(AC_m)=k$ alongside bilateral-valuation measured-relative-entropy state extensions $H_{\mathbb C[G]}(\tau_G\mid\varphi)<\epsilon$ (`C1201`–`C1202`), integral-frame infima (`C1203`), and signed binomial-product multipliers (`C1323`, consolidated from paused [Yin_S_A0025](Yin_S_A0025.md#route)) on candidate torsion-free $\mathcal S_{\mathrm{fa}}(G)$ injective Gram matrices.

   [C1342](../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) recovers the escaping logarithmic integral from the limiting mass at zero after summing freely independent copies of the inverse with geometric weights and inverting again.
   [C1343](../claims/Yin_C_A1343_v1.md#decision-reviewed-integer-columns) gives a finite column test for the resulting trace using a single power of two as the spacing parameter.
   Seek an arithmetic lower bound on the energy at one such spacing or construct integral columns whose endpoint is large relative to the output at every spacing.
   A fixed trial compares only one finite inverse sum.

   [C1504](../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) permits arbitrary affiliated changes of basis between elements of the logarithmic ring.
   [C1505](../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) constructs all Brown projections in the original algebra, and [C1506](../claims/Yin_C_A1506_v1.md#decision-reviewed-power-spaces) proves invariance of both power growth spaces even without a logarithmic hypothesis.
   For an extension of a unitary by a scaled copy, [C1507](../claims/Yin_C_A1507_v1.md#decision-reviewed-growth-obstruction) detects divergence by coincidence of these spaces throughout the radial gap.
   This rules out every affiliated similarity to a logarithmically integrable operator in that case, even after trace-preserving enlargement.
   Uniform bounds require a common scaling for which the two projections stay apart in operator norm.
   The decisive issue is whether an integral Gram inverse on a torsion-free group forces such separation for the dyadic free unitary.
   The two diagonal blocks by themselves cannot ensure it.

   [C1508](../claims/Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) discards errors whose successive triangular diagonal compressions tend to zero in measure.
   [C1509](../claims/Yin_C_A1509_v1.md#decision-reviewed-flag-translation) translates Brown laws by arbitrary logarithmically integrable diagonal functions, giving [C1510](../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) on simultaneous triangular forms of commuting logarithmic operators in the original algebra.
   [C1511](../claims/Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) transfers full logarithms and inverse tests to the normal diagonal at every matrix size.
   The omitted-zero comparison requires equality of ranks, since even a square-zero operator can hide an infinite integral in the excess rank.
   [C1512](../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) gives generic rank at nonnormal tensor variables when the joint Brown probability charges no proper algebraic hypersurface.
   [C1513](../claims/Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) computes the exact one-point logarithmic cost, and [C1514](../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) removes the limiting nullity of the triangular sections even when it is never attained.
   For any rational matrix over a free group [C1748](../claims/Yin_C_A1748_v1.md#decision-reviewed-free-tensor-costs) gives the finite cost test and effective optimization after exponentiation.
   Only an eigenvalue away from the test point forces infinite cost.
   [C1749](../claims/Yin_C_A1749_v1.md#decision-reviewed-brown-densities) describes the Brown laws in the comparison by atoms and densities on the plane and on finitely many real algebraic arcs.
   [C1515](../claims/Yin_C_A1515_v1.md#decision-reviewed-square-test) turns rectangular inputs into a square test by multiplying on both sides by the adjoint of one independent Haar evaluation.
   [C1516](../claims/Yin_C_A1516_v1.md#decision-reviewed-weighted-centers) allows several test points, and [C1517](../claims/Yin_C_A1517_v1.md#decision-reviewed-signed-points) gives up to three Gaussian integer points at cost \(\log 2\) for the signed two-term sums, including the cyclic sixfold exception.
   [C1518](../claims/Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) gives the full generic rank and an explicit omitted-zero bound for arbitrary matrix polynomials in one such sum over an independent group satisfying the determinant inequality.
   In the one-point cases a constant coefficient of maximal rank instead permits an arbitrary coefficient group, with loss at most the degree times the rank times \(\log 2\) from that coefficient.
   [C1519](../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) and [C1520](../claims/Yin_C_A1520_v1.md#decision-reviewed-successive-tests) pass from all integral directions at a grid of points to successive removal of the logarithmic masses.
   [C1521](../claims/Yin_C_A1521_v1.md#decision-reviewed-directional-sections) gives exact integration of full logarithms and the corresponding section criterion with independent operator coefficients.
   [C1522](../claims/Yin_C_A1522_v1.md#decision-reviewed-degree-costs) adds the losses for several independent signed pairs, with one rectangular compression.
   [C1523](../claims/Yin_C_A1523_v1.md#decision-reviewed-alternating-products) removes the cost of that compression by repeating a polynomial and its reflected adjoint at two independent tuples.
   For an arbitrary rectangular polynomial of multidegree bounded by \((d_i)_i\) over an independent group satisfying the determinant inequality, the resulting rank is its maximum scalar rank \(\rho\) and its omitted-zero logarithm is at least \(-\rho(\sum_i d_i)\log 2\).
   [C1524](../claims/Yin_C_A1524_v1.md#decision-reviewed-polynomial-means) and [C1525](../claims/Yin_C_A1525_v1.md#decision-reviewed-polynomial-tests) allow a monic polynomial to treat all its roots together and an expanding circle to account for the unused weight.
   [C1527](../claims/Yin_C_A1527_v1.md#decision-reviewed-nonmonic-tests) gives an additional test for a nonmonic factor with a prescribed value at its roots.
   [C1528](../claims/Yin_C_A1528_v1.md#decision-reviewed-weighted-pairs) thus removes the full degree loss for independent pairs with nonzero Gaussian integer weights, including the cyclic sixfold case.
   Under the fixed weight hypothesis this works even for homogeneous blocks of nonnegative full logarithm in separate tensor positions.
   [C1529](../claims/Yin_C_A1529_v1.md#decision-reviewed-summed-means) separates the first reduced values over a finite central partition while imposing the directional bounds only on their sum.
   [C1530](../claims/Yin_C_A1530_v1.md#decision-reviewed-central-tests) thus allows the potential laws to depend on the coefficient center, and [C1531](../claims/Yin_C_A1531_v1.md#decision-reviewed-corner-weights) obtains the required bounds for a translated power of two equally acting lifts.
   [C1532](../claims/Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) counts only the rows crossing a cyclic boundary in a diagonal change of basis.
   [C1533](../claims/Yin_C_A1533_v1.md#decision-reviewed-central-ranks) gives generic ranks independently of integrality.
   For a polynomial over the kernel evaluated at \(\alpha g+\beta h\) with the same conjugation action on the kernel, [C1534](../claims/Yin_C_A1534_v1.md#decision-reviewed-common-action) therefore allows singular endpoints.
   Under its hypotheses the loss is at most the degree times the smaller matrix dimension times \(\log(|\alpha|+|\beta|)\), independent of the order of the common cyclic degree.
   The loss vanishes when the common degree has infinite order or a square submatrix attains the entire rank with full rank.
   [C1535](../claims/Yin_C_A1535_v1.md#decision-reviewed-fixed-relations) removes the loss when the action fixes every lifted relator value, in particular when the kernel is centerless.
   It realizes the common action by a cyclic generator commuting with both lifts.
   When the action moves a lifted relator value this realization is impossible.
   [C1539](../claims/Yin_C_A1539_v1.md#decision-reviewed-ordered-selection) selects the first independent row and column parts in any orders.
   [C1540](../claims/Yin_C_A1540_v1.md#decision-reviewed-selected-logarithms) proves the same arithmetic lower bound on that compression by estimating sections of alternating products.
   [C1541](../claims/Yin_C_A1541_v1.md#decision-reviewed-diagonal-comparison) charges a diagonal change of basis only the mean logarithms paired with the successive rank increments.
   [C1542](../claims/Yin_C_A1542_v1.md#decision-reviewed-cycle-sign) therefore removes the entire loss in C1534, even for moved relation values.
   It allows different actions on successive edges of a cycle with inner total action, keeping the same action for the two lifts at each edge.
   Paths with the same starting and ending vertices occupy one matrix block.
   In one block put \(A+I(x+2y)+B(x+y)(x+2y)\) with the same height on the two generators and \(x^{-1}y\) of infinite order.
   [C1543](../claims/Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) gives the optimal integral lower bound when either end coefficient has square zero.
   With both cubes zero, [C1544](../claims/Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) encodes matrices of identity augmentation and [C1545](../claims/Yin_C_A1545_v1.md#decision-reviewed-nilpotent-tests) recovers both torsion-free determinant questions even for injective inputs and a prescribed commuting determinant.
   [C1546](../claims/Yin_C_A1546_v1.md#decision-reviewed-quadratic-profiles) retains the arbitrary logarithmic profiles of C1222 with a fixed pair and increasing sizes.
   [C1547](../claims/Yin_C_A1547_v1.md#decision-reviewed-close-binomials) gets unbounded negative logarithms per coordinate even under exponentially small algebraic changes of the second binomial from equality.
   Its perturbed weights need not be integral.
   With independent subgroup heights on \(x^{-1}y,yx^{-1}\), [C1549](../claims/Yin_C_A1549_v1.md#decision-reviewed-rank-one-square) gives the sign for a cubic nilpotent with square of rank one by the [ordered block determinant in C1548](../claims/Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks).
   For the ordered products \(u^i v^j\) of a torsion-free pair with independent heights and no commuting nonzero powers, [C1550](../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) gives the integral sign up to rank two of either coefficient array.
   [C1551](../claims/Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) keeps both exponents in \([-2,2]\) by controlling all partial exponents of each marked word.
   [C1552](../claims/Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) reduces both questions to injective \(I+A D\) of commuting determinant one, with \(\operatorname{rank}A\ge3\), entries of \(A\) in \(\{0,\pm1\}\) and sixteen choices of translates of \((u-1)(v-1)\) on the diagonal of \(D\).
   With a quotient onto \(\mathbb Z\wr\mathbb Z\) sending \(u\) to the origin and \(v\) to the shift, [C1553](../claims/Yin_C_A1553_v1.md#decision-reviewed-successive-variables) permits separate heights for the conjugates of \(u\).
   [C1554](../claims/Yin_C_A1554_v1.md#decision-reviewed-first-weight) keeps only the one-variable costs in the first coefficient on the quotient.
   [C1555](../claims/Yin_C_A1555_v1.md#decision-reviewed-factor-costs) recovers them in the original group on ordered fractions and successive row or column variables.
   [C1556](../claims/Yin_C_A1556_v1.md#decision-reviewed-ordered-three) therefore gives the integral sign up to size three even when two leading rows lie in a common constant line.
   [C1557](../claims/Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) removes \(h=3\) in the preceding tests while retaining this quotient.
   [C1558](../claims/Yin_C_A1558_v1.md#decision-reviewed-truncated-equations) and [C1559](../claims/Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) give individual finiteness for all matrices over the algebra from one ordered multiplier of size at most three.
   [C1560](../claims/Yin_C_A1560_v1.md#decision-reviewed-four-powers) gives the sign on four alternating powers at rank one.
   [C1561 v2](../claims/Yin_C_A1561_v2.md#decision-reviewed-averaged-comparison) averages the first coefficient bound over the embeddings of a number field, accounting for the [cost of clearing shift denominators](../claims/Yin_C_A1561_v2.md#the-cost-of-the-shift-denominator).
   [C1562](../claims/Yin_C_A1562_v1.md#decision-reviewed-stabilized-comparison) uses unimodular column changes to retain that comparison on stabilized images.
   [C1563](../claims/Yin_C_A1563_v1.md#decision-reviewed-polynomial-images) clears fixed denominators for every iterate on a polynomial image.
   Together these give the sign for all scalar Gaussian integer polynomials in that multiplier by [C1564](../claims/Yin_C_A1564_v1.md#decision-reviewed-all-polynomials), including incomplete chains.
   [C1565](../claims/Yin_C_A1565_v1.md#decision-reviewed-power-masses) removes all polynomial roots using the growth of the positive logarithms of powers.
   [C1566](../claims/Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) pairs the two Smith changes on the nested images of the successive divisors.
   Under a uniform scalar bound the remaining conditions are integrality of eigenvalues and equality of power nullities at conjugates.
   [C1567](../claims/Yin_C_A1567_v1.md#decision-reviewed-two-by-two-tests) detects these by two by two polynomial matrices and gives exact infima at each polynomial rank.
   [C1568](../claims/Yin_C_A1568_v1.md#decision-reviewed-polynomial-matrices) proves the sign for every rectangular polynomial matrix in one ordered matrix through size three and for the sixteen translates through constant rank three.
   The argument leaves products of unrelated ordered matrices uncontrolled.
   In the higher rank tests, which configurations of dependent leading rows require these products even after changing the order of the quotient coordinates?

## Evidence Pointers

- Amortized pencil heights, row-sum-$\le 3$ invertible equivalence, and unrestricted / sparse-pencil refutations: [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) ([R721](../audits/reviews/Yin_R_A0721_v1.md#finding)), [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) ([R725](../audits/reviews/Yin_R_A0725_v1.md#finding)), [C774](../claims/Yin_C_A0774_v1.md#decision-reviewed-uniform-tests), [C781](../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse), [C782](../claims/Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss), [C785](../claims/Yin_C_A0785_v1.md#decision-reviewed-signed-recovery), [C786](../claims/Yin_C_A0786_v1.md#decision-reviewed-many-primes), [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) ([R739](../audits/reviews/Yin_R_A0739_v1.md#finding)), [C791](../claims/Yin_C_A0791_v1.md#decision-reviewed-cost) ([R743](../audits/reviews/Yin_R_A0743_v1.md#finding)), [C792](../claims/Yin_C_A0792_v1.md#decision-reviewed-label-cost) ([R744](../audits/reviews/Yin_R_A0744_v1.md#finding)), [C1108](../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence), [C1203](../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames), and [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths).
- Binary/word-distance coset losses, $\mathcal S_{\mathrm{fa}}(G)$ injective reductions, measured-cost bilateral-valuation duality, reversible single-column correlations, and tree-product displacements: [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), [C691](../claims/Yin_C_A0691_v1.md#statement), [C798](../claims/Yin_C_A0798_v1.md#decision-reviewed-binary-coset) ([R750](../audits/reviews/Yin_R_A0750_v1.md#finding)), [C803](../claims/Yin_C_A0803_v1.md#decision-reviewed-central-ranks), [C805](../claims/Yin_C_A0805_v1.md#decision-reviewed-distant-cosets), [C809](../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters), [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples), [C816](../claims/Yin_C_A0816_v1.md#decision-reviewed-finite-logarithmic-tests), [C823](../claims/Yin_C_A0823_v1.md#decision-reviewed-bounded-row), [C824](../claims/Yin_C_A0824_v1.md#decision-reviewed-graded-logarithm), [C825](../claims/Yin_C_A0825_v1.md#decision-reviewed-prescribed-denominator), [C846](../claims/Yin_C_A0846_v1.md#decision-reviewed-covariance), [C874 v2](../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures), [C1058](../claims/Yin_C_A1058_v1.md#decision-reviewed-relative-product), [C1201](../claims/Yin_C_A1201_v1.md#decision-reviewed-measured-cost)–[C1202](../claims/Yin_C_A1202_v1.md#decision-reviewed-energy-ratios), [C1289](../claims/Yin_C_A1289_v1.md#decision-reviewed-index-cost), [C1319](../claims/Yin_C_A1319_v1.md#decision-reviewed-reversible-orbit)–[C1323](../claims/Yin_C_A1323_v1.md#decision-reviewed-binomial-products), [C1342](../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums)–[C1351](../claims/Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements), and [L163](../ledger/Yin_L_A0163_v1.md#proposition-exact-finite-scale-identities).
