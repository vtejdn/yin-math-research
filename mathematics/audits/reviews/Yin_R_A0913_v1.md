---
author: Yin
---
# Exactly commuting approximations and joint eigenvalue laws in C955

## Finding

At 2026-12-20T13:50 UTC I completed an initial independent review for Yin of the [open C955 v1 revision](../../claims/Yin_C_A0955_v1.md#decision-initial) registered at 2026-12-20T13:45 UTC.
I worked in a separate agent context and took no part in proof development.
I received the statement, argument, applicable rules, named mathematical inputs and the [A0009 scope](../../tasks/Yin_T_A0009_v1.md#contract), without proposer discussion, defense or earlier review of C955.
I checked the needed portions of the [C954 v1 argument](../../claims/Yin_C_A0954_v1.md#argument) directly as registered at 2026-12-20T13:41 UTC.
After inspecting the use and derivation of the scalar potential result I consulted [R905](Yin_R_A0905_v1.md#finding) for that unchanged input.

**Mathematical assessment.**
The whole C955 argument supports the three equivalent conditions, the local bounds and the stated necessity with adjoints.
The diagonal argument uses growing finite test lists as specified below.
The result concerns the classical approximation question and gives no completion assessment for A0009.

### The two evaluations and the quotient

Both shifts act in the same \(M_m(\mathbb C)\) on the displayed basis.
At most \(2b_m+1\) columns differ, including the wraparound column.
For exponent \(k\) the telescoping difference has rank at most \(k(2b_m+1)\), even though the shifts need not commute with each other.
The weights including both endpoints change by at most \(1/b_m\) per step.
The diagonal commutator bound therefore holds also for the short ramps, and the product rule bounds \(\|[(S_m^*)^k,S_m^h]\|\) by \(2kh/b_m\).
Fixed polynomial coefficients suffice here.
Each tuple separately commutes, with all \(m\) diagonal values \(F(0)\) for the triangular tuple and the full root list, counting repetitions after applying \(F\), for the normal tuple.

In the bounded product modulo the closed ideal of norm-null sequences the shift class is normal by the commutator estimate and has norm at most one.
Truncating finite prefixes gives the upper limit as quotient norm, with the reverse bound invariant under every norm-null perturbation.
The small rank comparison makes no identification of the two classes in this quotient.
At fixed square size \(s\) the largest entry norm bounds the block norm from below and \(s\) times that largest norm bounds it from above.
Thus entrywise quotient is onto by taking representatives and its kernel consists exactly of norm-null blocks.
The induced star isomorphism and the inclusion of matrices over the generated unital commutative algebra are isometric.
For an \(r\)-by-\(s\) polynomial test the squared quotient norm is consequently the maximum of \(\|Q(F(\zeta),\overline{F(\zeta)})^* Q(F(\zeta),\overline{F(\zeta)})\|\) over the spectrum of the shift class.
This spectrum lies in the closed disk, giving (5) without any assertion of normality of the individual nilpotent matrices.

### Sizes, weak tests and the normal comparison

At a fixed mixture every positive weight gives a block tending to infinity with the total size, and the rounded proportions converge to the weights common to both endpoints.
Relative ranks are weighted sums and the commutator and test norms are maxima over finitely many blocks, after the natural permutation of matrix coordinates.
I read the diagonal argument as using increasing finite lists for the weak tests as well as for the polynomial norms.
Only a growing finite initial segment is controlled to error \(1/l\) at stage \(l\) against the mixture.
A uniform bound over the entire dense list at one stage would in general fail even for finite root lists approximating a diffuse circle.
Every fixed stage has a total size threshold valid for all larger sizes, so \(n_j\to\infty\) permits increasing the stage on successive tails even with repetitions or decreases in size.
No uniformity over the degrees or coefficients of the disks is needed.
The coordinate tests give uniform bounds, and the shrinking disk neighborhoods give the asserted upper limit by compactness.
At each fixed word length and matrix shape a coefficient error costs at most its absolute value times a fixed power of the common bound for each term, so the countable tests suffice for all complex coefficients.

At every fixed positive distance from \(K\) the excluded mass tends to zero by the closed set bound.
Decreasing the distances on successive tails therefore changes only \(o(n_j)\) entries in the common diagonalization of each normal tuple.
Each coordinate change has rank at most that count in the original basis as well.
The modified diagonal lists approach \(K\) uniformly and meet every neighborhood of each support point eventually, which gives both bounds for their continuous matrix tests.
For \(D=B_{j,i}-C_{j,i}\) the estimate \(\|D\|_2^2\le\|D\|^2\operatorname{rank}(D)/n_j\) and telescoping under the normalized trace give all star moments.
For \(s\) columns, the normalized trace of \((Q^*Q)^a\) at a scalar point lies between \(\|Q\|^{2a}/s\) and \(\|Q\|^{2a}\).
Taking the size limit first and then the \(1/(2a)\) power as \(a\to\infty\) recovers the maximum on the support and proves the lower limit in (4).

The prescribed \(A_j\) have weakly convergent diagonal lists by compact bounds and polynomial approximation in the real and imaginary parts.
The continuity cells of C950 exist in \(2d\) real dimensions by avoiding the at most countably many atoms of each real marginal at the cuts.
At fixed cell diameter the unmatched proportion tends to zero, with bounded cost per unmatched pair.
A single permutation thus matches the tuples in mean square as the diameter decreases.
Conjugating both constructed tuples by the same unitary carrying the matched eigenbasis of \(C_j\) to that of \(A_j\) preserves the relative ranks and every norm and moment test.
The triangle inequality gives the asserted normalized Hilbert–Schmidt comparison for each prescribed sequence, without a rank conclusion relative to \(A_j\).

### The inputs from C954

For each polynomial image, C949's circular mean at radius \(b>\max_K|p|\) forces \(\int\log^+(|p|/b)\,d\lambda=0\).
Taking decreasing \(b\) and using continuity on the support also handles a zero maximum.
The Gaussian average in C954 has uniformly integrable absolute logarithm on the hull for a list without a common zero, by the upper and positive lower bounds for the vector norm.
Passing to powers costs at most \((\log m)/(2N)\) for \(m\) terms and exponent \(N\).
On any fixed interior ball the two weighted evaluation errors vanish uniformly for \(r=m^{-1/2}\) with \(m\) now the weight parameter.
A finite choice of unit functions has a strictly positive minimum of the maximum modulus there, allowing uniform polynomial approximation before taking logarithms.
The finite separating family on the boundary of the local test domain has a strict margin on both compact sets, so the maximum with the barrier pastes continuously and preserves plurisubharmonicity.
The reverse implication uses the clipped logarithm decreasing from a common upper bound and covers zeros with logarithm \(-\infty\).
For the rational test the graph equations on the enlarged hull enforce \(|q_i(z)|\ge\min_K|q_i|\), excluding the chosen finite cover of the unwanted points.
Every enlarged polynomial pulls back to an allowed fraction and all denominators avoid \(K_r\).
This gives exactly the indicated order on \(K_r\).

For the endpoint pairs the separation takes place in both measures together.
Shrinking each disk argument and taking Taylor polynomials preserves the center and the compact image margin in the open set.
The bounded Poisson envelope \(v\) is plurisubharmonic on each component, and the radial smoothings converge pointwise by the submean inequality and upper semicontinuity on a common neighborhood of \(E\).
Thus the separating infimum is at most \(\int(f+v)\,d\lambda\le\int f\,d\lambda+\int g\,d\mu\), contradicting strict separation.
The simultaneous mixtures can therefore be taken in shrinking neighborhoods, with interiors and boundaries both controlled as required by (5).

### Necessity and the norm scopes

For the coordinate tuple C847 applies on its commuting real and imaginary parts.
The normal corner identification in [C869](../../claims/Yin_C_A0869_v1.md#complementary-modules) makes the rectangle meet the multiplication projection of the intersection, whose trace is its \(\mu\)-mass.
For the matrix models every linear form has the joint triangular list pushed forward as its normalized eigenvalue law, including multiplicities.
The polynomial mapping theorem applies on the whole character spectrum.
Powers and conjugate powers of arbitrary linear forms recover all mixed moments by coefficient comparison, hence the compactly supported probability.
The compact bounds follow coordinatewise as in [C944](../../claims/Yin_C_A0944_v1.md#the-two-classical-limits).
Each polynomial evaluation is bounded uniformly in \(j\) and converges in star moments, giving convergence of the second moments and of the squared singular laws at each translate by compact polynomial approximation.
C947 therefore gives the potential inequality everywhere on the given weakly convergent sequence, including at the origin.
Its local area inequality passes to points by decreasing disk means even at infinite negative values.
Conversely C954 gives the construction on \(\widehat K\), where testing against arbitrary pairs of unit vectors gives equality of the two maxima for each rectangular holomorphic matrix.
This proves condition 3, which includes condition 2.

For strong convergence, the norm bound \(\|I-cq(B_j)^*q(B_j)\|\le\rho<1\) on a tail gives the lower singular bound \(\sqrt{(1-\rho)/c}\).
The geometric series times \(c q(B_j)^*\) on the right gives a left inverse, hence an inverse for square matrices, with a uniform geometric tail also valid for the target.
Fixed words in the rational evaluations therefore pass to the moment limit by uniform approximation.
For a point \(a\) outside \(K\), the same strict norm bound with \(P_a\) gives a positive lower bound independent of late \(j\).
A separating linear form has an invariant generalized eigenspace for each distinct listed value.
A common eigenvector there has that value of the form, and its last nonzero triangular coordinate forces its joint values to be the specified tuple.
The quadratic form of \(P_a\) on the unit eigenvector is the squared distance of that tuple to \(a\), so a fixed open ball about \(a\) has zero limiting mass.

Triangular inversion gives the rational eigenvalue list, and the singular bound keeps all late lists in a compact region where \(|q|\) is bounded away from zero.
A continuous cutoff gives weak convergence to the rational image of \(\lambda\).
C947 at zero now gives precisely C954 (3), since the normal target law is the rational image of \(\mu\).
The support inclusion in \(K\) ensures the hypothesis of (3).
Sufficiency on \(K\) follows directly from (4).
The two tests coincide when \(K_r=K\), always true in dimension one by the coordinate polynomial.
No necessity on \(K\) when the rational hull is larger has been established here.

### Source assessment

I verified the quotient, normal functional calculus and injective isometry statements in AP18, Appendix A.1, pp. 311–312.
I checked [DK01, Theorem 4.2 (1), pp. 19–20](../../literature/pdf/DK01--arxiv-v3.pdf#page=19) on the bounded pseudoconvex ball and [DF12, Theorem 1.1, p. 1](../../literature/pdf/DF12--arxiv-v4.pdf#page=1) on the connected open components with bounded continuous costs.
For the trace and Brown conventions I used [HS07 U002](../literature/HS07/Yin_U002.md#affiliated-brown-probability) and the CDSZ20 inspections below, including [U001's graph argument](../literature/CDSZ20/Yin_U001.md#domain-of-the-displayed-division-in-lemma-111).
Polynomial substitutions are entire, and the rational tests use direct finite matrix inversion.
I found no unresolved source issue at these uses and accepted the external statements at applicability depth without a new audit of their proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C955 statement](../../claims/Yin_C_A0955_v1.md#statement) | All three conditions, every prescribed size sequence, local bounds, both normal comparisons and necessity with adjoints. |
| [Finding](#finding) | [C955 argument](../../claims/Yin_C_A0955_v1.md#argument) | Whole proof including the common matrix spaces, amplified quotient, diagonal limits, matching, rank, support and rational inversion. |
| [Finding](#finding) | [C954 statement](../../claims/Yin_C_A0954_v1.md#statement) | Orders, hulls, disk mixtures and necessity on joint laws at the uses in C955. |
| [Finding](#finding) | [C954 argument](../../claims/Yin_C_A0954_v1.md#argument) | Derivations of (2)–(4) needed here, polynomial mapping and identification of the triangular law. |
| [Finding](#finding) | [C950](../../claims/Yin_C_A0950_v1.md#necessity-and-a-matching-observation) | Matching on continuity cells in finite dimension for uniformly bounded lists. |
| [Finding](#finding) | [C947](../../claims/Yin_C_A0947_v1.md#decision-reviewed-scale-zero) | Everywhere potential inequality under bounded star moment convergence for polynomial and rational evaluations. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=317) | Appendix A.1, pp. 311–312, for the quotient, continuous functional calculus and isometry at fixed matrix levels. |
| [Finding](#finding) | [CDSZ20 U002](../literature/CDSZ20/Yin_U002.md#finite-trace-and-the-projection-lattice) | Joint rectangle projections and probability trace for finite commuting tuples. |
| [Finding](#finding) | [CDSZ20 mapping](../literature/CDSZ20/Yin_U002.md#scope-of-the-comparison) | Spectral mapping for polynomial images of the same tuples. |
| [Finding](#finding) | [C869](../../claims/Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Normal projections and domain of polynomial mapping. |
| [Finding](#finding) | [C847](../../claims/Yin_C_A0847_v1.md#classical-inversion-and-approximate-eigenvectors) | Spectral measure of the commuting real coordinates. |
| [Finding](#finding) | [C949](../../claims/Yin_C_A0949_v1.md#disk-averages-polygons-and-the-inverse-implication) | Circular means and support bound for scalar images. |
| [Finding](#finding) | [DK01](../literature/DK01/readme.md#yin) | Weighted point evaluation on balls in C954. |
| [Finding](#finding) | [DF12](../literature/DF12/readme.md#yin) | Disk convention and plurisubharmonic envelope for the simultaneous approximation. |
