---
author: Yin
---
# Scalar zero-divisor normality and the amenable C*-assembly spectral pinch

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Resolve complex strong Atiyah on torsion-free amenable groups through its equivalence with scalar zero-divisor absence and the C*-assembly versus Mahler-determinant spectral pinch. |
| [Yin_T_A0002_v2](../tasks/Yin_T_A0002_v2.md#contract) | Resolve the torsion-free amenable complex domain conjecture by triple-commutator normality, square-zero support structure, locally bounded nilpotence-index windows, and the amenable C*-assembly quasi-idempotent barrier. |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Discharge amenable Ore and rational-kernel-exhaustion criteria by excluding algebraic zero divisors and bounding bounded-closure approximations to nontrivial kernel projections. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Use C776 to test which supports force all weighted shifts with constant path ratios to give a twisted group algebra. For amenable groups outside the elementary amenable class, test whether the same relations already force finite-column injectivity. |

## Current allocation

This main strategy governs the torsion-free amenable equivalence `A0001` $\iff$ `A0002` ($\Rightarrow$ `A0003`), combining scalar square-zero and triple-commutator normality reductions ([C95 v1](../claims/Yin_C_A0095_v1.md#statement)) with Følner window rounding, nilpotent-ideal intersection, and the $C^*_r(G)$ assembly versus Mahler-determinant spectral pinch.
It maintains clear boundaries from Bass--Serre subgroup extensions ([Yin_S_A0002](Yin_S_A0002.md#route)), paused Følner window-cut and Cauchy-residue estimates ([Yin_S_A0006](Yin_S_A0006.md#route)), paused positive-characteristic product-table and nonamenable $\widetilde A_2$ Gardam-lattice analyses ([Yin_S_A0009](Yin_S_A0009.md#current-allocation)), intrinsic nonamenable commutator descent ([Yin_S_A0013](Yin_S_A0013.md#route)), and polynomial-action Taylor ranks ([Yin_S_A0015](Yin_S_A0015.md#route)).

Across torsion-free amenable groups, any failure of `A0001` or of finite group-ring rational-kernel exhaustion in `A0003` ([C1 v2](../claims/Yin_C_A0001_v2.md#finite-scalar-descent-and-a-complete-conditional-kernel-witness), [C161](../claims/Yin_C_A0161_v1.md#statement), and [C164](../claims/Yin_C_A0164_v1.md#statement)) produces a nonzero algebraic square-zero scalar $D\in\mathcal O_K[G]$ ($D^2=0$), and [C411](../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) ([R353](../audits/reviews/Yin_R_A0353_v1.md#amenable-actions)) reduces integer-rank failures across graphs and extensions of torsion-free amenable and locally indicable groups to an amenable scalar zero product.
On the positive structural side, [C690](../claims/Yin_C_A0690_v1.md#decision-reviewed-nilpotent-ideal-intersection) proves that in every group without nontrivial normal locally finite subgroups admitting a transfinite normal series with locally nilpotent or locally finite factors—in particular every torsion-free elementary amenable group and two-sided iterated wreath products—every nonzero two-sided ideal $I\subseteq kV_0$ over any field $k$ meets $kB\setminus\{0\}$ for a single finitely generated torsion-free nilpotent subgroup $B\le V_0$, where nonzero elements are regular non-zero-divisors.
Consequently, the unresolved amenable frontier lies strictly on non-elementary amenable torsion-free groups (and one-sided principal annihilators where two-sided ideal intersection does not close).

Within the amenable class, three complementary reductions sharpen what a putative zero product must satisfy:
- **Amenability-preserving nullity and nilpotence-index dichotomies.**
  By [C248 v2](../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) ([R201 v2](../audits/reviews/Yin_R_A0201_v2.md#all-real-nullities)) and the fixed-nilpotent-kernel wreath construction [C248 v4](../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) ([R201 v4](../audits/reviews/Yin_R_A0201_v4.md#fixed-nilpotent-kernel)), even one amenable failure realizes every prescribed countable set of nonnegative real numbers as positive integral matrix nullities on a single finitely generated torsion-free amenable group, and [C248 v3](../claims/Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy) ([R201 v3](../audits/reviews/Yin_R_A0201_v3.md#scalar-dichotomy)) reduces universal amenable zero-divisor absence to excluding nullity $1/2$ for a positive sum of Hermitian squares with a nonzero signed finite annihilator (whereas the signed selfadjoint single-inverse variant uses nonamenable free products; compare pattern-based column-rank lower bounds in [C396](../claims/Yin_C_A0396_v1.md#decision-reviewed-column-ranks), [R338](../audits/reviews/Yin_R_A0338_v1.md#whole-finding)).
  Passing to a single target value $1/2$ simplifies numeric target calibration unconditionally while changing the ambient amenable group, leaving the core finite-cancellation exclusion intact.
  When each finitely generated subgroup has bounded regular-closure nilpotence index, [C418](../claims/Yin_C_A0418_v1.md#decision-reviewed-exact-windows) ([R360](../audits/reviews/Yin_R_A0360_v1.md#exact-windows)) recovers full center-valued nullities by rounding a single Følner coset window and gives closed-image group-ring columns spanning the Hilbert kernel, while [C409](../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) ([R351](../audits/reviews/Yin_R_A0351_v1.md#nilpotence-index)) equates the scalar rank denominator on free-by-amenable extensions with the supremal nilpotence index.
- **Amenable $C^*_r(G)$ assembly versus Mahler-determinant spectral pinch.**
  Combining countable-subgroup $C^*_r(G_0)$ Baum--Connes assembly ([L94 v1](../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness) and [L94 v2](../ledger/Yin_L_A0094_v2.md#scope-of-the-correction)) with [L95](../ledger/Yin_L_A0095_v1.md#f0003-f0004-amenable-boundaries-and-quasi-idempotent-barrier) proves that $\mathcal D_{\mathrm{bdd}}(G)=\operatorname{Div}_{C^*_r(G)}(\mathbb CG)\subseteq C^*_r(G)$ contains no nontrivial idempotents, $\operatorname{dist}_{\|\cdot\|}(p,C^*_r(G))=\tfrac{1}{2}$ for every nontrivial projection $p\in\mathcal N(G)$, and $\sigma(D^*D)=[0,\|D\|^2]$ (with $\operatorname{cap}(\sigma(D^*D))>2$ for $0\ne D\in\mathbb Z[G]$, while universal bounded-closure equality fails once $\mathbb Z^2$ or $\mathbb Z^5\le G$).
  For any hypothetical algebraic zero divisor $0\ne a\in\overline{\mathbb Q}G$, [L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-exploration) Proposition 3(2) constructs an operator-convergent recognizable curve $y_r=\varepsilon_r(\varepsilon_r+a^*a)^{-1}\in\mathcal D_{\mathrm{bdd}}(G)_+$ pinched between the $C^*$-assembly barrier $\|y_r-y_r^2\|_{C^*_r(G)}\equiv\tfrac{1}{4}$ as $r\rightarrow 1$ and the Mahler-determinant trace decay $\tau(y_r-y_r^2)=O(1/|\log(1-r)|)\rightarrow 0$ of [C347 v7](../claims/Yin_C_A0347_v7.md#statement), while Proposition 4(1) excludes recognizable geodesic formal series for nontrivial projections on torsion-free groups of subexponential growth.
- **Moment, flag, and abelian-denominator constraints on square-zero fibers.**
  Over any domain quotient, [C425](../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) ([R367](../audits/reviews/Yin_R_A0367_v1.md#first-order-tests)) forces the zeroth and first fiber moments of a square-zero scalar to vanish and blocks first-degree repetition in $K\setminus K^2$ (complementing higher-order unipotent Taylor expansions in [Yin_S_A0015](Yin_S_A0015.md#current-allocation)).
  Abelian support denominators for $a^*a+bb^*$ force a normal lattice with symmetry order above two and character vanishing ([C457](../claims/Yin_C_A0457_v1.md#detecting-denominators-from-the-actual-kernel), [R399](../audits/reviews/Yin_R_A0399_v1.md#abelian-denominators)), lazy-walk central crossings link zero products to linear crossing-rank growth ([C403](../claims/Yin_C_A0403_v1.md#decision-reviewed-cyclic-tests), [R345](../audits/reviews/Yin_R_A0345_v1.md#cyclic-tests)), $\mathbb Z^2$ stabilization produces nonflat principal ideals ([C401](../claims/Yin_C_A0401_v1.md#decision-reviewed-laurent-ideals), [R343](../audits/reviews/Yin_R_A0343_v1.md#whole-finding); compare index-two subgroup tensors in [C36 v4](../claims/Yin_C_A0036_v4.md#decision-reviewed-two-coset-tensors) and universal finitely presented or $0'$ pattern tests in [C413](../claims/Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances), [C414](../claims/Yin_C_A0414_v1.md#two-choices-of-word-problem), and [C416](../claims/Yin_C_A0416_v1.md#decision-reviewed-ordered-products)), whereas bounded-support exact annihilator chains obey a uniform length cap that square-zero retractions $bva$ bypass at length three ([C423](../claims/Yin_C_A0423_v1.md#decision-reviewed-free-flags), [R365](../audits/reviews/Yin_R_A0365_v1.md#free-flags)).

## Mechanism and polynomial-current boundaries

On any fixed torsion-free group $G$, [C95 v1](../claims/Yin_C_A0095_v1.md#statement) proves that $\mathbb CG$ is a domain if and only if every $D\in\mathbb CG$ satisfying $\operatorname{ad}_D^3(D^*)=0$ is normal ($[D,D^*]=0$), whereas $\operatorname{ad}_D^2(D^*)=0$ already forces normality in every finite tracial von Neumann algebra by $\tau([D,D^*]^2)=0$.
Extreme real-character layer stripping ([C95 v1](../claims/Yin_C_A0095_v1.md#testing-the-extreme-layers-of-one-element) and [C95 v2](../claims/Yin_C_A0095_v2.md#statement); compare nonnegative self-commutator spectral transport in [L63](../ledger/Yin_L_A0063_v1.md)) forces any minimum-support square-zero witness $D$ to make every real character on its support subgroup constant, bounding the support subgroup's free abelianization rank by at most one (hence zero nonconstant real characters once cyclic quotients are stripped, distinguishing virtual-indicability exhaustion from ungraded amenable supports).

Within polynomial-current transformations $F=p(T_D)D$ preserving $\operatorname{ad}_F^3(F^*)=0$, [C378 v1](../claims/Yin_C_A0378_v1.md#decision-reviewed-transformations) ([R300](../audits/reviews/Yin_R_A0300_v1.md#whole-finding) and [R302](../audits/reviews/Yin_R_A0302_v1.md#whole-finding)) rules out affine adjoint mixing and equates nonnormality with $[D^*,F]\ne 0$, while [L86](../ledger/Yin_L_A0086_v1.md) ([R305](../audits/reviews/Yin_R_A0305_v1.md#whole-finding)) shows that universal proper-support current descent is equivalent to the full fixed-group domain question rather than an easier intermediate lemma.
Adopting `Ope26g` Theorem 1.1 ([R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem)), [C378 v2](../claims/Yin_C_A0378_v2.md#decision-reviewed-infinite-square-zero-orbits) ([R302 v2](../audits/reviews/Yin_R_A0302_v2.md#whole-finding)) proves that every nonzero square-zero scalar in a torsion-free group algebra generates an infinite linearly independent current orbit $\{T_D^n D\}_{n\ge 0}$ and infinite positive spectrum of $D^*D$.
The prime augmented star-algebra controls [L87 v1](../ledger/Yin_L_A0087_v1.md#route-consequence) ([R310](../audits/reviews/Yin_R_A0310_v1.md#whole-finding)) and [L87 v2](../ledger/Yin_L_A0087_v2.md#regular-ranks) ([R310 v2](../audits/reviews/Yin_R_A0310_v2.md#whole-finding)) demonstrate that faithful finite trace, augmentation-rank idempotent integrality, and infinite current orbits coexist with a square-zero element in non-canonical representations even when the underlying torsion-free generating group embeds into a pro-$5$ analytic group satisfying strong Atiyah, so any successful amenable proof must use the canonical group basis, Følner geometry, or $C^*_r(G)$ assembly directly.

## What the two square-zero examples separate

On the same torsion-free virtually abelian group with finite abelianization, [C771](../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models) and [R723](../audits/reviews/Yin_R_A0723_v1.md#finding) separate two requirements on a putative example.
An integral finite sum \(D\) has nonzero square in the group ring, but its image has square zero in a prime quotient satisfying the idempotent trace and determinant tests.
One may prescribe a finite set of trace agreements before choosing the quotient and the sum.
The diagonal representation detects the missing coefficients.
In the regular representation an absolutely summable square-zero example satisfies the full group trace condition but has infinite tensor rank after applying the group diagonal.
Neither construction gives a finite group-ring zero divisor.

## Two-step paths on one explicit support

For the fourteen labels of [C776](../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios) and [R729](../audits/reviews/Yin_R_A0729_v1.md#finding), compare two paths with the same product, allowing a step equal to the identity.
If the ratio of the products of the edge weights is independent of the starting site for every comparison, the weighted shifts define a projective representation of the Promislow group, also for the Cartesian powers of that support.
The twisted group algebra then acts injectively for every nonzero finite convolution.
Uniformly bounded weights bounded away from zero give limiting rank density one if the ratios approach constants in mean on the Følner sets.
For the same support in the \(n\)-fold power, arbitrary periodic phases permit upper density at most \((47/48)^n\) even with all the diagonal unitary equivalences.
Unique matchings alone cannot certify density above \((13/14)^n\).
Thus this obstruction already occurs inside a virtually abelian group where the original, untwisted domain assertion holds.

## A single measure in amenable finite extensions

The [amenable row of C784](../claims/Yin_C_A0784_v1.md#the-amenable-row), checked in [R736](../audits/reviews/Yin_R_A0736_v1.md#finding), uses only amenable groups.
If A0002 fails, one finitely generated torsion-free amenable \(H\) gives groups \(H^s\rtimes F\) with \(F\) permuting the factors and pairs for which the same fixed measure has positive kernel dimension smaller than any inverse power of \(|F|\) along the family.
The permutation extension can have torsion.
The equivalence uses restriction to \(H^s\), whose finite index equals the full order of \(F\).
A test just on torsion-free groups would lose the signed permutations carrying the list of operations.

The [fixed pattern of C796](../claims/Yin_C_A0796_v1.md#decision-reviewed-periodic), verified in [R748](../audits/reviews/Yin_R_A0748_v1.md#finding), uses only four entries of \(H\) and a fixed finite permutation group in addition to one shared dihedral action.
The test on odd cycles now concerns subexponential decay for a fixed list of entries at fixed integer positions.
The finite extension need not be torsion-free.

## Spectral tests on a product table

By [C795](../claims/Yin_C_A0795_v1.md#decision-reviewed-spectral-tests) and [R747](../audits/reviews/Yin_R_A0747_v1.md#finding), for an infinite amenable group generated by two finite sets containing the identity the squared norms of the two centered conditional expectations from the product to its factors sum to at least one under every positive product law.
The two finite Gram tests in C795 use the harmonic differences and, for a zero product, the actual coefficients.
For three rows and no singleton products the column norm squared is strictly greater than \((3n+t)/(4n)\), where \(n\) counts columns and \(t\) counts products of multiplicity three.

In a minimal zero product with every multiplicity two, form the two transition matrices by stepping to the mate of a uniform cell in the given row or column.
If their largest centered eigenvalues sum to zero, both are zero and both matrices have nullity at least two.
Test the opposite signs in C795 (5) on the same pairs before searching for a group realization.
For surviving tables compare the images of the column vectors under each row unitary in C795 (9).
Two columns giving the same mate row there must have identical vectors, a constraint that can propagate through other rows.
This tests an actual representation beyond the two scalar eigenvalue bounds.

## Descents at equality

For the minimal pair tables at equality, [C801](../claims/Yin_C_A0801_v1.md#decision-reviewed-affine-descent) and [R753](../audits/reviews/Yin_R_A0753_v1.md#finding) give an affine action without finite orbits.
If the vectors at the neighbors of some row span the row space, the image is finite dimensional and virtually solvable.
An infinite-index point stabilizer then has zero divisors by rank transfer.
For equal side lengths, when one row meets every other row the linear part permutes the finite set of directions transitively.
An invariant partition into two blocks gives a zero divisor on at most half of one of the original supports.
The same conclusion follows from the direct two-color test in C801 (4) with just pair fibers and amenability on a minimal rectangle.

## Exclusion of complete mate graphs

In [C817](../claims/Yin_C_A0817_v1.md#decision-reviewed-complete-mate-graphs) and [R770](../audits/reviews/Yin_R_A0770_v1.md#finding), completeness on both sides forces torsion in the group generated by the differences.
This applies even without amenability, minimality or given coefficients.
For unequal sizes, the number of incoming cliques on one side increases strictly along a shortest path, bounding the diameter.
For equal sizes, fix the full index sets of incoming cliques.
At a vertex whose predecessors all have the same counts as that vertex, one predetermined backward translation recovers both earlier sets.
This gives polynomial growth, contradicting a zero product of the two sums in characteristic two under torsion-freeness.

This closes the complete case previously restricted by the [twisted Laplacian in C802](../claims/Yin_C_A0802_v1.md#decision-reviewed-doubled-edges), [signed counts in C812 v2](../claims/Yin_C_A0812_v2.md#decision-reviewed-direction-counts) and [growth bound in C813](../claims/Yin_C_A0813_v1.md#decision-reviewed-growth).
The [five-color obstruction in R764](../audits/reviews/Yin_R_A0764_v1.md#finding) still precludes relying on the unsigned argument of C812 v1.
With missing edges, a step of the Cayley graph for one family of differences may lack a common clique of the other family.
Test whether one can recover predecessor labels up to movements in a subgroup generated by the missing differences.

## Unequal sides at equality

For unequal side lengths \(m<n\) at equality under the assumptions of C795 (4), let \(t=n-m\) and \(k=n/t\).
In [C818](../claims/Yin_C_A0818_v1.md#decision-reviewed-unequal-sides) and [R771](../audits/reviews/Yin_R_A0771_v1.md#finding), \(k\le8\), so \(n/m\ge8/7\).
One can test the Gram matrix on row parts and the sizes solving the equations on their double edges.
If every pair of rows occurs, \(k\le6\), and \(k=6\) requires the Petersen graph on the rows.

With all pairs of rows present, [C819](../claims/Yin_C_A0819_v1.md#decision-reviewed-direction-deletions) and [R772](../audits/reviews/Yin_R_A0772_v1.md#finding) compare the directions after each part of columns is deleted.
At \(t=2\) only \((8,10)\) and \((10,12)\) remain, and both force a zero divisor with support strictly less than \(m\).
At \(t=3\) the four lists are uniform on a triangle.
At \(t=4,\ k\ge4\) the same support descent works unless the lists are uniform on a regular tetrahedron with no invariant partition into two pairs.
These reductions do not supply the support of the new annihilator.

## Transporting a single direction

Under the same hypotheses with complete row graph, [C826](../claims/Yin_C_A0826_v1.md#decision-reviewed-transported-direction) and [R780](../audits/reviews/Yin_R_A0780_v1.md#finding) exclude \(t=2,3\).
If each column part has distinct \(D\) values, restricting to one transported direction restores a common clique of each type on every edge.
The lifted components are finite and torsion-freeness forces unique row edges on the colors.
The only possibility left by these tests has \(k=3\) and at least two triangles, each carrying a triple of column labels after a change of representatives.

In [C827](../claims/Yin_C_A0827_v1.md#decision-reviewed-triple-quotients) and [R781](../audits/reviews/Yin_R_A0781_v1.md#finding), the count of double edges forces every triple to be a progression.
Two such triples cannot attain the required overlap.
Consequently some column part has a repeated direction for every admissible list, so \(t\ge4\).
For \(t=4,\ k\ge4\) the smaller support in C819 is now unconditional under these hypotheses.

## Restricting the table a second time

In [C828](../claims/Yin_C_A0828_v1.md#decision-reviewed-second-restriction) and [R782](../audits/reviews/Yin_R_A0782_v1.md#finding), restricting to matching directions at \(t=4\) gives two states at each of three positions.
The spectral estimate with a potential at each of the six states produces new vectors on the retained table.
They need not have unit length, but the equations across the two first states and the deletions of parts force opposite pairs.
The graph on the four refined middle colors is then impossible.
For \(t=5\), [C829](../claims/Yin_C_A0829_v1.md#decision-reviewed-five-columns) and [R783](../audits/reviews/Yin_R_A0783_v1.md#finding) use the zero sums on transitive sets of at most seven directions.
In the six-point case the two triangles of directions have incompatible row and column counts.

Thus with pair fibers, spectral equality, unequal sizes and completeness on the shorter side, one must have \(t\ge6\) and \(k=2,3,4\), so \(n/m\ge4/3\).
For \(k=4\) only \(6\le t\le9\) remains.
Test the second spectral calculation with unequal state sizes by weighting the row and column lists according to the numbers of retained cells.

## First discriminating step and decision conditions

Test whether the exact identities on the finitely many slices of \(\Delta(D)=\sum_g D_g g\otimes g\) force a proper support reduction for a minimal square-zero element.
Keep the relations on all equal-product classes when using the moment constraints of [C425](../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests).
Discard tests that also hold for both examples without connecting the two missing requirements.
The nonamenable product-table and building-lattice tests remain in [S9](Yin_S_A0009.md#current-allocation).
