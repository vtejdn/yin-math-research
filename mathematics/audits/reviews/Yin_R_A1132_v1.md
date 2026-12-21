---
author: Yin
---
# Common exact ranks and prescribed groups of gapped kernel classes

## Finding

At 2026-12-21T23:29 UTC I independently checked the [statement](../../claims/Yin_C_A1181_v1.md#statement) and [argument](../../claims/Yin_C_A1181_v1.md#argument) of C1181 v1 for Yin at Git blob `d572438d6f160faed779f875dc7508ecd4866123`.
I worked in a separate agent context and took no part in developing or repairing the argument.
I formed my initial findings from the fixed mathematics and its necessary inputs before consulting assessment decisions and the reviews of the dependencies.
I received no proposer discussion or author defense.
The argument establishes all three parts, including the distinction between the finite moment conditions and the regular trace.
This finding gives no Task completion verdict.

### A single size for all the subrings

The inverse image in \(\mathbb Z^b\) has at most \(b\) generators by the coordinate induction even when \(K^0(X)\) has torsion.
Their images together with the unit still generate \(L\) after subtracting their ranks, since the rank is constant and the unit belongs to \(L\).
Adding a complementary projection expresses each rank-zero class as a bundle minus its rank.

Entrywise approximation can be taken sufficiently close for the symmetrized matrix to have operator norm error below \(1/4\).
On the indicated contour the resolvents throughout the interpolation have norm at most four, giving the homotopy and the Lipschitz bound at its polynomial end.
On the smaller frame neighborhoods bounded coefficients give Lipschitz parametrizations of the kernels.
For \(s>r\) their parameter dimension \(m+2(n-s)\) is strictly below \(2n\).
Consequently one constant vector suffices for splitting off a line everywhere, and compactness keeps the normalizing denominator away from zero.
This reduces the bundle rank and the subtracted integer by one.
Adding a trivial line increases both by one.

For injection into the trivial \(2r\)-plane, a unit vector has a coordinate of modulus at least \(1/\sqrt n\).
Solving for that column of the map is Lipschitz on each bounded patch.
The dimension deficit in the space of maps is \(2r+1-m>0\), so the bad maps form a null set by the stated covering argument.
The good map carries local frames to independent columns, preserving the bundle.
For a line on \(S^2\) the sphere charts give deficit one at \(r=1\).
These estimates justify both the common format in (4) and the smaller format used for every sphere example.

### All coefficients and each fixed input

For any one degree, evaluations span the dual of the space of restrictions since a function vanishing at every point is zero there.
At distinct sample points the affine products interpolate separately in each real coordinate of the perturbations.
Every target projection of the given rank is a unitary conjugate of the original one, and each required left multiplier has the form \(e^{\mathrm i H}\) with \(H\) Hermitian.
This makes the determinant nonzero somewhere in the full coefficient space for each such sample.
The analytic zero-set induction applies on that whole space, so its conclusion holds in arbitrarily small balls that preserve the Lipschitz bound and the prescribed neighborhood.

Nonatomicity excludes collisions almost surely.
The joint determinant is continuous in the samples and coefficients, so integration of its zero indicator gives the required density.
Uniform convergence and the decreasing closed sublevel sets give upper semicontinuity of the zero-set measure.
The parameter domain is Baire as an open subset of the complete product space.
Thus the conditions that this measure be below \(1/q\) for each positive integer \(q\) and each degree hold simultaneously for some parameters.
A positive-measure zero set of any nonzero restriction would give a positive-measure product on which the evaluation matrix is singular.
This proves (5) for arbitrary complex coefficients.

Connectedness and infinitude leave exactly the density test on \(X\) in C1180.
The omitted diagonal is recovered from the trace, and both Cayley substitutions use inverses of nowhere vanishing functions on the compact space.
Hence C1178 gives the same ring and kernel group in these coordinates.
The first coordinates separate points, and the unital selfadjoint span contains generating unitaries.
C1180 gives the required subgroup and the necessity of the exterior power condition.

The rational formulas and their entire parameter space are fixed across \(L\).
For positive maximal rank, one nonzero maximal minor after clearing denominators suffices for each matrix, with rank zero automatic.
The number of subgroups is at most countable since every subgroup has a finite list of generators in a countable group.
Thus even a common exceptional set across \(L\) for any one input is possible.
No intersection over all Laurent matrices is needed.
Full support makes scalar rank zero equivalent to identical vanishing, identifying the marked quotient.
For C837 the two equations for the relative inverse impose membership in the initial space and the normal equation in each fiber.
They select exactly the Moore–Penrose output, including at a rank drop.
The output dimension is the rank of the stacked system minus that of its constraints.
Each fixed expression uses finitely many ordinary Laurent systems, so the assertion holds for the measurable ranks with no boundedness requirement on the intermediate inverses.
Integration gives the summed tracial ranks, hence the same exact observations by C1078 (2).

### The sphere and the two comparisons

By [Blackadar, V.1.2.16](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=437), splitting evaluation at infinity gives the unit summand.
By [V.1.2.21](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=438), the Bott projection minus the constant line generates the reduced summand.
The projection and its orthogonal complement are lines with trivial product, so \((1+\beta)(1-\beta)=1\).
The \(j\)-th tensor power then has class \(1+j\beta\), also for \(j=0\).
It generates \(L_j\) with the unit additively, and coefficients of the products of integral powers of the two linear exterior series stay in \(L_j\).
The three real ambient coordinates and three retained real projection coordinates give length six.

For both indices and \(0<\delta\le1\), C1179 identifies comparison on the kernel coordinate with inclusion into \(K_0(A)\).
The extra negative coordinate in index zero maps identically.
The quotient is therefore cyclic of order \(j\) for \(j>0\), including the trivial group at \(j=1\), and infinite cyclic at zero.
These distinguish the comparisons as maps without any marking.
The abstract group generators and their adjoints generate the Laurent algebra algebraically.
By C1078 equality of quadratic observations on Hermitian affine pencils would recover the same joint law.
Full support and compactness identify its support with the image of the generating tuple, so the coordinate identifications on that image would intertwine both comparisons.
The different quotients exclude that possibility.

### Adding the torus

Each \(k\)-column determinant of the integer matrix can be made nonzero by completing the selected standard columns.
For a short nonzero vector, the squared norm polynomial is a positive constant if only standard columns occur, and otherwise some row varies with a free entry.
The finite product argument on the integer grid therefore works for every fixed \(k,N\).
Any smaller set of columns extends to a set of \(k\) independent columns.
Integration over the torus kills all nonconstant characters in those entries and all the indicated short moments.
Undoing the monomials recovers the original generators.
For rank tests a nonzero Fourier coefficient of a cleared minor survives for almost every base point by (5), and then the Laurent zero set has Haar measure zero.

After undoing the substitutions in the inverse-closed ring, C1178 permits testing kernels over the real coordinates and Laurent variables.
Pullback preserves the gap and kernel projection.
Conversely a gap forces constant rank on the connected product, which equals the maximum on the full parameter space by the minor test.
Multiplication by a common monomial preserves the kernel on the torus.
Fourier uniqueness makes every larger minor vanish coefficientwise in the added variables.
The frame substitution and complexification of C1180 thus give the same polynomial rank bound after homogenization, including rank zero.

The extra variables carry the trivial action and the graded polynomial ring still has finitely many variables.
At each orthonormal frame over the product with homogenizing coordinate one, a maximal minor is invertible locally, using the empty minor in rank zero.
The localized cokernel is free by elimination, so successive splittings preserve exactness under evaluation.
The associated bundles descend from the same frame representations, now for the pulled-back projections.
Their characters use only exterior powers and inverse determinants, the latter furnished by the complementary bundles.
The alternating sum and the two free module ranks therefore give a kernel class in \(\operatorname{pr}_X^*L\).
This proves (3) and restriction at \(1\) splits off the stated quotient, leaving a summand independent of \(j\).

Finally the sphere equation is nonzero as a polynomial in the three independent formal coordinates before restricting to projections.
The inverse monomial and Cayley changes are rationally invertible there, so clearing denominators gives a nonzero Laurent relation common to all these tuples.
The regular trace is positive on the square of the absolute value of any nonzero Laurent polynomial.
This verifies the stated limitation even for arbitrarily large prescribed finite \(N\).

### Evidence used

I checked the project arguments at the uses above and compared [R1131](Yin_R_A1131_v1.md#finding), [R1129](Yin_R_A1129_v1.md#finding), [R1130](Yin_R_A1130_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding) and [R1035](Yin_R_A1035_v1.md#finding) for the underlying results.
Restoring the initial selector and omitting the later decision reproduced the reviewed blobs for C1180, C1178, C1179 and C1078.
C837 matches the version at commit `8fd94012` and the input described in R791.
The higher Clifford indexing qualification in R1130 does not enter either index used here.

I checked the author revision of Blackadar dated 8 February 2017, printed pp. 429–430, for the split sequence and generator.
For approximation and generation [II.2.2.4–5](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=70) apply to the uniform closures of the unital selfadjoint separating algebras on the compact spaces.
I checked [Brattka, Hendtlass and Kreuzer, arXiv v2, Theorem 1.2](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) for the complete metric space and [Tao, preliminary edition, Theorem 1.7.15](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) for nonnegative measurable indicators with sigma-finite factors.
I also checked [Eisenbud, Theorem 1.13](../../literature/pdf/Eis95.pdf#page=55) for the enlarged graded ring in the scan with the [recorded printing limitation](../literature/Eis95/readme.md#yin), and [Kavruk, Proposition 5.6](../../literature/pdf/Kav14.pdf#page=28) for both generating systems.
I accept these external statements at their indicated uses without a full review of their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1181_v1.md#statement) | All three parts, the order of quantifiers for the ranks, the sphere and the product laws. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1181_v1.md#argument) | Whole argument including uniform sizes, simultaneous genericity, rank and law tests, comparison groups, the extra variables and the limitation on regularity. |
| [Finding](#finding) | [C1180](../../claims/Yin_C_A1180_v1.md#decision-reviewed-kernel-bundles) | Exterior powers, density on connected spaces, unitary coordinates, envelope and the frame resolution with additional scalar variables. |
| [Finding](#finding) | [C1178](../../claims/Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Identification of the subgroup through gapped pencils, words and the closure under gapped relative inverses. |
| [Finding](#finding) | [C1179](../../claims/Yin_C_A1179_v1.md#decision-reviewed-gap-classification) | Both positive-gap comparison maps and their cokernels for the sphere and the product. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite systems, relative inverse equations and the fiberwise rank difference for each expression. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Exact rank differences, Hermitian affine tests and recovery of the joint support under faithfulness. |
| [Finding](#finding) | [Bla06](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=438) | V.1.2.21 for the Bott generator and V.1.2.16 for splitting evaluation on the sphere. |
