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
| priority | Third priority, A0002. Compare the determinant bounds of C2165 and C2168 with upper estimates on both supports of a minimal zero product. Use the first variations in C1133, the diagonal slices in S111 and the assembly constraint in S99. The finite-index test in S115 is paused. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0115](Yin_S_A0115.md#route) | The [projection onto \(P\)](../ledger/Yin_L_A0173_v3.md#the-projection-onto-the-top-group) settles the locally indicable input benchmark. Repeated reflection descent still lacks a decreasing invariant. |
| feedback | [Yin_S_A0111](Yin_S_A0111.md#route) | Pairs $n=1$ scalar comultiplication-Jacobian cubic excess (`C1618`–`C1619(5)`, free of $n\ge 2$ subprojection inheritance) and `C935(3)` cross-corner injectivity with `C1092` half-rank zero-divisor supports. |
| feedback | [Yin_S_A0099](Yin_S_A0099.md#route) | Pairs `C1057` $*$-regular zero-product boundary quantization and `C2166 v2`/`C2172` Hopf-square defects in $R_{G\times G}$ with the amenable $C^*_r(G)$-assembly pinch (`L95`). |

<a id="current-allocation"></a>
## Breakthrough Target and Mechanism

This main strategy governs the torsion-free amenable equivalence `A0001` $\iff$ `A0002` ($\Rightarrow$ `A0003`): any failure on a torsion-free amenable group produces a nonzero algebraic square-zero scalar $D\in\mathcal O_K[G]$ ($D^2=0$) on a finitely generated subgroup with finite abelianization ([C1 v2](../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), [C95 v1](../claims/Yin_C_A0095_v1.md#statement), [C513](../claims/Yin_C_A0513_v1.md#statement)), equivalently a nonnormal solution of $\operatorname{ad}_D^3(D^*)=0$ with infinite linearly independent current orbit $\{T_D^n D\}_{n\ge 0}$ ([C378 v2](../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits)).
Because nonzero two-sided ideals in torsion-free elementary amenable group algebras meet a finitely generated torsion-free nilpotent subgroup nontrivially ([C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection)) and rank-closure equality $\overline{D_G}^{\,\mathrm{rk}}=\overline{R_G}^{\,\mathrm{rk}}$ (yielding $\operatorname{Jac}(D_G)=0$ and rational subprojection agreement of arbitrarily small trace deficit via [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) and [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review)) holds unconditionally across all elementary amenable groups and right-ordered amenable extensions without $\iota(R_G)<\infty$, the open frontier lies on non-elementary amenable torsion-free $\mathcal S_{\mathrm{fa}}(G)$ groups, one-sided principal annihilators, and uniform realization-size control.
Three mechanisms restrict the support and range of a possible zero divisor.
1. **Amenable $C^*_r(G)$ assembly versus Mahler-determinant decay ([L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-exploration), [C347 v7](../claims/Yin_C_A0347_v7.md#statement)).**
   The recognizable bounded-closure curve $y_r=\varepsilon_r(\varepsilon_r+a^*a)^{-1}\in\mathcal D_{\mathrm{bdd}}(G)_+$ is pinned at $\|y_r-y_r^2\|_{C^*_r(G)}\equiv 1/4$ by Baum--Connes idempotent-freeness while its trace decays as $\tau_G(y_r-y_r^2)=O(1/|\log(1-r)|)\rightarrow 0$.
2. **Product-table conditional-expectation and mate-graph exclusions ([C795](../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests), [C801](../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent), [C817](../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs)).**
   Amenability forces the squared norms of centered row and column conditional expectations on any positive product law to sum to at least $1$, and completeness of both mate graphs forces polynomial growth and torsion unconditionally (`C817`).

3. **Finite products from the diagonal map ([C1092](../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products)).**
   Normalize a scalar zero divisor \(x\) of least support in a torsion-free amenable group to have identity coefficient one.
   Over the subgroup \(H\) generated by its support, write \(R=\mathbb C[H]\).
   The pointwise product of \(xR\) with \(\bar yR\) for any nonzero \(y\in R\) spans \(R\) unless a unique character \(\chi\) satisfies \((x^\chi)^*y=0\).
   In the latter case the span equals the kernel of evaluation at \(\chi\).
   With \(y=x\), the convolution with coefficients \(|(xx^*)_g|^2\) has a positive lower bound except when the rank is one half and a sign twist exchanges the range projection and its complement.

   [C1098](../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) excludes the exception when a compatible weight on the difference table takes exactly two levels in each parity.
   It also requires a non-locally-cyclic intersection of the common denominator subgroup with some odd conjugate for every finite family of denominators.
   More generally a solution projection of nonintegral rank cannot have its entries supported on finite unions of cyclic cosets, even of different directions.

   [C1133](../claims/Yin_C_A1133_v1.md#decision-reviewed-deleted-fiber) shows that the normalized real weights on a minimal rectangle still vanish after deletion of any double occurrence or of the identity on inverse supports.
   For an amenable group the first variations satisfy simultaneous linear equations from a positive definite function for each deleted product.
   [C1135](../claims/Yin_C_A1135_v1.md#decision-reviewed-sign-model) realizes the finite product ideal, the comparison to a signed Laplacian and the high tensor power bounds in a torsion-free virtually abelian group.
   The even term has finite support and the odd term can have arbitrarily many absolutely summable moments, yet neither half-space contains any nonzero finite vector.
4. **Unimodular Gram--Jacobi covolume duality and all-rank torsion-free projection-DPP Shannon-entropy excess ([C2165 v2](../claims/Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy), [C2168 v2](../claims/Yin_C_A2168_v2.md#statement)).**
   Eliminating both the sign-character hypothesis and the half-rank restriction of [C1391](../claims/Yin_C_A1391_v1.md#statement), unimodular covolume duality on left Følner restrictions, Følner zero-atom cancellation, and Gibbs relative entropy on the projection determinantal point process $\operatorname{DPP}(Q_\sigma)$ force $\frac{1}{D}\sum_{\sigma:K\hookrightarrow\mathbb C}\mathcal P_H(x^\sigma)\ge -a\log a+\frac{a}{172800}$ ($a=\min(r,1-r)\in(0,1/2]$) plus asymptotic saturation torsion-index and Steinitz minor-norm densities across every number field $K$ and every common regular rank $r\in(0,1)$ on a countable torsion-free amenable group $H$ (`C2165 v2 (1)–(2)`, `C2168 v2 (1)–(3)`), separating genuine finitely supported group-ring zero divisors from both the prime-quotient and $\ell^1$-series models of [C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models).

## Central Obstruction and Key Open Points

Noncanonical prime augmented $*$-algebras ([L87 v2](../ledger/Yin_L_A0087_v2.md#regular-ranks)) and the separated prime-quotient versus $\ell^1$-regular square-zero models on a finite-abelianization virtually abelian group ([C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models)) show that finite trace, idempotent integrality, and finite trace moments coexist with $D^2=0$ unless the canonical group comultiplication $\Delta(D)=\sum_g D_g g\otimes g$ and finite support are coupled simultaneously.
Similarly, twisted constant-path-ratio projective shifts on the fourteen-label Promislow support already cap periodic-phase rank density below $(47/48)^n$ inside a virtually abelian group where the untwisted group ring is a domain ([C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios)).
On minimal multiplicity-two pair tables at spectral equality with unequal sides and one complete mate graph, successive direction-deletion and state-potential arguments ([C818](../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides), [C819](../claims/Yin_C_A0819_v1.md#decision-reviewed-direction-deletions), [C826](../claims/Yin_C_A0826_v1.md#decision-reviewed-transported-direction)–[C829](../claims/Yin_C_A0829_v1.md#decision-reviewed-five-columns)) eliminate $t=n-m\le 5$ (forcing $t\ge 6$, $n/m\ge 4/3$) without touching missing-edge tables or multiplicity $\ge 3$ cells; continuing case-by-case $t\ge 6$ spectral-equality enumerations or witness-independent single-measure rewritings ([C784](../claims/Yin_C_A0784_v1.md#the-amenable-row), [C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic)) enters diminishing returns and is curtailed.
Likewise, exact Smith Normal Form elimination proves that the compressed wreath scalar of [C1402](../claims/Yin_C_A1402_v1.md#statement) has saturation torsion index $2^{g_{\mathrm{len}}\lvert K_0\rvert^n(1-(1-\theta)^n)}$ of vanishing Følner log-density $O(1/n)\rightarrow 0$ ([C2168 v2 (4)](../claims/Yin_C_A2168_v2.md#statement)), and the mod-$l^2$ lift densities $\beta_{l,2}\le\tilde\beta_{l,2}$ of the adelic orthogonal pencil $w_L=B+LZ$ in [C2165 v2 (4)](../claims/Yin_C_A2165_v2.md#statement) are majorized at every prime $l$ by the single-operator mod-$l$ nullity $\nu_{\mathbb F_l}((B^2+Z^2)\bmod l)$ ([C2168 v2 (5)](../claims/Yin_C_A2168_v2.md#statement)), curtailing standalone wreath torsion-index blowup and standalone prime-pencil divergence unless an independent lower bound on $\sum_l(\log l)\tilde\beta_{l,2}(B,Z)$ is available.

## Next Discriminating Step and Decision Conditions

For a least-support zero divisor of size \(m\), [C1357](../claims/Yin_C_A1357_v1.md#finite-sets-and-the-rank-of-the-exterior-block) forces exterior block rank at least \(\lceil(2m-1)/3\rceil\) on every finite set supporting a nonzero vector on either side of the range projection.
In [the half-rank sign case](../claims/Yin_C_A1357_v1.md#the-half-rank-sign-case) the original support gives \(m-2\).
[C1361](../claims/Yin_C_A1361_v1.md#a-weight-and-the-exterior-rank) forces a smaller minimum to be at least \(\lceil(7m-4)/8\rceil\) with \(m\ge20\) if a compatible weight varies within one parity, in particular if the sign kernel maps onto \(\mathbb Z\).
[C1365](../claims/Yin_C_A1365_v1.md#scope) allows small nonzero products vanishing on large balls with no such weight and with a smaller minimum in the finite model.
For rank at most one half, [C1399](../claims/Yin_C_A1399_v1.md#quotients-by-relations-on-one-support) forces every plane spanned by the images of one vector under the shortest support to be invariant under the group it generates.
The [deletion test](../claims/Yin_C_A1399_v1.md#deleting-products-from-the-two-supports) describes exactly when deleting \(m\) products still generates the augmentation ideal.
[C1415](../claims/Yin_C_A1415_v1.md#statement) takes adjoint relations from both the range and the orthogonal complement and permits a small perturbation of one family.
On each cyclic coset the resulting module has independent translates of the cyclic vector, while their dimension on inverse Følner sets has density zero.
The simultaneous unitary equations need not retain the algebraic independence conclusion.
Test whether an exceptional character cocycle can be forced by the equality of the two support restrictions, beyond the sign direction already available in the half-rank sign case.
[C1377](../claims/Yin_C_A1377_v1.md#divisibility-at-two) forces divisibility by two for the sum of the diagonal identity coefficients of every integral matrix satisfying the sign zero product, even over ramified fields.
[C1380](../claims/Yin_C_A1380_v1.md#the-half-rank-application) gives one algebraic integer solution for all finite vectors in the corner, and every square-summable solution with zero identity coefficient has odd part of norm at least one half.
Test whether the finite vector equations force an even solution with a uniform square norm bound over increasing finite sets.
The integral solution alone has no size bound.
By [C1400](../claims/Yin_C_A1400_v1.md#a-scalar-with-a-divergent-logarithm), individual logarithmic integrability on injective integral scalar squares of augmentation zero in the fixed universal finitely presented torsion-free group would rule out every algebraic zero product in the class, even without amenability.
The proof uses free products and gives no such integrability test confined to amenable groups.
Inside the amenable class [C1402](../claims/Yin_C_A1402_v1.md#the-amenable-question) realizes simultaneous orthogonal scalar ranks with sum below one if A0002 fails.
Each annihilator ideal in that construction has no element attaining its supremal rank, with an explicit positive loss at every finite height width.
A proof of attainment on scalar squares of rank one half would suffice for the Task.
[C2202](../claims/Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) gives this rank with a **central** height and exact increases in the generated dimensions, on a scalar square supported in three heights.
Under failure even though each dimension is computable in the word problem, the sum of errors can have the degree of its jump.
[C2204](../claims/Yin_C_A2204_v1.md#decision-reviewed-averaged-scalar) identifies the support trace of the constant coefficient of the scalar kernel projection as this sum plus the scalar nullity.
Under failure even its support can lie outside the complex regular closure of the whole product.
This gives a nonzero pure tensor killed by multiplication even when balancing over the whole intersection with the base affiliated ring.
Test whether a single integral scalar equation on a torsion-free amenable group can force that tensor to vanish.
[C2205](../claims/Yin_C_A2205_v1.md#decision-reviewed-solvable-descent) makes injectivity on such tensors a test equivalent to A0002 for products with a two-generator solvable factor.
It also gives an equivalent test using only descent of projections on these products.
A projection supported on the base could already encode the full word problem of the factor if A0002 fails.
The amenable test of [C2207](../claims/Yin_C_A2207_v1.md#decision-reviewed-positive-powers) detects failure by a strictly decreasing sequence of rational traces below one with positive limit.
Use the finite solution description to test whether a positive limit below one is possible.
[C2211](../claims/Yin_C_A2211_v1.md#decision-reviewed-first-height-moment) makes every unbounded nondecreasing nonnegative extra weight on the first height moment of scalar kernel projections an equivalent test for A0002.
Under failure one scalar square of rank \(1/2\) gives divergence for all positive logarithmic powers, and the sum without the extra weight computes the jump together with the word problem.
Test whether finite integral solutions on the base yield a computable upper approximation to the first moment on that rank class.
[C2212](../claims/Yin_C_A2212_v1.md#decision-reviewed-loss-entropy) proves the return comparison of [L175](../ledger/Yin_L_A0175_v1.md#periodic-tests).
All scalar contractions in the rational regular closure with injective defect have finite entropy of norm loss on an amenable group.
The extension to a singular defect and vanishing powers in the tracial 2-norm would already imply A0002.
[C2294](../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) excludes even complex regular expressions realizing the dyadic law of [C2292](../claims/Yin_C_A2292_v1.md#decision-reviewed-finite-chains) on any amenable group.
[C2296](../claims/Yin_C_A2296_v1.md#decision-reviewed-dyadic-recursion) allows the implementing unitary over the rational regular closure under failure of A0002.
The contraction can then be truncated with optimal linear cost in the logarithm of the reciprocal rank error.
[C2297](../claims/Yin_C_A2297_v1.md#decision-reviewed-analytic-curve) gives a separate necessary consequence of failure, an affine matrix with divergence exactly on a transcendental analytic curve in the indicated strip.
By [C2299](../claims/Yin_C_A2299_v1.md#decision-reviewed-two-parameters) the dyadic recursion can then be approximated in operator norm by varying two rational scalars, with one regular unitary.
By [C2300](../claims/Yin_C_A2300_v1.md#decision-reviewed-limiting-heights) these pairs must leave every fixed algebraic curve, even if the group and labels vary.
A single real slot always has a positive error bound for each fixed expression.
Look for an obstruction using the fixed unitary or an obstruction to that real divergence locus on torsion-free amenable groups.
[C2316](../claims/Yin_C_A2316_v1.md#decision-reviewed-amenable-series) gives a different test in the simultaneous rank and coefficient sum closure of the rational group ring.
Under failure even a selfadjoint series with doubly exponentially decreasing dyadic coefficients gives divergent logarithmic loss.
It is rational in a torsion-free overgroup and cannot lie in the complex regular closure of the amenable subgroup.
Test whether the regularity of such a series can be detected from its finite height components and its overgroup expression.
[C2323](../claims/Yin_C_A2323_v1.md#decision-reviewed-one-shift) gives a separate coefficient inequality with lower bound one, equivalent to A0002.
Its violating trials need only a single shift in a torsion-free amenable wreath product and positive squares on independent sites.
[C2325](../claims/Yin_C_A2325_v1.md#decision-reviewed-inverse-cost) controls the shifted product by the ordinary determinant and the squared inverse error times a logarithm of coefficient norms.
For the identity any prescribed exponential reduction is attainable at this sharp cost, already on a torsion-free amenable group.
By [C2326](../claims/Yin_C_A2326_v1.md#decision-reviewed-reciprocal-thresholds) the first threshold under polynomial costs tends to zero on all nonzero integral scalars exactly under A0002.
Under failure even a prescribed countable set of positive limits up to one half occurs on scalar squares in one group.
Any exclusion of one such limit must use the input group ring beyond the two norm comparisons.
[C2213](../claims/Yin_C_A2213_v1.md#decision-reviewed-centralizer-support) requires just one translating element and commuting translates for the support test.
Under failure no amenable torsion-free enlargement of the same word problem degree need recover their join by a finite regular expression.
With all auxiliary coefficients allowed in a larger finite factor, [C2290](../claims/Yin_C_A2290_v1.md#decision-reviewed-projection-delays) instead tests how many translates must be available to each Fourier coefficient.
Even with join one, a computable schedule for every input would imply A0002.
Under failure the required bounds can dominate any prescribed sequence, with the group depending on it.
Thus one needs information on the finite windows themselves to use this construction.
[C2217](../claims/Yin_C_A2217_v1.md#decision-reviewed-joint-kernel) excludes an upper approximation by regular majorants under failure.
On an example with arbitrarily small join the only projection majorant even in the norm closure of the bounded regular expressions is one, in every countable amenable overgroup.
Set aside this use of finite solutions.
A numerical upper estimate from finite restrictions would have to work even when no nonzero vector in the complement belongs to any \(\ell^p\) with \(1\le p<2\).
Test whether the finite restrictions have a common bound for their excess dimensions when the orbit is truncated first.
[C2197](../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) uses such bits at a fixed determinant cost to prescribe logarithms on an interval with the same nonzero kernel.
Under failure even the word problem need not compute the value or a rate of decay for the scaled tail.
Look for an effective bound on this subclass using exact finite solutions, allowing constants depending on the individual square.
[C2267](../claims/Yin_C_A2267_v1.md#decision-reviewed-rank-stability) gives a different obstruction using only amenable comparisons of integral scalar squares.
If the domain assertion fails, changing the distant commutations in a virtually nilpotent direct factor gives \(2^{L+1}\) different ranks within \(O(1/L)\) of one half, with one template and fixed coefficient group.
Test whether finite support solutions can distinguish every choice once the commutations are this far away.
[C2270](../claims/Yin_C_A2270_v1.md#decision-reviewed-spectral-scales) also forces a fixed logarithmic discrepancy even for a fixed scalar square with exactly the same kernel on the two amenable specializations.
A uniform estimate on the positive tail for this class, down to doubly exponential scales in \(L\), could exclude the required mass in (3) there.
[C1391](../claims/Yin_C_A1391_v1.md#integral-denominators) forces the determinant of either parity part above \(9/8\) for integral pairs over the integers and charges the common rank losses at every prime power, while [C2165 v2](../claims/Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) and [C2168 v2](../claims/Yin_C_A2168_v2.md#statement) extend the torsion-free determinant lower bound unconditionally to $\frac{1}{D}\sum_\sigma\mathcal P_H(x^\sigma)\ge -a\log a+\frac{a}{172800}$ across all number fields and all ranks $r\in(0,1)$ without any sign character.
[C2223](../claims/Yin_C_A2223_v1.md#decision-reviewed-prescribed-products) excludes binary representations of the column dependencies of every nonzero scalar zero divisor, with no minimum support hypothesis.
In each component any prescribed pair extends to a four-point line after finite contraction.
On those four sites every function of sum zero is one pointwise product of a finite output and a conjugated finite orthogonal relation.
[C2245 v2](../claims/Yin_C_A2245_v2.md#decision-reviewed-prescribed-support) gives two products on any prescribed finite subset of a component, with one factor of each fixed and the other factors linear in the target.
One product suffices when every nonempty proper subset has nonzero sum.
The norm estimate is sharp for finite representations.
In the presence of zero subsums a single product can fail on the six-element whirl.
To cover such values test whether the same sites admit different minors using the translation action.
Allowing a larger group, [C2336](../claims/Yin_C_A2336_v1.md#decision-reviewed-spectral-encoding) obtains a single signed scalar working for every zero-sum vector on a prescribed finite set, assuming A0002 fails.
Both factors can have arbitrarily small regular rank and the formula needs no division.
[C2342](../claims/Yin_C_A2342_v1.md#decision-reviewed-output-slices) gives a single pair on the original group whose translates, sliced separately by output label, span all interior coordinates over the ring of integers.
Every maximal coordinate index of full rank and the Euclidean covolume then have sublinear logarithms on pairs of Følner sets.
Before slicing the dimension is at most one quarter of the area.
Thus any cost argument using these equations must control the common factors or a particular choice of lifts, beyond the span after slicing.
[C2381](../claims/Yin_C_A2381_v1.md#decision-reviewed-tensor-circuits) shows that the tensor cube of every scalar witness has every prime-field configuration as a column minor up to rescaling.
The construction contracts an independent set and uses two layers of points.
[C2384](../claims/Yin_C_A2384_v1.md#decision-reviewed-universal-columns) shows that failure also gives one signed convolution presenting every integral configuration with the same specified labels over every coefficient ring, allowing dependencies among imposed columns.
The worst-case cost is of order \(L\log L\) for the size convention there.
[C2461](../claims/Yin_C_A2461_v1.md#decision-reviewed-tensor-square) realizes all rational configurations in the tensor square of each such witness on a torsion-free amenable group, up to column scaling.
[C2463](../claims/Yin_C_A2463_v1.md#decision-reviewed-smith-tails) realizes an integral cross ratio of magnitude \(Q\ge2\) in a strip of length \(O(\log Q)\), optimal for algebraic coefficients.
For integer coefficients, typical restrictions of both primitive lattices of the tensor square have a common tail of Smith factors divisible by every integer up to a growing bound.
Some fixed higher moment of the logarithms then diverges in probability on every Følner sequence.
Test boundedness of these moments for the primitive row lattice on a selected sequence, including the case of squared volume.
Seek a conflicting estimate for full column sets even though arbitrary selections admit these presentations.
[C2225](../claims/Yin_C_A2225_v1.md#decision-reviewed-minor-dispersion) proves linear rank loss modulo two on all but an exponentially small fraction of nonzero maximal minors for integral coefficients, both for uniform sampling and for squared volume.
In fields without \(\sqrt{-3}\) it also gives a positive per-site gap between the entropy of squared volume and the logarithm of the number of such minors, and another between that count bound and the logarithmic determinant after the minimum minor cost.
The estimates have effective positive constants for an individual integer input given group word tests.
A test of the full rectangular rank modulo two must also bound how many exceptional bases can carry that rank.
Test upper determinant bounds for least-support zero divisors and for denominators chosen among the finite vectors in the same graph.
Compare them with \(-a\log a+a/172800\) and with the least absolute norms of nonzero maximal minors on Følner sets.
The [index-two approach](Yin_S_A0115.md#route) is paused because the [right ideal descent](../ledger/Yin_L_A0173_v3.md#how-far-the-anti-invariant-height-descends) removes the initial Laurent degree without controlling the next witness.
The [small determinant alternative](../claims/Yin_C_A1391_v1.md#application-to-a-least-support-zero-divisor) also makes denominators with integral even part and nonintegral odd part relevant.
Test the exact twisted orthogonality at all differences, including those outside the vanishing region.
If a minimum of \(m-2\) is forced, it still takes a separate argument to rule out equality on the original support.

[C1372](../claims/Yin_C_A1372_v1.md#the-sign-example-and-the-square-zero-series) rules out the C1135 projection and the infinite series projection of C771 by infinite rank on a cut from a finite-index subgroup.
Test the [joint rank and Gaussian width bounds](../claims/Yin_C_A1372_v1.md#two-bounds-on-every-central-summand) on the support of a genuine zero product, including groups without any such height.
In the half-rank sign case, test whether the states in [C1133 (2)](../claims/Yin_C_A1133_v1.md#variations-of-a-zero-product) can be coupled using the two finite supports.
The example of C1135 rules out an argument relying only on the finite part of the product ideal and the diagonal spectral bounds.

[C2177](../claims/Yin_C_A2177_v1.md#decision-reviewed-plane-nullities) bounds the sum of squared nullities on an affine plane of scalar perturbations by one, counting higher orders along one arbitrary smooth jet at each point.
For \(X+z+w g\) with \(m=2+|\operatorname{supp}X|\) and \(g\ne1\), at most three points can have nullity at least \(1/2-1/(1000m^2)\).
The [module construction of C2178](../claims/Yin_C_A2178_v1.md#decision-reviewed-commensurator-resolutions) excludes two such points of total nullity one with both values nonzero whenever the commensurator of \(\langle g\rangle\) satisfies its finite resolution condition.
For example this holds for locally virtually polycyclic commensurators.
For a nonzero sum of \(m\) translated abelian fractions the lower bound \(2^{1-m}\) is independent of all degrees.
For a difference proportional to \(g-\lambda\), [C2185](../claims/Yin_C_A2185_v1.md#decision-reviewed-row-subgroups) requires the resolution condition only on the subgroup generated by \(g\) and those support differences commensurating \(\langle g\rangle\).
If \(\lambda\ne0\) is not a root of unity, retain only differences centralizing a common nonzero power of \(g\).
Test whether the summand needed for the rank calculation admits a resolution after evaluation even when the kernel over this smaller subgroup has no finite projective resolution.
For a finite conjugacy class of \(g\), [C2183](../claims/Yin_C_A2183_v1.md#decision-reviewed-central-commutators) leaves at most two points above the C2178 threshold, on one line of constant augmentation.
A pair would force \(g\) into the commutator subgroup and the conjugate product of \(1-g\) to vanish in every torsion-free image with integral ranks.
Test the surviving denominator in images that preserve its support but simplify the other coefficients.
The [example with torsion](../claims/Yin_C_A2177_v1.md#a-limit-on-forcing-more-singular-points) shows why even a square-zero relation cannot by itself supply a second singular point.
For each individual torsion-free amenable group, [C2189](../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) tests A0002 on just four rows and six columns with one coefficient parameter \(V\).
Changing the two independent letters from the Heisenberg generators to commuting generators costs exactly the rank of \(V\) when \(V^2=0\).
Test the rank across the central characters at the trivial character, keeping both group products amenable.
Continuity away from this character alone cannot rule out the loss.

Test whether coupling the finitely many comultiplication slices of $\Delta(D)$ with the domain-quotient first-moment identities of [C425](../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) forces a proper support reduction on a minimal square-zero witness while separating both models of [C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models).
In parallel, test predecessor-label recovery modulo subgroups generated by missing differences on incomplete mate graphs beyond [C817](../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs), test whether relations on non-elementary amenable torsion-free $\mathcal S_{\mathrm{fa}}(G)$ candidates force finite-column injectivity in [C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios), and combine the $C^*_r(G)$-assembly pinch with `C1057`'s ordinary-rank-preserving bounded $*$-regular rank-one boundary factorization over $\overline{F(G)}$ ([L162](../ledger/Yin_L_A0162_v1.md), Touchstone `T4` in [L163](../ledger/Yin_L_A0163_v1.md#refined-axioms-milestones-and-touchstones) and [Yin_S_A0099](Yin_S_A0099.md#route)).
Discard any invariant satisfied simultaneously by both countermodels of `C771`; reopen pair-table spectral-equality work only for a uniform argument covering all $t\ge 6$ and incomplete mate graphs simultaneously.

## Evidence Pointers

- Amenable reductions, nilpotent-ideal intersection, elementary-amenable rank-closure equality, and $C^*_r(G)$-assembly pinch: [C1 v2](../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), [C95 v1](../claims/Yin_C_A0095_v1.md#statement), [C248 v3](../claims/Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy), [C248 v4](../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel), [C347 v7](../claims/Yin_C_A0347_v7.md#statement), [C378 v2](../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits), [C411](../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions), [C418](../claims/Yin_C_A0418_v1.md#decision-reviewed-exact-windows), [C425](../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests), [C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection), [C830](../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation), [C831](../claims/Yin_C_A0831_v1.md#decision-partial-review), [L94 v2](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction), and [L95](../ledger/Yin_L_A0095_v1.md#f0003-f0004-amenable-boundaries-and-quasi-idempotent-barrier).
- Countermodels separating trace and diagonal requirements, and Promislow path-ratio shifts: [L87 v1](../ledger/Yin_L_A0087_v1.md#route-consequence), [L87 v2](../ledger/Yin_L_A0087_v2.md#regular-ranks), [C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models) ([R723](../audits/reviews/Yin_R_A0723_v1.md#finding)), and [C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios) ([R729](../audits/reviews/Yin_R_A0729_v1.md#finding)).
- Product-table spectral tests, diagonal pointwise-product half-rank sign reductions, all-rank projection-DPP Shannon-entropy determinant bounds, finite-index Tamari--Ore benchmark reductions, complete mate-graph exclusion, and curtailed $t\le 5$ / prime-pencil branches: [C795](../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) ([R747](../audits/reviews/Yin_R_A0747_v1.md#finding)), [C801](../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) ([R753](../audits/reviews/Yin_R_A0753_v1.md#finding)), [C817](../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs) ([R770](../audits/reviews/Yin_R_A0770_v1.md#finding)), [C818](../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides)–[C829](../claims/Yin_C_A0829_v1.md#decision-reviewed-five-columns), [C1092](../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products), [C1098](../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets), [C1133](../claims/Yin_C_A1133_v1.md#decision-reviewed-deleted-fiber), [C1135](../claims/Yin_C_A1135_v1.md#decision-reviewed-sign-model), [C1357](../claims/Yin_C_A1357_v1.md#finite-sets-and-the-rank-of-the-exterior-block)–[C1415](../claims/Yin_C_A1415_v1.md#statement), [C2165 v2](../claims/Yin_C_A2165_v2.md#decision-reviewed-covolume-entropy) ([R2135](../audits/reviews/Yin_R_A2135_v1.md#c2165-v2-finding)), [C2168 v2](../claims/Yin_C_A2168_v2.md#decision-reviewed-dpp-covolume) ([R2135](../audits/reviews/Yin_R_A2135_v1.md#c2168-v2-finding)), [C2169 v2](../claims/Yin_C_A2169_v2.md#decision-reviewed-tamari-ore-dichotomy) ([R2135](../audits/reviews/Yin_R_A2135_v1.md#c2169-v2-finding)), and [L173 v2](../ledger/Yin_L_A0173_v2.md#amenable-finite-index-tower-and-benchmark) (plus curtailed amenable single-measure forms [C784](../claims/Yin_C_A0784_v1.md#the-amenable-row) and [C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic)).
