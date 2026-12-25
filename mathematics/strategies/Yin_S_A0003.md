---
author: Yin
---
# Integer-rank approximation by covered quotient groups

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Transfer integer kernel dimensions along specified marked-group approximations, separating existing convergence theorems from genuinely missing inputs. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Test rational kernel-projection membership via finite-model rank convergence in sofic and amenable marked limits (C144 and C156) and formal-evaluation locality (C810). |
| [Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#contract) | Compare single-group conjugacy-orbit rank tests on the universal finitely presented torsion-free group $U$ with marked-limit rank continuity and the separate computability criterion $\mathsf C$. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Link marked-space nullity jumps and tracial-tuple rank convergence to injective positive integral Gram determinants on $\mathcal S_{\mathrm{fa}}(G)$-subgroups. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Work with S49 on torsion-free A0006, concentrating on the smallest possible failures in C1311–C1312. For the second priority, A0004, test the fixed finitely presented group in C1396 and C1398. For the third, A0003, test the regularity of evaluation at a limit in C810 using the diagonal constraints of C1301–C1306. Retain the comparison with A0001 in C447. |

<a id="current-allocation"></a>
## Breakthrough Target and Mechanism

This main strategy transfers matrix-rank integrality and closure regularity along marked-group or tracial-tuple limits $G_i\rightarrow G$ and isolates the exact bridge between finitely presented strong Atiyah (`A0004`, $\mathsf A_{\mathrm{fp}}$) and general torsion-free strong Atiyah (`A0001`, $\mathsf A$).
By the rank-jump dichotomy [C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) ([Yin_T_A0004_v2](../tasks/Yin_T_A0004_v2.md#computability-and-the-separate-continuity-condition)), $\mathsf A\iff(\mathsf A_{\mathrm{fp}}\wedge\mathsf C)\iff(\mathsf A_{\mathrm{fp}}\wedge\mathsf R)$, where $\mathsf C$ is word-problem computability of integral Gram nullities and $\mathsf R$ is complete deletion (`A0003`); equivalently, evaluating the formal localization at $G$ on nearby tuples of Chiodo's universal group $U$ modulo rank-null families makes locality of all images equivalent to `A0001` and regularity at one marking equivalent to $D_G=R_G$ plus rank continuity there ([C810](../claims/Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit)).
Complex rank convergence reduces to integral matrices on bounded direct powers ([C449](../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit), [C458](../claims/Yin_C_A0458_v1.md#decision-reviewed-general-approximation), [C779](../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer)) or to linear-pencil determinant bounds $\mathcal P\ge -Ck$ at the limit ([C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits)).
Crucially, combining Sylvester-rank maximality across infinite-abelianization quotients ([C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison)) with stabilizer jump transfer ([C811](../claims/Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps)) and word-tuple compactness ([C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples), [C821 v2](../claims/Yin_C_A0821_v2.md#decision-reviewed-common-denominator), [C823](../claims/Yin_C_A0823_v1.md#decision-reviewed-bounded-row)) localizes any positive marked or tracial rank jump onto a single fixed word tuple generating a finitely generated subgroup with finite abelianization ($\mathcal S_{\mathrm{fa}}(G)$) on which an injective square matrix collapses to determinant zero ([C448](../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants), [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities)).

## Central Obstruction and Key Open Points

Without soficity or a uniform linear-pencil lower bound $\mathcal P\ge -Ck$—which fails globally not only for unrestricted integer coefficients on $U$ ([C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss)) but even on boundedly invertible row/column-sum-$\le 3$ monomial-determinant pencils with two fixed labels over $V_*$ ([C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths), refuting the general [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) bound)—weak moment convergence cannot prevent small positive singular values from collapsing into the limiting kernel, and `C447` does not prove marked rank continuity from $\mathsf A$ alone.
Finite-ball trace agreements can already replicate the half-trace $K_0$-obstruction of [C772](../claims/Yin_C_A0772_v1.md#decision-reviewed-dyadic-classes), while distant-coset rank approximations on the initial letters force jumps whenever $\delta_i$ stays positive or approximants have integer ranks ([C805](../claims/Yin_C_A0805_v1.md#decision-reviewed-distant-cosets), [C809](../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters)).
Further witness-independent single-measure, periodic-rotation, and sparse-pencil reformulations ([C781](../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse), [C784](../claims/Yin_C_A0784_v1.md#statement), [C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic)) repackage class-wide failure without crossing this singular-tail barrier and are therefore curtailed.

Under a uniform bound on [integrated distance to the integers](../claims/Yin_C_A1193_v1.md#decision-reviewed-ray-test) the surviving jump has a more specific form.
The [rank limit of regular expressions](../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) is then a valued division ring, trivial in value on the nonzero elements of the marked group algebra, with the actual division ring of the limit in its residue.
The [unit intervals of trace](../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) give all its nonzero singular scales in integral mean.
This use of near-zero tails does not assume that the limit has integral ranks.

[C1238](../claims/Yin_C_A1238_v1.md#decision-reviewed-coset-scales) compares mixed moments of the bounded graph observations at arbitrary moving scales when the left cosets of a subgroup are separated by Hilbert space displacements.
This includes the rank endpoint and gives a per-coset estimate on the jump.
For this comparison it is enough that each coset outside the subgroup escapes every uniform displacement bound from a fixed finite list in the subgroup.
The earlier [stabilizer transfer](../claims/Yin_C_A0811_v1.md#statement) does not require this hypothesis and only needs the endpoint.
Under bounded scalar dispersion [C1240](../claims/Yin_C_A1240_v1.md#statement) gives equality of the value groups for separated coamenable subgroups.
The [partial group diagonal](../claims/Yin_C_A1241_v1.md#statement) removes the separation condition for an upper bound when the quotient is cyclic.
If the scalar hypothesis holds on the marked sequence and its direct square, each absolute value in the ordered group of rates is bounded above by one arising on the direct square of the kernel.
Here the absolute value of a rate \(\gamma\) means \(\max(\gamma,-\gamma)\).
[C1277](../claims/Yin_C_A1277_v1.md#decision-reviewed-central-values) and [C1278](../claims/Yin_C_A1278_v1.md#decision-reviewed-orbit-field) treat a coamenable subgroup \(H\) commensurated by the group under test.
Assume bounded scalar dispersion at a jump and a common rank denominator on the approximants.
After discarding the rates bounded by those from \(H\), every remaining value is attained on a commutative field.
Its elements have finite conjugation orbit under \(H\) in the division ring of the displacement closure.
With real coefficients, ICC approximants and finite index of that closure in the full marked limit, no such value remains.
With bounded scalar dispersion on all finite powers, each absolute rate is bounded by one from a finite power of \(H\) without the ICC or finite-index assumptions.
A uniform bound on the integral of the tail would still require an estimate at the subgroups.

[C1239](../claims/Yin_C_A1239_v1.md#statement) gives a separate restriction at a loss of rank.
A minimum positive value on the radical gives a nonzero bimodule map from the first Tor group, and an explicit factor set tests extension to a derivation.
The example there has tracial leading coefficients but an idempotent radical and no such minimum.
The group case is subject to an additional restriction.
For an actual division closure, [C1430](../claims/Yin_C_A1430_v1.md#decision-reviewed-bar-heights) and [C1431](../claims/Yin_C_A1431_v1.md#decision-reviewed-positive-tor) trace every positive self-Tor group to finitely generated subgroups with finite abelianization.
For a locally indicable quotient each such Tor group is obtained from the corresponding Tor group of the kernel by faithfully flat scalar extension, with simultaneous conjugation on the bar complex, by [C1433](../claims/Yin_C_A1433_v1.md#decision-reviewed-diagonal-flatness) and [C1434](../claims/Yin_C_A1434_v1.md#decision-reviewed-normal-tor).
In particular when the kernel has vanishing first self-Tor the radical equals its square, so the least positive value above is impossible.
This does not decide whether the radical itself vanishes.
For arbitrary subgroups of a locally indicable group, [C1435](../claims/Yin_C_A1435_v1.md#decision-reviewed-pure-double-cosets) preserves independence on all double cosets after tensoring with any module for the diagonal action.
For a locally indicable quotient with finite rank denominator on the kernel, [C1436](../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) preserves that denominator exactly and transfers equality of the division and regular closures.
Its intermediate crossed product maps stably flatly to the regular closure.
[C1594](../claims/Yin_C_A1594_v1.md#decision-reviewed-least-cosets) gives a least supporting coset in each Hughes-free division ring on a locally indicable group, unchanged by a compatible coefficient extension.
[C1595](../claims/Yin_C_A1595_v1.md#decision-reviewed-semisimple-cosets) gives the double coset injection, higher Tor vanishing and arbitrary intersections on the semisimple blocks of C1436.
Under bounded scalar nilpotence [C1596](../claims/Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) proves intersection and injective multiplication with the affiliated algebra for every subgroup containing the kernel.
[C1598](../claims/Yin_C_A1598_v1.md#decision-reviewed-computable-least-cosets) computes a least quotient coset and an expression over its translate from finitely many kernel tests.
[C1442](../claims/Yin_C_A1442_v1.md#decision-reviewed-relative-flatness) extends derivations across this map and compares the two graph resolutions.
For quotients built from locally indicable and finite groups by extensions, graphs and directed unions, [C1443](../claims/Yin_C_A1443_v1.md#decision-reviewed-quotient-filtrations) obtains relative stable flatness, closure ascent and both directions of filtration agreement at a finite denominator on the total group.
In this hierarchy, [C1444](../claims/Yin_C_A1444_v1.md#decision-reviewed-local-denominators) obtains closure equality and stable flatness of the complex group algebra map when each finitely generated subgroup has a finite rank denominator.
[C1445](../claims/Yin_C_A1445_v1.md#decision-reviewed-finite-preimages) computes the denominator from the preimages of finite subgroups for the specified subclass, including extensions over torsion-free members with no new denominator.
For the remaining finite presentation problem, these bounds leave open whether the denominator can increase at all in a torsion-free finite extension of an integer-rank group.
Test whether self-Tor at all positive degrees detects a restriction on such a multiplication or whether a separate integrality argument is essential.
For a Kazhdan limit and discrete ranks at the approximants every unitary lift satisfying the group relations preserves the leading coefficients.
In this case a star section of the localization map onto the division closure precludes rank loss.

[C1280 (3)](../claims/Yin_C_A1280_v1.md#decision-reviewed-diagonal-relations) gives a different obstruction without a least positive order.
Test the relation both on the original sequence and on the subgroup generated by pairing its marks with those of the limit.
At each positive order with a nonzero class, the diagonal gives a new class after imposing the relations of at least that order on both separate coordinates.
Otherwise the paired subgroup would give the addition law of [C1279 (2)](../claims/Yin_C_A1279_v1.md#decision-reviewed-shared-quotient).
Repeating the diagonal would give all nonempty partial sums the same nonzero singular law, which is impossible by averaging complex phases.
If a least positive order exists on the square, the first self-Tor of the division closure of the square over the tensor product of the two single division closures must be nonzero.
[C1290](../claims/Yin_C_A1290_v1.md#decision-reviewed-coordinate-pairs) proves independence at each order for every pair of coordinates, even allowing other positions throughout the coefficients.
[C1291](../claims/Yin_C_A1291_v1.md#decision-reviewed-wreath-radical) tests all these relations at the wreath product of the limit with the integers.
Its localization radical cannot be finitely generated as a two-sided ideal.
Periodic assignments on the base would turn a finite generating list into a least order, at which the two positions can be chosen farther apart than the supports of the proposed generators.
[C1301](../claims/Yin_C_A1301_v1.md#decision-reviewed-all-diagonals) now gives \(2^n-1\) independent classes on \(n\) copies, one for each nonempty subset.
A diagonal on all selected blocks cannot be generated at its order by classes each missing some selected block, even with arbitrary two-sided coefficients and further positions.
On a direct sum of countably many copies no fixed number of positions suffices, even allowing all permutations.
The [simultaneous comparison of C1299](../claims/Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) places all the assignments in one tracial algebra while retaining the whole ultraproduct on unchanged positions.
The alternating difference of the proposed expansion would vanish.
[C1300](../claims/Yin_C_A1300_v1.md#decision-reviewed-subset-differences) excludes this for a common nonzero singular law using only its finite positive logarithmic moment.

[C1304](../claims/Yin_C_A1304_v1.md#decision-reviewed-tight-scale) removes the moment hypotheses from the higher diagonal obstruction.
For any scalar sequence tending to infinity, use the ideal of relations whose scaled evaluations have tight singular laws under all the assignments and quotient by those tending to zero in measure.
The whole diagonal still gives an injection modulo contributions missing a selected block, without assuming any ranks integral.
The proof conditions large projections on a common subalgebra using [C1302](../claims/Yin_C_A1302_v1.md#decision-reviewed-conditional-normalization).
[C1303](../claims/Yin_C_A1303_v1.md#decision-reviewed-diagonal-expectations) finds pairwise orthogonality over the standard diagonal in the successive free products.
At a division limit with rank loss, if no scale gives a nonzero class at one position, a single polynomial matrix on the approximant times the paired group has positive singular mass in arbitrarily many intervals tending to zero with diverging logarithmic gaps.
The lower mass bound depends on the interval.

[C1305](../claims/Yin_C_A1305_v1.md#decision-reviewed-free-contraction) contracts any proposed bimodule generation modulo the square of the radical through a finite series of free quotients.
The original relations in the contracted span are exactly the combinations of the specified base relations and their conjugates.
[C1306](../claims/Yin_C_A1306_v1.md#decision-reviewed-permutational-test) uses a fixed action with finitely many orbits on pairs, adjoining the acting group to a restricted sum of copies of \(G\times G\).
Under the scalar and rank hypotheses above, a loss of rank forces a radical which is not finitely generated at the resulting group, finitely presented if \(G\) is.
One site for each test suffices to realize the separate and paired markings all in a single sequence.
With just division at the limiting finite powers, finite generation would force the separated singular intervals of C1304 at some fixed finite product.

For a finite number of terms separating off one coordinate, the [array projection of C1308](../claims/Yin_C_A1308_v1.md#decision-reviewed-slice-tails) eliminates all terms at once, including unbounded factors.
The singular mass lost by projecting a diagonal on this array is controlled by the original tail itself times the relative trace cost in a single coordinate.
This gives a logarithmic comparison with coefficient one up to an integral of a higher power of the tail.
[C1309 v2](../claims/Yin_C_A1309_v2.md#decision-reviewed-diagonal-stability) also controls the case of a moving positive quantile for the generalized inverse of a fixed matrix, using its equation to exclude concentration on finitely many Fourier labels.
The weighted estimate (6) repairs the [rate gap in the first version](../audits/reviews/Yin_R_A1260_v1.md#finding).
For a varying finite span on one coordinate, [C1307](../claims/Yin_C_A1307_v1.md#decision-reviewed-uniform-basis) gives a bounded basis with uniform lower Gram bound after one right multiplication of arbitrarily small prescribed trace loss.
Low support directions may disappear in this normalization.

[C1310 v2](../claims/Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) treats cancellation among terms in subalgebras pairwise orthogonal off a common part.
One can subtract corrections in the common algebra summing to zero, with the same choices controlling all logarithmic truncations.
The variational argument minimizes over both translations in the common algebra and a shared right multiplier.
For the uniform bound on powers of the positive logarithm under rescaling of the traces, the extra control in v2 is needed in view of the [two-projection obstruction](../audits/reviews/Yin_R_A1262_v1.md#obstruction-for-varying-total-trace).
The homogeneous truncated estimates apply with arbitrary finite traces.

For either an individual failure or a failure of uniform bounds, [C1311](../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) takes a minimal matrix by the sum of excess degrees over rows and columns, breaking ties by the number of terms.
Any genuine splitting of a row by cosets lowers this pair.
Every column of the inverse on the supports must retain the loss after arbitrary subtraction on one left coset per entry of a common subgroup, unless all cosets contain the whole normalized group.
[C1312](../claims/Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) compares the singular tails themselves up to bounded absolute error in integral.
Under integral ranks, shorter nonzero row tests recover the entire tail and have inverses of bounded positive logarithmic integral.
The resulting independence excludes a fixed rational relation among the terms of a row evaluated on the corresponding inverse column, eventually for each relation along a sequence.

[C1208](../claims/Yin_C_A1208_v1.md#decision-reviewed-lamp-approximation) establishes rank stabilization and uniform logarithmic integrability for arbitrary fixed complex matrices when a line of free abelian lamps is made periodic while retaining the infinite cyclic shift.
The essential comparison is the [closing estimate for matrix products with overlapping inputs](../claims/Yin_C_A1207_v1.md#decision-reviewed-cyclic-products).
The estimate compares the modulus of eigenvalues on a circle to singular values on the line.
[C1211](../claims/Yin_C_A1211_v1.md#decision-reviewed-abelian-kernels) gives an obstruction for two successive shifts when a coefficient group admits a projection of intermediate trace in its rational regular closure.
If complex strong Atiyah fails on torsion-free sofic groups, some two-generator group in the same class has a descending chain of normal subgroups inside a free abelian subgroup with trivial intersection, torsion-free sofic quotients and an exact logarithmic loss on an injective positive integral matrix.
This implication uses no approximation by finite quotient groups.
The unconditional construction uses torsion.
To obtain a positive rank result this way one must control small singular values uniformly for those two shifts.
The single shift result above only covers free abelian lamps.
For those lamps with a fixed free abelian factor, [C1215](../claims/Yin_C_A1215_v1.md#decision-reviewed-lamp-rates) gives a uniform \(C/(1+t)^2\) bound on the mass of \((0,e^{-t}]\) and a determinant error of order at most \(n^{-1/2}\).
Both orders are attained by scalar two-term expressions in [C1216](../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds).
For those expressions without the fixed factor, zero drift and positive long-run variance give the inverse square tail, while the other cases give exponential decay.
Fixed commuting coordinates suffice to realize every rational critical logarithmic moment at least two.
Test which of the estimates survive when a single free abelian lamp is replaced by a group admitting small singular values with an inverse square logarithmic tail.

## Next Discriminating Step and Decision Conditions

[C1359 v2](../claims/Yin_C_A1359_v2.md#consequences) keeps the rank-jump alternative of C447 on quotients of one torsion-free finitely presented group with property (FA), preserving word problem degree \(0'\) in the obstruction to detection.
Passing to these quotients prevents approximation by the [specified target class](../claims/Yin_C_A1359_v2.md#target-groups).
[C1396](../claims/Yin_C_A1396_v1.md#statement) shows that failure on a finite presentation gives an injective integral Gram matrix with divergent logarithmic integral already on the universal finitely presented torsion-free group.
[C1398](../claims/Yin_C_A1398_v1.md#statement) tests marked rank continuity for all complex matrices by one spectral quantile on injective integral Gram matrices of identity augmentation in that same group.
Any jump permits the proportion near zero to approach one across the family of tests.
With the [individual logarithmic moment condition](../claims/Yin_C_A1398_v1.md#consequences-for-integrality) at an exponent strictly between \(1-10^{-9}\) and one, the quantile bound would imply A0001.
[C1414](../claims/Yin_C_A1414_v1.md#tests-for-torsion-free-groups) gives both tests in terms of randomly ordered columns.
Under independent uniform priorities [C1630](../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) identifies rank with the expected number of root columns outside the closed span of their predecessors.
Whenever a column lies in the span closure it admits an exact square summable relation using just those predecessors, almost surely.
Can the probabilities of such relations be bounded through the dimensions on finite sets of earlier columns?
[C1632](../claims/Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) restricts both the inputs and outputs to random sets of trace dimension equal to the rank.
The restricted operator is injective with dense range.
The [graph selections of C1633](../claims/Yin_C_A1633_v1.md#decision-reviewed-variational-minors) realize all smaller dimensions with marginals defined by regularized support projections.
[C1642](../claims/Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) realizes all these choices by increasing selections.
At finite parameter [C1643](../claims/Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values) controls the trace of the inverse on the selected domain.
The [conditional Gram matrix of C1644](../claims/Yin_C_A1644_v1.md#conditional-law) tests whether adding omitted sites gives an actual square summable relation.
For integral matrices [C1655](../claims/Yin_C_A1655_v1.md#decision-reviewed-percolation-bound) identifies existence of an invariant independent sample of positive probability inside the selection with absence of finite column relations.
The row of two free differences meets that test while its Hilbert kernel has trace one.
Thus even quantitative control of inverse moments on small independent samples leaves open the transition to the full input.
For a scalar projection [C1657](../claims/Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) bounds the expected dimension lost to dependencies, with equality at interior probabilities only for parallel classes on finite cosets.
[C1661](../claims/Yin_C_A1661_v1.md#decision-reviewed-cubic-nullity) removes the quadratic contribution on a torsion-free group with a uniform cubic remainder at fixed trace.
The left and right derivatives of this dimension distinguish square summable relations from membership in the closed span by [C1659 (1)](../claims/Yin_C_A1659_v1.md#both-derivatives).
Its [exact formula for two factors](../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) reduces the entire nullity function of their positive sum to a maximum involving the two individual functions.
On the integers [C1665](../claims/Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) gives a single jump at the trace for any nontrivial scalar projection.
[C1666](../claims/Yin_C_A1666_v1.md#decision-reviewed-entire-rank) counts the trace rank lost by an analytic family at every integer.
[C1667](../claims/Yin_C_A1667_v1.md#decision-reviewed-transverse-images) identifies its generic Bernoulli image by controlling the rank change on finitely many layers.
These arguments yield [the maximum possible sampled rank on all countable torsion-free abelian groups](../claims/Yin_C_A1668_v1.md#decision-reviewed-abelian-sampling).
For the corresponding conclusion on a general torsion-free group, a finite column relation annihilating the projection is already an obstruction at every positive retention probability.
For positive sums on free products of countable torsion-free abelian groups [C1669](../claims/Yin_C_A1669_v1.md#decision-reviewed-abelian-free-sums) gives the maximum sampled rank for every probability, even with countably many summands.
At total support trace below one, the critical restriction is injective with infinite inverse diagonal almost surely on every retained site.
More generally [C1676](../claims/Yin_C_A1676_v1.md#decision-reviewed-common-scale) shows that the absence of an interior maximizer in either of the two nullity formulas at the sum of the support traces forces tightness of the logarithms of both branch weights about a common median.
Determine what the maximum sampled rank test for arbitrary scalar projections would imply for zero divisors and matrices of fractional rank.
If every selected component is finite, [C1645](../claims/Yin_C_A1645_v1.md#decision-reviewed-graph-cuts) now gives finite relations for all omissions and finite preimages of finitely supported vectors in the closed range.
A uniform component bound gives a group-ring inner inverse and puts the orthogonal kernel projection in the division closure.
When the range is dense, solving for the root coordinates already gives a group-ring right inverse without the uniform bound.
On any torsion-free group [C1646](../claims/Yin_C_A1646_v1.md#decision-reviewed-entropy-gap) gives a positive entropy gap at fractional rank depending only on the distance to the integers.
For integral matrices with finite local models [C1648 (4)](../claims/Yin_C_A1648_v1.md#arithmetic-at-the-endpoint) transfers this gap to the logarithm in addition to the contribution of the common divisor of maximal minors.
These bounds alone allow nonintegral rank at positive logarithm.
Test whether a rank failure can be realized by a matrix on which the entropy term would exhaust the logarithm.

[C1461](../claims/Yin_C_A1461_v1.md#decision-reviewed-deletion-moments) bounds the truncated logarithmic moment using one linear equation per degree on distributions of local column sets, without consistency with any global order.
A fixed positive lower bound on the distance to the chosen columns at every depth suffices for the ordinary logarithmic bound on an injective input.
Its failure in this test alone does not force spectral loss.
For A0004 a sufficiently small fixed positive exponent in its weighted estimate suffices on the single finitely presented group.
The additional uniform test for A0001 may erase a fixed positive fraction of the columns independently.

Translated intersections supply a test for scalar zero divisors without an order on the group.
[C1569](../claims/Yin_C_A1569_v1.md#decision-reviewed-common-coordinates) balances scalar coordinates over a finite tracial algebra when their restriction ranks are integers.
[C1570](../claims/Yin_C_A1570_v1.md#decision-reviewed-block-balancing) gives the condition for whole blocks by injectivity of one free unitary pencil at rational weights, even when its logarithm is infinite in absolute value.
Consequently [C1571](../claims/Yin_C_A1571_v1.md#decision-reviewed-translated-intersections) bounds the sum of the dimensions of \(X\cap Yg\) over all right shifts by \(\dim X\dim Y\) if every nonzero column in an intersection has rank one.
Violation for complex group algebra spaces would give a scalar of rank strictly between zero and one.
The weighted form with actual lower ranks holds unconditionally and permits modules over discrete-rank coefficients under the stated normalization and orthogonality hypotheses.
Test this bound for families of translated relations in a smallest matrix of noninteger rank, where a single dependence among translates of an affiliated column may already force nonintegrality.

On right-orderable groups [C1420](../claims/Yin_C_A1420_v1.md#statement) gives integral ranks and rational kernel projections for arbitrary complex coefficients when deleting a row and a column leaves blocks over abelian subgroups after translations and permutations.
The finite tests there give local constancy in the marked group without requiring an order as input.
[C1422](../claims/Yin_C_A1422_v1.md#statement) extends the rank and projection assertions to amenable blocks and permits arbitrary marked approximants with error \(o(1/\log R)\) at word agreement through length \(R\).
The [finite factorization](../claims/Yin_C_A1422_v1.md#rank-error-from-the-scalar-inverse-rules) bounds the upward error by kernel dimensions of finitely many scalar denominators on the approximants.
The marking of the limit supplies both the factorization and logarithmic integrability of its pivots.
By [C1424](../claims/Yin_C_A1424_v1.md#decision-reviewed-two-columns), a two by two matrix of noninteger rank over a right-orderable group would need nonamenable intersections in all four row and column tests.
[C1427](../claims/Yin_C_A1427_v1.md#decision-reviewed-quotient-matrices) imposes this restriction even in a right-orderable quotient with division closure a division ring on the kernel.
[C1428](../claims/Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) needs only finitely many kernel rank tests when the required intersections have bounded derived length.
[C1429](../claims/Yin_C_A1429_v1.md#decision-reviewed-corank-one) bounds the entire rank error on any second tuple by rank excesses on kernel matrices of corank one and nullities on full squares over the group.
For ordered cosets of a possibly nonnormal subgroup, [C1446](../claims/Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) needs division only on that subgroup when the common reachable positions force termination.
[C1448](../claims/Yin_C_A1448_v1.md#decision-reviewed-single-window) tests each comparison of two columns by scalar ranks and one square rank on the subgroup, with one additional row per earlier subtraction.
Thus a fixed bound on the number of common positions gives a fixed size of the necessary tests.
[C1450](../claims/Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) gives the rank and projection conclusions even with infinitely many cancellations on the specified cosets of subgroups with a two-sided order.
[C1451](../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) and [C1452](../claims/Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) extend this support test to Conradian restrictions and give the zero or bijective alternative on series under the indicated conjugate conditions.
[C1453](../claims/Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) uses first self-Tor vanishing to lift a Hughes-free division ring from a residue field, with rank in that field bounded by the lifted rank.
For ordered entries [C1454](../claims/Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) controls all lengths of subgroup relations at finite precision by a single scalar matrix.
[C1455](../claims/Yin_C_A1455_v1.md#decision-reviewed-uniform-valuations) bounds the total modular rank loss with all higher exponents and the denominators of the inverse on its support, at primes with the indicated residue division rings.
[C1456](../claims/Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) makes the existence assumption closed under marked limits for locally indicable groups and fields varying together.
On this class rank and rational identity tests use just finitely many group relations and scalar polynomial tests.
[C1457](../claims/Yin_C_A1457_v1.md#decision-reviewed-mixed-borders) obtains this finite rank determination for mixed borders on right-ordered groups under the stated overlap condition, with the Moore–Penrose inverse and projections in the actual division closure.
[C1458](../claims/Yin_C_A1458_v1.md#decision-reviewed-series-independence) preserves subgroup independence when the coefficients are allowed to be arbitrary ordered series on the subgroup.
[C1459](../claims/Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) and [C1460](../claims/Yin_C_A1460_v1.md#decision-reviewed-reachable-bounds) then allow a pair of conjugate subgroups with arbitrary intersection in the two-row rank, projection and finite test conclusions.

[C1463](../claims/Yin_C_A1463_v1.md#decision-reviewed-bounded-replacements) preserves any finite list of linear identities on bounded ordered series by rational expressions when the stabilizers of nonempty proper cuts have right Ore group algebras.
With cofinal order-preserving left translations, [C1464](../claims/Yin_C_A1464_v1.md#decision-reviewed-division-at-cuts) constructs a division ring on all series and gives a lower bound for regular rank by rank over this division ring.
[C1465](../claims/Yin_C_A1465_v1.md#decision-reviewed-valuation-at-cuts) lifts this construction from a residue field at the cost of allowing a larger residue division ring.
[C1466](../claims/Yin_C_A1466_v1.md#decision-reviewed-subgroup-ranks) shows that the lower rank is maximal on a class containing the amenable and locally indicable groups and closed under extensions.
There every rational zero transfers and the actual division and star-regular closures coincide, also for the full lift of the perfect triangle group.
[C1467](../claims/Yin_C_A1467_v1.md#decision-reviewed-normal-coset-uniqueness) uses only independence for normal subgroups inside subgroups to prove uniqueness of a generated division ring and vanishing of every positive self-Tor group on that class.
[C1468](../claims/Yin_C_A1468_v1.md#decision-reviewed-two-degree-lift) uses the first two degrees to lift such a residue division ring through any discrete valuation ring, without ordering the group.
[C1469](../claims/Yin_C_A1469_v1.md#decision-reviewed-twisted-cut-comparison) passes rank integrality and closure equality through an ordered quotient in this class when the kernel has integral ranks and the stated cut and recurrence conditions hold.
[C1470](../claims/Yin_C_A1470_v1.md#decision-reviewed-affiliated-recognition) identifies the actual rank from strong Hughes freeness on the whole class without an order, including for the minimal corners of C1436.
[C1471 v2](../claims/Yin_C_A1471_v2.md#decision-reviewed-projected-comparison) preserves any finite kernel rank denominator in the ordered case with amenable cut stabilizers.
[C1472](../claims/Yin_C_A1472_v1.md#decision-reviewed-labeled-localization) generates the localization at the matrices nonsingular in the series division ring by tests of labeled polynomial matrices.
[C1473](../claims/Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) gives an arbitrarily fine one-sided approximation to the analytic rank on a neighborhood of a compact family of such marked quotients using only finitely many kernel rank tests.
[C1474](../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) gives a Sylvester rank by evaluating the regularized logarithm along increasing scales.
It has the same two compression bounds as the ordinary rank.
[C1475](../claims/Yin_C_A1475_v1.md#decision-reviewed-approximate-kernel-ranks) uses the two ranks to give finite tests for distance to a rank grid on every locally indicable extension.
A prescribed accuracy in the extension requires only sufficiently accurate agreement with the grid on the used kernel matrices.
For a free quotient with bounded word lengths in a free basis, [C1577](../claims/Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) gets exact agreement on a chosen matrix from exact agreement on a finite list in the kernel.
The nullity is a maximum of integer affine functions of finitely many kernel ranks, even under the weaker gaps on designated rank differences in (2).
The [leading coefficient induction of C1578](../claims/Yin_C_A1578_v1.md#decision-reviewed-moving-leading-terms) handles directions moving at several different scales.
By [C1579](../claims/Yin_C_A1579_v1.md#decision-reviewed-upper-bound-transfer), exact zero on successful rational expressions suffices for exact agreement, including the existence of the other inverses.
For [the hierarchy of C1580](../claims/Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) the requisite zeros follow by factoring the bordered matrices over graphs of division rings.
[C1581](../claims/Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) gives finite rules for the leading coefficients and a uniqueness criterion for the division rings.
This yields [exact rank formulas in C1582](../claims/Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) in a neighborhood of each compact part of this hierarchy.
There is no bound on word length in an auxiliary free basis.
[C1583](../claims/Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) restricts the relative inverses in the chosen formulas to the kernel and removes all of them at gaps greater than one half.
[C1584](../claims/Yin_C_A1584_v1.md#decision-reviewed-residual-series) covers arbitrary products of free groups and bounded series of residually acting factors.
The [circle calculation of C1585](../claims/Yin_C_A1585_v1.md#decision-reviewed-circle-defects) allows input ranks to have small defects, and [C1586](../claims/Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) supplies those calculations from the ordered leading terms.
By [C1587](../claims/Yin_C_A1587_v1.md#decision-reviewed-linear-loss) the rank formula here has error at most a fixed multiple of the error on the kernel differences.
For arbitrary locally indicable limiting quotients [C1588](../claims/Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) gives an additional error controlled by a single rank increment on the whole group.
This increment can be made arbitrarily small with a longer list of kernel tests.
Can exact gaps on a fixed finite list already force it to vanish?
In the rank closure [C1589](../claims/Yin_C_A1589_v1.md#decision-reviewed-projection-traces) gives equality of the sets of projection traces in each size with those in the kernel, even without any gaps.
[C1590](../claims/Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) gives the finite comparisons on an arbitrary central algebra in the kernel.
Under bounded scalar nilpotence [C1591](../claims/Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) computes the central rank and a conjugate projection over a subgroup of finite abelianization generated in a computably bounded ball.
For arbitrary groups [C1593](../claims/Yin_C_A1593_v1.md#decision-reviewed-one-row-radius) uses a positive lower bound for the nonzero increments on a fixed list of one-row tests to choose the radius for exact grid transfer.
Can the remaining small positive increments be detected on uniformly short tuples with finite abelianization?

For A0004 [C1603](../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) reduces the obstruction to one moving entry on a fixed finitely presented torsion-free group.
Failure gives nullities \(\theta^{n+1}\) on replacing that entry by a signed \(n\)-th power of a fixed shift.
Only equalities among the first three values are needed in the opposite direction.
The obstruction is simultaneous agreement of a single rational contraction with several powers on nonzero subspaces, even though changing the phase removes every agreement.
[C1611](../claims/Yin_C_A1611_v1.md#decision-reviewed-atomless-replacement) rules out rational recovery of the coincidence projections from the contraction and shift alone after making the lamp support infinite while preserving the endpoint atoms.
For amenable shifts rational identities survive replacement of the lamp by an atomless one, including identities using adjoints.
[C1610](../claims/Yin_C_A1610_v1.md#decision-reviewed-independent-lamps) recovers the individual range projections using free shifts when the ranks of independent lamps add to one.
All translated kernel projections of the lamps can still commute.
Can one force this exact sum using further group letters in the presence of a noncomputable fractional nullity?

With one column and row for each of several rational functions of a torus lamp, [C1626](../claims/Yin_C_A1626_v1.md#decision-reviewed-rational-lamps) proves that the universal rank test is already equivalent to bounded logarithmic differences after clearing the denominators.
For homogeneous terms [C1627](../claims/Yin_C_A1627_v1.md#decision-reviewed-exposed-border) needs just finitely many integer ranks and a unique extremal sum of degrees to recover the exact rank.
Can the integer rank tests be reduced further when the only repeated degrees occur inside one block of [C1629](../claims/Yin_C_A1629_v1.md#decision-reviewed-successive-supports)?

[C1604](../claims/Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) separates the gap for total nullity, equivalent to A0004, from the gap for a coordinate on kernels of dimension one with an injective square complement, equivalent to marked rank continuity.
The latter test only needs operator norm and a pair of conjugates of one large spectral projection.
Both gaps follow from the gap on all individual coordinate traces and together imply A0003.
By [C1608](../claims/Yin_C_A1608_v1.md#decision-reviewed-free-coordinate), finiteness of the negative logarithmic integral for each injective difference of a coordinate and its free conjugate detects A0004 on the same fixed group.
Uniformity in the input size and coefficient sum detects marked rank continuity as well.
The [two integral columns in C1759](../claims/Yin_C_A1759_v1.md#decision-reviewed-two-columns) give the tests directly on Gram matrices of identity augmentation.
By [C1760](../claims/Yin_C_A1760_v1.md#decision-reviewed-gap-equivalence) a gap at zero on injective tests with a fixed cyclic weight is equivalent to A0004 on the universal group.
A uniform gap at bounded complexity of the first input also detects marked continuity, hence implies A0003.
[C1852](../claims/Yin_C_A1852_v1.md#decision-reviewed-transient-coefficients) separates the two questions on injective matrices of known determinant on one finitely presented torsion-free group.
Individual inverse square coefficients are integral exactly under A0004.
Given this integrality, complete deletion in A0003 is equivalent to uniform decay after a cutoff on the coefficient at one earlier depth.
If deletion fails under this hypothesis, one triple attains the full cutoff in the successive limits for every cutoff in \((0,1)\).
For a square pencil \(I-X\), [C1863](../claims/Yin_C_A1863_v1.md#decision-reviewed-averaged-powers) gives injectivity if the powers of \(X\) have polynomially bounded square norms and the trace series has growth strictly below a simple pole.
This criterion applies without a bound on the operator norms of the powers.
For rank tests on freely extended equations, [C1613](../claims/Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) and [C1615](../claims/Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) give finite-dimensional subspace maxima with an error of power order at positive thresholds.
[C1751](../claims/Yin_C_A1751_v1.md#decision-reviewed-free-products) permits rank changes on the trial subspaces and preserves a common denominator over a finite-dimensional base when its minimal traces have that denominator.
[C1754](../claims/Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) gives finite tests for scalar division formulas even with nested relative inverses in iterated free and central products.
Only finitely many short relations in the specified torsion-free abelian markings are needed, but the word pattern of the remaining factors is fixed.
[C1812](../claims/Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) gives an explicit length for all graphs of torsion-free virtually abelian groups of bounded index and generator count, even with a torsion-free elementary amenable group permuting the copies.
The length for rank equality is linear in the letter count with each enclosing relative inverse charging a factor of three.
The estimate uses integrality on these groups and leaves open the case of arbitrary torsion-free presentations.
For torsion-free groups and nonzero coefficients of modulus at least one after collection, [C1762](../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) gives integer ranks at regular norm at most \(3/\sqrt2\) by reducing each translated block to cyclic labels.
At any strictly larger fixed cap on the full norm, [C1764](../claims/Yin_C_A1764_v1.md#decision-reviewed-full-norm-tests) still tests all of A0004 on square matrices with only positive group labels.
At square size \(N\) and nonnegative coefficients, the [first interval in C1771](../claims/Yin_C_A1771_v1.md#decision-reviewed-first-exponents) identifies rank integrality at norm excess at most \(2^{-\alpha N}\) with injectivity of signed scalar trinomials when \(1/6<\alpha\le1/3\).
By [C9 v9](../claims/Yin_C_A0009_v9.md#decision-reviewed-one-fifth), any nonintegral nullity there has fractional part below \(1/5\).
When the scalar obstruction is \(1+a\pm b\) with \(a^3=b^2\), [C1860](../claims/Yin_C_A1860_v1.md#decision-reviewed-common-power-mass) lowers the possible fractional nullity to less than \(253/10000\).
This uses conditional orthogonality in the unknown quotient and needs no rank assumption on that quotient.
For real coefficients in the strict triangle, [C1862](../claims/Yin_C_A1862_v1.md#decision-reviewed-coefficient-regions) excludes a kernel in explicit regions for both common-power markings, even with no quotient assumption.
For two signed permutation steps with Haar laws, the [inverse difference formula of C1873](../claims/Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) gives the kernel projection in the division closure and counts its trace by cycles on torsion-free groups.
[C1874](../claims/Yin_C_A1874_v1.md#decision-reviewed-integral-coefficients) detects the resulting integral polynomials by finitely many group equalities and obtains the same kernel conclusion without a grading.
For \(I-P-Q+Q^2\) with \(P^2=Q^3=0\), [C1875](../claims/Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) even gives the kernel projection over the rational group ring.
Changing the last coefficient by an arbitrarily small nonzero scalar recovers the full rank and projection questions by [C1876](../claims/Yin_C_A1876_v1.md#decision-reviewed-polynomial-splitting), allowing complex weights for A0003.
[C1877](../claims/Yin_C_A1877_v1.md#decision-reviewed-two-regularizations) tests the two questions by a logarithmic slope and the strong limit of regularized inverses, respectively.
[C1879](../claims/Yin_C_A1879_v1.md#decision-reviewed-sharp-geometric) extends the geometric case to arbitrary path lengths, giving the kernel projection in the division closure and the nullity by cycles.
[C1880](../claims/Yin_C_A1880_v1.md#decision-reviewed-path-coefficients) recovers both full tests at every other choice of higher coefficients.
[C1882](../claims/Yin_C_A1882_v1.md#decision-reviewed-incidence-quotients) also obtains the projection and nullity for quotients of signed incidence matrices with the stated row bounds.
At regular spectral radius at most one for a nonnegative majorant, [C1884](../claims/Yin_C_A1884_v1.md#decision-reviewed-critical-walks) proves integral nullity and both projection assertions if no two distinct singular components are joined by a directed path.
Within the same radius bound two levels of singular components already contain the general rank and projection questions.
[C1887](../claims/Yin_C_A1887_v1.md#decision-reviewed-return-growth) obtains the same projection statements on arbitrary groups under the radius and path conditions, with trace denominators from the finite component stabilizers in the lift.
[The possible rates in C1770](../claims/Yin_C_A1770_v1.md#decision-reviewed-discrete-rates) are determined by the least number of branches carrying a fractional rank in a signed graph.
For signed inputs [C1775](../claims/Yin_C_A1775_v1.md#decision-reviewed-two-returns) gives a lower bound of order \(2^{-N/2}\) for the norm excess needed by a noncyclic closed walk group.
At excess \(2^{-\alpha N}\) for \(\alpha>1/3\), [C1777](../claims/Yin_C_A1777_v1.md#decision-reviewed-two-ratios) locates every fractional rank in a scalar with four nonzero terms and coefficient ratio \(-1\) or \(2\).
In the interval \(1/3<\alpha<1/2\) the converse holds for the two tables scaled by coprime pairs of signed powers of two and three by [C1784](../claims/Yin_C_A1784_v1.md#decision-reviewed-first-signed).
Thus even with the finitely presented restriction, failure of rank integrality in this interval is equivalent to failure of scalar injectivity on those tables over the same family.
By [C1788](../claims/Yin_C_A1788_v1.md#decision-reviewed-inverse-pairs), if the two labels generate a subgroup with infinite metabelianization then the scalar nullity is strictly below \(1/6\).
Any remaining kernel there requires one of four cyclic markings and a kernel on two inverse pairs over an index-two kernel after normalization.
Can one bound these deficits away from the half-atom obstruction in C1608 using the original integral rows?
[C1697](../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) locates the possible fractional rank in a single coordinate of a surjective system with nullity one.
By [C1700](../claims/Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) the same test for A0004 applies to integral systems with nearly orthogonal rows on the fixed group.
For marked continuity [C1702](../claims/Yin_C_A1702_v1.md#decision-reviewed-quantile-separation) gives the threshold of one unit of spectral mass on two coordinates of such a system, with nullity two.
[C1698](../claims/Yin_C_A1698_v1.md#decision-reviewed-single-inverse) represents every matrix over the regular closure after a free extension using bounded rational coefficients and one possibly unbounded inverse of such a coordinate.
By [C1705](../claims/Yin_C_A1705_v1.md#decision-reviewed-factor-expectation), free factor expectation preserves the coefficients formed with bounded inverses.
The whole expression descends whenever the realizing inverse has dense domain on the original subgroup space.
By [C1703](../claims/Yin_C_A1703_v1.md#decision-reviewed-factor-domain) every failure of density costs at least one unit of dimension.
Can that defect be removed for an output affiliated with the original factor, starting with the case of one additional free cyclic factor?

For a pencil with finitely many nonperiodic coefficient orbits [C1717](../claims/Yin_C_A1717_v1.md#decision-reviewed-crossing-pencil) transfers membership of the Moore–Penrose inverse in the division closure exactly to an affine matrix with one label per orbit.
[C1718](../claims/Yin_C_A1718_v1.md#decision-reviewed-one-orbit) gives integer rank and membership for at most one orbit on every torsion-free group.
At two orbits [C1720](../claims/Yin_C_A1720_v1.md#decision-reviewed-two-orbits) recovers the full A0004 rank test on the [two-generator groups of C1719](../claims/Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) with \(g^3 h^3=e\) and opposite nonzero shift exponents.
For A0003 one must still justify any descent from the division closure of such an overgroup to that of the embedded group.
Under semisimplicity at one on the periodic coefficient words, [C1721](../claims/Yin_C_A1721_v1.md#decision-reviewed-periodic-semisimplicity) also gives the Moore–Penrose conclusion at two orbits.
For partial permutation matrices with complex weights [C1722](../claims/Yin_C_A1722_v1.md#decision-reviewed-three-orbits) locates the full A0004 test at three orbits even with \(P^2=Q^3=0\).

For a finite presentation [C1618](../claims/Yin_C_A1618_v1.md#decision-reviewed-compressed-derivatives) bounds the error in the relation Jacobian equations between small singular spaces without controlling any partial inverse.
For a scalar relation on \(d+1\) elements of smallest support with kernel trace \(p>0\), [C1619](../claims/Yin_C_A1619_v1.md#decision-reviewed-betti-mass) forces \(\beta_1^{(2)}<d(1-p)-1\) on the subgroup generated by the differences in the torsion-free case.
The extra term in that inequality measures how translates leave a finite-dimensional complex span.
Can the same strictness be proved for minimal nonintegral matrix kernels using a finite span of rows and their translates?

[C1480](../claims/Yin_C_A1480_v1.md#decision-reviewed-cyclic-sections) identifies the interval convergence assertion for all finite presentations that would imply A0004 via C1396.
[C1482](../claims/Yin_C_A1482_v1.md#decision-reviewed-path-tests) tests the ranks in A0004 and the uniform logarithmic assertion for torsion-free groups on the same sequence of sections of gapped matrices.
The first test uses the exact zero modes.
The second test counts only the positive singular values below a constant times the reciprocal path length.
Can one separate these two parts uniformly using the two equations at the ends of the path?

[C1483](../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) realizes the exact nullity of an integral square matrix as the nullity of a cubic biadjacency.
[C1486](../claims/Yin_C_A1486_v1.md#decision-reviewed-seven-diagonals) works on the original group with phases arbitrarily close to one.
Every element of the regular closure is a quotient of linear combinations of seven vertex diagonal entries of the same zero spectral projection.
Each of those positive entries can be arbitrarily close in relative norm to the same small scalar.
For A0003 it suffices to test a single diagonal with these restrictions.
The denominator in the quotient can have unbounded inverse, so control of the seven individual norms cannot by itself justify division.
Can the single diagonal be recovered by rational operations using its equations on the finite graph before taking the zero spectral projection?

[C1487](../claims/Yin_C_A1487_v1.md#decision-reviewed-ordinary-columns) computes the exact nullity after eliminating any number of ordinary columns.
[C1488](../claims/Yin_C_A1488_v1.md#decision-reviewed-fixed-inverse) keeps all the relevant entries of the ordinary inverse fixed while the girth tends to infinity and the ordinary normalized logarithm tends to the cubic tree value.
Failure of A0004 would give constant nullities dense in the nonnegative reals across such sequences on one finitely presented torsion-free group.
[C1489](../claims/Yin_C_A1489_v1.md#decision-reviewed-inverse-realization) realizes every rational array whose column triples sum to the corresponding coordinate vectors.
Thus no additional restriction on this array follows from requiring a simple cubic base of large girth.
For one column [C1495](../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) excludes a kernel whenever the three surviving labels after right translation generate a torsion-free group with infinite metabelianization.
The two-label case follows from the [binomial computation](../claims/Yin_C_A1491_v2.md#extreme-products).
[C1497](../claims/Yin_C_A1497_v1.md#decision-reviewed-dihedral-covers) and [C1498](../claims/Yin_C_A1498_v1.md#decision-reviewed-planar-images) extend this exclusion to infinite planar isometry images.
The highest-level argument in C1498 also rules out algebraic annihilators of a three-term element over any division ring in a crossed product under this hypothesis.
With a normal subgroup and three occupied cosets in a quotient of this kind, [C1500](../claims/Yin_C_A1500_v1.md#decision-reviewed-three-cosets) forces a fractional kernel already on a scalar or a four by four matrix over the subgroup if the original scalar has a nonzero kernel.
[C1501](../claims/Yin_C_A1501_v1.md#decision-reviewed-small-covers) covers every nonzero real character on a subgroup of index at most four, with just four possible lines at index five after normalization.
On those lines [C1502](../claims/Yin_C_A1502_v1.md#decision-reviewed-three-paths) multiplies any positive kernel dimension by at least five on another triple with the same block size.
Thus [C1503](../claims/Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) excludes a kernel when each two-generator subgroup has such a small cover or a nontrivial ordered coset set.
[C1731](../claims/Yin_C_A1731_v1.md#decision-reviewed-local-motions) also allows infinite three-dimensional motion images with finite linear part in this local test for scalar injectivity.
The block test gives kernel dimension at most one sixth of the size.
[C1732](../claims/Yin_C_A1732_v1.md#decision-reviewed-marked-orders) excludes even a block kernel when all three differences have infinite order in a single such image.
[C1733](../claims/Yin_C_A1733_v1.md#decision-reviewed-perfect-lifts) realizes this situation in torsion-free hyperbolic groups without nonzero real characters on covers of degree at most five or infinite planar motion images.
[C1605](../claims/Yin_C_A1605_v1.md#decision-reviewed-relator-flows) permits arbitrary square supports when the relator flows in a large cover have sufficiently small dimension, even for torsion-free degree groups with all subgroups of prescribed bounded index having finite abelianization.
[C1606](../claims/Yin_C_A1606_v1.md#decision-reviewed-triangle-quotients) gives unique products and affiliated invertibility for every triple with infinite order differences mapping to the standard marking of a Euclidean or hyperbolic triangle group.
[C1526](../claims/Yin_C_A1526_v1.md#decision-reviewed-fixed-weights) extends invertibility to a sum of successive ordered products of varying homogeneous pairs in the same two quotient degrees.
Only the constant and last coefficient matrices over the kernel must be invertible, while the two blocks making up each pair must be homogeneous units.
[C1533](../claims/Yin_C_A1533_v1.md#decision-reviewed-central-ranks) evaluates polynomial and rational ranks for commuting variables with uniformly diffuse Brown laws on the central parts of the coefficient algebra.
For two group lifts inducing the same automorphism of the kernel, [C1534](../claims/Yin_C_A1534_v1.md#decision-reviewed-common-action) replaces their weighted sum by a single cyclic generator implementing that automorphism, with no arithmetic or endpoint assumption.
This applies to arbitrary affiliated coefficients under the stated quotient hypotheses.
The argument uses a common action at every step and leaves open the case of two unrelated automorphisms.
[C1536](../claims/Yin_C_A1536_v1.md#decision-reviewed-coupled-witnesses) identifies the regular closure detected when the two witnesses on the lifts are proportional and all kernel witnesses are free.
If the common degree has positive order and the kernel division closure is regular, this implies rationality of the output and of kernel projections over the image division closure.
[C1537](../claims/Yin_C_A1537_v1.md#decision-reviewed-drazin-equalizer) identifies the outputs of a single commutator for any bounded operator by Drazin inverses of shifts whose powers have stabilizing kernels.
[C1538](../claims/Yin_C_A1538_v1.md#decision-reviewed-rank-two-tests) reduces the implication for proportional witnesses over all markings to testing a common selfadjoint witness of rank at most two.
This tests group-ring scalar kernels, while the full implication allows bounded positive rational contractions as multipliers in the same rank two test.
Can the divisions in these multipliers be removed without matrix amplification for a torsion-free group?

For \(A+I(x+2y)+B(x+y)(x+2y)\) with the height character, [C1543](../claims/Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) gives injectivity when either end has square zero and \(x^{-1}y\) has infinite order.
[C1544](../claims/Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) preserves nullity after embedding the input group into two conjugate cyclic positions, allowing both cubes to vanish.
[C1545](../claims/Yin_C_A1545_v1.md#decision-reviewed-nilpotent-tests) then recovers the full A0004 test even with fixed ranks of powers and a prescribed commuting determinant.
In the presence of independent heights on the subgroup generated by \(x^{-1}y,yx^{-1}\), [C1549](../claims/Yin_C_A1549_v1.md#decision-reviewed-rank-one-square) gives injectivity if one coefficient has cube zero and square of rank at most one.
The [ordered block determinant of C1548](../claims/Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) eliminates the remaining interaction through one line.
For a torsion-free pair \(u,v\) with independent heights and no commuting nonzero powers, [C1550](../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) computes the rank on ordered products \(u^i v^j\) through two independent rows or columns over the indicated one-variable fields.
[C1551](../claims/Yin_C_A1551_v1.md#decision-reviewed-fixed-exponents) and [C1552](../claims/Yin_C_A1552_v1.md#decision-reviewed-sixteen-translates) put the full test on this support with commuting determinant one.
If the pair maps onto \(\mathbb Z\wr\mathbb Z\) with \(u\) at the origin and \(v\) the shift, [C1556](../claims/Yin_C_A1556_v1.md#decision-reviewed-ordered-three) handles three rows and columns, and [C1557](../claims/Yin_C_A1557_v1.md#decision-reviewed-three-coordinates) keeps the quotient in the universal tests.
For rank deficiency \(d\) at size \(n\le3\), a zero rectangle with side lengths summing to \(n+d\) exists after separate rational changes in the two variables.
[C1558](../claims/Yin_C_A1558_v1.md#decision-reviewed-truncated-equations) removes one level from the corresponding truncated equations with exactly \(d\) free variables.
By [C1559](../claims/Yin_C_A1559_v1.md#decision-reviewed-ordered-equalizers) every matrix over the equalizer of one such ordered matrix has rational support projections and integer rank.
[C1568](../claims/Yin_C_A1568_v1.md#decision-reviewed-polynomial-matrices) gives integer rank for arbitrary Gaussian integer polynomial matrices of the sixteen translate test through constant rank three, including singular polynomials.
Does the same rationality persist for a multiplier using two different ordered matrices when the truncations of the combined equations have no such zero rectangle?
Can one obtain a fractional kernel test of bounded size over a subgroup of arbitrary finite index using a cover with a real character?

Can the rank comparison be reversed for all subgroups of the universal covering group of the real projective group?
Can one reduce the singular tests to relators beyond the Ore case by controlling the radical of the formal localization?
[C1400](../claims/Yin_C_A1400_v1.md#a-scalar-quantile) gives the parallel scalar criterion, which also detects matrix discontinuity if a scalar defect exists on a finitely presented group.
The missing direction is to detect a matrix failure when every nonzero scalar on every finitely presented torsion-free group is injective.
[C1401](../claims/Yin_C_A1401_v1.md#statement) preserves every nonzero matrix rank while both directions are injective on any one fixed \(\ell^p\) with \(1\le p<2\).
A test using decay of kernel vectors must therefore reach beyond any fixed such exponent.
Test concentration near zero on matrices of identity augmentation that also become the identity under every finite-dimensional representation.
Test whether such a failure can produce a projection outside the division closure over an overgroup of controlled word problem degree, without assuming integrality on finite presentations.

Test on a concrete non-residually-finite $\mathcal S_{\mathrm{fa}}(G)$ family outside the c.e.-relator and amenable-stabilizer closure of [C811](../claims/Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) and [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples) whether imposing increasing computably enumerable subsets of true relators can maintain a persistent upper rank discrepancy without producing a finite-word witness on $U$ ([C413](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit)).
For jumps with bounded logarithmic dispersion, test whether the radical of the [localization at the limit](../claims/Yin_C_A0810_v1.md#statement) can have nonzero image of strictly positive value.
A proof must preserve the valuation when changing groups or exhibit an algebraic obstruction at the given limit.
A general example of valued division rings would not supply the required regular group traces.
For faster orders under the hypotheses of C1278, test whether the group element classes in (2) there can have positive torsion-free rank with a nontrivial value on their generated field after coarsening.
A positive example has to survive the finite-power estimate (4), while torsion alone would give the comparison on one copy.
For coamenable subgroups without commensuration, the shortening argument in (7) would need a way to control the common stabilizer after finitely many conjugations.
In seeking a proof by derivations, establish descent to the conormal module and the factor set equation separately, or construct the lifts required in the Kazhdan case of C1239.
For the diagonal test, determine whether the tensor product localization of C1280 has nonzero radical or admits expansions of all diagonal relations with no finite list closed under the expansions.
In the latter case the issue is the possible infinite descent of positive orders.
For the higher diagonals, test whether the second alternative of C1304 can occur when the first one fails.
In particular, can a finite family of generators of the localization radical have no largest scale visible on a nonvanishing proportion of the singular law?
For the tail left by C1312, test whether the same inverse can satisfy these integral comparisons after changing the row and after repeating the group element on several coordinates.
In particular, try to combine the bounds on ratios in both directions with the common matrix equations and the group trace.
For the permutation action of C1306 test whether a finite presentation can imply finite generation of the bimodule of relations modulo squares.
Even a positive answer there must address the case without a minimum.
Test first whether projection to the two factors can control cancellations of terms of smaller order in the expansion of a given relation.
For the wreath product obstruction test whether finite generation follows from the localization on the original group or its finite powers, possibly after taking the quotient by the intersection of the kernels of the periodic tests.
A proof only for the conormal module must also handle the possibility of no least positive order.
In parallel, because [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) refutes `-C'k` on general boundedly invertible row/column-sum-$\le 3$ pencils (`C773`), restrict linear-pencil rank-continuity tests for [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) strictly to fixed-path-list families ([C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound)) and structured number-field specialization pencils generated by a single fixed matrix (coordinated with [Yin_S_A0049](Yin_S_A0049.md#route)).
Continue only on investigations controlling near-zero singular tails or testing $\mathcal S_{\mathrm{fa}}(G)$ marked-jump-to-determinant-collapse witnesses; reject weak-convergence or growing-denominator finite-quotient reformulations.

## Evidence Pointers

- Rank-jump dichotomy, computability, and injective determinant collapse: [C413](../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit), [C414](../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem), [C447](../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) ([R389](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps)), [C448](../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants), [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), and [C772](../claims/Yin_C_A0772_v1.md#decision-reviewed-dyadic-classes).
- Coefficient reduction, tracial-limit convergence, and settled pro-$p$/scaling covers: [C144](../claims/Yin_C_A0144_v1.md#statement), [C156](../claims/Yin_C_A0156_v1.md#statement), [C377 v12](../claims/Yin_C_A0377_v12.md#decision-reviewed-rationally-conjugate-edges), [C449](../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit), [C458](../claims/Yin_C_A0458_v1.md#decision-reviewed-general-approximation), [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits), [C727](../claims/Yin_C_A0727_v1.md#decision-reviewed-common-supremum), and [C779](../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer).
- Formal-evaluation locality, stabilizer descent, and $\mathcal S_{\mathrm{fa}}(G)$ word-tuple jump transfer (with curtailed class-wide measures `C781`/`C784`/`C796`): [C805](../claims/Yin_C_A0805_v1.md#decision-reviewed-distant-cosets), [C809](../claims/Yin_C_A0809_v1.md#decision-reviewed-original-letters), [C810](../claims/Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit) ([R762](../audits/reviews/Yin_R_A0762_v1.md#finding)), [C811](../claims/Yin_C_A0811_v1.md#decision-reviewed-stabilizer-jumps) ([R763](../audits/reviews/Yin_R_A0763_v1.md#finding)), [C814](../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) ([R767](../audits/reviews/Yin_R_A0767_v1.md#finding)), [C815](../claims/Yin_C_A0815_v1.md#decision-reviewed-word-tuples) ([R768](../audits/reviews/Yin_R_A0768_v1.md#finding)), [C821 v2](../claims/Yin_C_A0821_v2.md#decision-reviewed-common-denominator) ([R775](../audits/reviews/Yin_R_A0775_v1.md#finding)), and [C823](../claims/Yin_C_A0823_v1.md#decision-reviewed-bounded-row).
- Bounded-dispersion valued-division-ring jump limits, multi-diagonal localization-radical non-finite-generation, periodic lamp tails, and sparse-pencil refutation: [C736](../claims/Yin_C_A0736_v1.md#decision-reviewed-path-bound), [C787](../claims/Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss), [C1191](../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss)–[C1193](../claims/Yin_C_A1193_v1.md#decision-reviewed-ray-test), [C1207](../claims/Yin_C_A1207_v1.md#decision-reviewed-cyclic-products)–[C1208](../claims/Yin_C_A1208_v1.md#decision-reviewed-lamp-approximation), [C1211](../claims/Yin_C_A1211_v1.md#decision-reviewed-abelian-kernels), [C1215](../claims/Yin_C_A1215_v1.md#decision-reviewed-lamp-rates)–[C1216](../claims/Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds), [C1222](../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths), [C1238](../claims/Yin_C_A1238_v1.md#decision-reviewed-coset-scales)–[C1241](../claims/Yin_C_A1241_v1.md#statement), [C1277](../claims/Yin_C_A1277_v1.md#decision-reviewed-central-values)–[C1280](../claims/Yin_C_A1280_v1.md#decision-reviewed-diagonal-relations), [C1290](../claims/Yin_C_A1290_v1.md#decision-reviewed-coordinate-pairs)–[C1291](../claims/Yin_C_A1291_v1.md#decision-reviewed-wreath-radical), and [C1299](../claims/Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions)–[C1312](../claims/Yin_C_A1312_v1.md#decision-reviewed-minimal-tails).
