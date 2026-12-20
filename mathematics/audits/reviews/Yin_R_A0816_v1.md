---
author: Yin
---

# Resolvent variation and recovery of the spectral integral

## Finding

At 2026-12-20T04:19 UTC I independently reviewed [C860 v1 as registered at 2026-12-20T04:15 UTC](../../claims/Yin_C_A0860_v1.md#decision-initial) for Yin.
I was a separate agent and took no part in developing the argument.
For this initial review I received the claim, its mathematical inputs, the applicable rules and the [single-element test in A0009](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope.
I read the claim first, checked the cited arguments at their uses and consulted the findings on those inputs identified below.
I received no proposer discussion, defense or earlier finding on C860.

**Mathematical finding.**
The full argument proves the three-way equivalence, the sharp cost and all the stated consequences.
For finite almost everywhere functions the extension concerns affiliated values, multiplicativity and rank.
Trace integrability of entries is asserted for bounded functions.
The larger tracial algebra is understood with the given trace on the subalgebra.
This review makes no completion judgment on A0009.

### The inverse and its distributional derivative

For the square curve \(z-X\) the nullity infimum in C852 is zero since \(z-X\) is boundedly invertible outside the norm disk.
The decreasing trace logarithms have finite limit there.
Their submean bound gives local \(L^1\) convergence and finiteness almost everywhere on the plane.
At any such point the initial support is the identity, so the final support is also the identity by equality of the traces and faithfulness.
The polar inverse then belongs to the affiliated algebra.

In (7), \(\bar\partial H=D\) puts the new \(D\) between the two inverse factors in the derivative of \(H^{-1}\).
The subtraction leaves \(I-DH^{-1}D^*=uK^{-1}\), giving the stated order \(H^{-1}K^{-1}\).
Only the scalar trace needs positivity, which follows by cycling one half power.
With \(A'=I\), \(\epsilon^2=u\) and \(\Delta=4\partial_{\bar z}\partial_z\), C852 gives \(2u\tau(H^{-1}K^{-1})\) for the Laplacian.
Thus the normalization and Brown limit agree with C858 and C852.
The flux of \(z^{-1}I\) divided by \(2\pi i\) is \(I\) and the circle error is \(O(1/r)\), giving unit scalar mass at each scale.
The two inverse squares have equal trace by polar decomposition, including equal zero masses of the unshifted operators.
This checks the trace norm bound by Cauchy–Schwarz and (5), since the second \(u\)-derivative is \(-\tau(H^{-2})/2\).

The polar formula compares two nonnegative functions of the same modulus before multiplication by the fixed unitary.
Thus the norm of the error equals the difference of the norms wherever the limiting norm is finite.
Monotone convergence on the disk and the ordinary resolvent bound outside prove the exact \(I_L\) criterion for every allowed \(L\).
The trace norm limits along a countable sequence are strongly measurable even without separability of the ambient algebra.
Local norm convergence now gives (2) by integration by parts for every test.

### A single measure for all tests

The support calculation permits the common cutoff, and smooth restrictions are uniformly dense on the disk.
For any finite list of continuous functions, the possible right sides in (8) form a compact convex set by weak star compactness at fixed mass.
Strict separation from the upper orthant would require nonnegative coefficients because each coordinate is unbounded above in that orthant.
Point masses realize the supremum of the weighted sum on the disk.
The rescaled list therefore contradicts (1).
The closed constraints have the finite intersection property, giving one measure for the whole family.

The extension to \(L^1(\sigma)\) takes disjoint indicator sums to trace norm convergent sums.
It gives \(|E|\le\sigma\) on every set.
Conversely integration against \(|E|\) bounds the sum for each test family by \(|E|(\mathbb C)\), so equality holds in total mass and hence as measures.
Scalarization off the spectrum gives zero restriction there.
In (9) the error on each side is a constant times \(\int\bar\partial f\,dA=0\).
Both multipliers \(X\) and the disk coordinate are bounded in their respective spaces, permitting extension by density.
For a radial cutoff \(\chi\) the Neumann expansion converges uniformly on the derivative support and the \(k=0\) term contributes \(-\int\chi'(r)\,dr=1\).
This gives \(E(1)=I\), rules out \(V=0\) and yields the required first moment.

### Products, uniqueness and the minimum

On each disk of radius \(a>0\), splitting at \(|z-w|=a\) bounds the area integral of \(|z-w|^{-1}\) by \(3\pi a\) uniformly in \(w\).
A countable exhaustion and Fubini give a common full area set for (10), independent of every bounded \(g\), since the kernel itself is integrable against \(\sigma\) there.
Atoms are excluded and multiplication by \(z-w\) cancels the kernel in \(L^1(\sigma)\).
Equation (9) and the affiliated inverse thus prove (10) before any multiplicativity is used.

The same estimate gives the required Fubini interchange for the \(L^1(\sigma)\)-valued integral.
The inner circle in Stokes has clockwise orientation, giving the negative sign in (2).
For the other side of (10), the bounded right factor \(E(g)q_j\) permits integration in trace norm.
The resulting identity retains \(q_j\) on both sides until multiplication in measure removes it.
Approximating \(f\) with \(g\) fixed controls \(fg\) by \(\|g\|_\infty\) in \(L^1(\sigma)\), while the products of images converge in measure.
This proves the intersection identity for all Borel sets without requiring trace norm continuity of the product of two \(L^1\) elements.

For a competing resolution, C859 supplies trace norm additivity and the bounded multiplicative calculus.
Compact support makes coordinate multiplication bounded on \(L^1(|E_0|)\).
The same kernel bound proves local trace integrability of \(E_0(h_z)=R(z)\), and Cauchy integration recovers all smooth tests.
These determine each finite scalarization and therefore the measure.
Conversely, pulling back the spectral resolution of any bounded normal conjugate gives countable additivity in measure and a partition bound \(\|S^{-1}\|_2\|S\|_2\) by C859 (5).
Uniform simple approximation on its compact support gives first moment \(X\).
Uniqueness therefore identifies the full set of similarities with those in C859, so its attained minimum gives (3).

### Consequences and the lower limits

Faithfulness on the orthogonal conjugates identifies zero sets with zero Brown mass, hence also the supports.
The summed rectangular ranks in C859 are invariant under the two amplified invertible factors on affiliated columns, and common truncation of finitely many entries gives the same formula for measurable matrices.
For \((z-\lambda)^m\), \(m\ge1\), the pointwise rank is the indicator of the complement of \(\{\lambda\}\).
The scalar Cauchy formula applies on the holomorphic calculus contour because its distance from the spectral support is positive.
There (9) gives (10) with \(g=1\) at every contour point.

For a commuting \(Y\), the two compressions bound \(1_{[0,j]}(|Y^*|)Y\) and \(Y1_{[0,j]}(|Y|)\) in norm by \(j\).
One can therefore integrate the compressed equality of resolvent products, pass to indicators in trace norm and then remove both cutoffs in measure.
The isometric closed inclusion of \(L^1(W^*(X))\) keeps the resulting test integrals and indicator limits inside that space.
Absolute values of these affiliated elements stay in the same subalgebra, so the partition limit there gives the balanced minimizing metric of C859.

For fixed \(u\) the boundary term for \(G_u\) tends to zero and the fourth-order tail of \(C_u\) justifies the area formula in operator norm.
The uniform kernel bound controls the disk integral of \(\|G_u\|_1\) along a sequence attaining the finite lower limit in (4).
Its monotonicity recovers the full supremum, and the same sequence bounds every finite family before taking the supremum in \(V\).
If that lower limit is infinite the middle inequality in (6) is automatic.
Unit scalar mass bounds both integrals at positive scale below by one, and for a normal element \(H=K\) gives equality.
Conversely any unit value in (6) forces the attained cost to be one, hence orthogonality by C859.
For the nilpotent example the normalized trace logarithm off zero is \(\log|z|\) by the matrix determinant, so the only possible support is zero and the resulting first moment would vanish.

### Sources and limits of inspection

I used [R807](Yin_R_A0807_v1.md#finding) for the C852 trace logarithm and Brown convention, [R814](Yin_R_A0814_v1.md#finding) for the positive-scale formulas and [R815](Yin_R_A0815_v1.md#finding) for the C859 metric and calculus.
I checked the corresponding arguments including [trace differentiation](../../claims/Yin_C_A0832_v1.md#relative-logarithms), [affiliated columns](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) and the FK86 measure topology.
I accept the tracial \(L^p\) and measure topology foundations at the statement and applicability scope checked in R815.
The two original comparison passages cited below support exactly the distinction claimed.
Schultz uses complementary invariant spaces in a type \(\mathrm{II}_1\) factor, and Dykema and Krishnaswamy-Usha impose uniform operator bounds and add an operator norm integral for scalar type.
Neither comparison supplies a premise of the proof.
I did not re-audit external proofs.

The proof of (8) is self-contained.
Its possible attribution to the \(C(K)\) case of Pietsch domination at exponent one calls for a separate source comparison beyond the named inputs of this review.
I leave that bibliographic identification unverified here.
No step depends on importing a domination theorem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0860_v1.md#statement) | All three conditions, (1)–(6), the unique intrinsic resolution and metric, commutation, calculus, ranks and powers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0860_v1.md#argument) | Whole argument including (7)–(10), all limits, the common measure, unbounded products, necessity, normality and the nilpotent example. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Variation, simultaneous optimal similarity, refinement limits and the measurable matrix calculus. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Full logarithm of the square affine pencil, local convergence, mixed derivative and Brown probability. |
| [Finding](#finding) | [C858](../../claims/Yin_C_A0858_v1.md#decision-reviewed-weighted-cycles) | Point test (1) and normal kernel (2) at positive scale. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace and continuity of affiliated products in measure. |
| [Finding](#finding) | [Sch06](../../literature/pdf/Sch06--arxiv-v1.pdf#page=10) | Preprint v1, pp. 9–10, Definition 3.1 and Theorem 3.2 for comparison. |
| [Finding](#finding) | [DKU21](../../literature/pdf/DKU21--arxiv-v2.pdf#page=9) | Preprint v2, pp. 7–9, Definitions 3.1, 3.3 and 3.4 for comparison. |
