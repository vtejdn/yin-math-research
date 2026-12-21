---
author: Yin
---
# The multiplier test and the order distribution for arbitrary Sylvester ranks

## Finding

At 2026-12-21T20:17 UTC I independently checked the [statement](../../claims/Yin_C_A1151_v1.md#statement) and [argument](../../claims/Yin_C_A1151_v1.md#argument) of C1151 for Yin at Git blob `14571736f189df37698a556807c687e48c7b91bc`.
I worked in a separate agent context and took no part in development.
I formed my initial findings from the mathematics and the specified inputs before consulting assessment decisions or earlier reviews.
I checked each dependency at the scope used below.
This review covers the whole argument, with \(0<a<\infty\) in (5), and gives no Task completion judgment.

### Extension and uniqueness

The triangular calculation is valid for rectangular blocks since swapping the two column blocks gives a pivot block \(W\) and elimination uses only central scalar multiples.
Monotonicity extends the dyadic chord inequalities to all positions.
Equality at an interior point forces the whole chord by convexity, also for the piecewise linear interpolation on the finite grid.
For each \(Y\) the gap at the test is nonnegative and affine in the full rank, since restriction determines \(r\).
Its zero set is a closed face.

In the calculus of C982 the addition map on \(V\times W\) has kernel isomorphic to \(V\cap W\).
The resulting dimension identity permits replacement of nested equal-dimensional systems inside intersections.
For a kernel the lost dimension under \(u_s\) is the intersection dimension with \(u_{t-s}L^n\), since that image fills \(\ker u_s\) in dimension.
It is \(s/t\) times the original kernel dimension by the test on the equation matrix.
For a projection, intersecting the multiplied full kernel with the vanishing retained coordinates therefore gives the dimension of \(\ker J\) in the scalar image.
Subtracting this and then applying the complementary multiplier proves both equalities in (6), including the endpoints.

In (7) the later terms disappear modulo the end of each disjoint interval.
The dimension drop there dominates \(\delta d_r(W_i)/t\), and the \(d_r(W_i)\) telescope by successive kernel subtraction.
For (8) the input stack on \(\ker X_W\) has dimension \(bm-r(X_W)\).
On the kernel of the extra output rows the retained output dimension is the full rank less the rank of the extra rows, whose cost is at most \(a(q-m)\).
The two applications of (7) thus have the stated directions.
The packing of C1136 applies to \(v/t\) and makes the differences between the two bounds and \(r(X_W)/m\) tend to zero.
Its compression construction needs only a unital coefficient algebra, and scalar elimination gives the required product rank on the tests.
Using the same approximants for two ranks proves order preservation, while restriction reflects the comparison.
Compactness gives the asserted homeomorphism.
The finite grid has zero error with the full power basis.
In the dual number example \(r(y)=1/2\) but multiplication kills \(u_{t/2}y\), as claimed.

### Heights and endpoints

At height \(T\) the shorter rank is normalized by \(T/s\), since the multiplier \(u_{T-s}\) has rank \(s/T\).
Its product with \(u_{s/2}Y\) has rank \(sr(Y)/(2T)\), so uniqueness applies without any regularity assumption.
The convexity and Lipschitz estimates in C1144 now apply to \(F_X\).
Its right derivative determines the finite distribution, with the remaining mass fixed by the column count.
The upper product estimate uses only \(JP=0\) and complementary ranks for the two scalar matrices of C1144.
Indeed \(\operatorname{im}P\) fills \(\ker J\) in dimension, so \(\rho([P\ Y])=\rho(P)+\rho(JY)\).
The block estimate there and the Sylvester lower bound give (3), including zero heights by continuity.
For square products the sum of the two deficits at \(t\) lies between the product deficits at \(t\) and \(2t\).
Monotone convergence of the integrals of \(\min(t,s)\) proves additivity even with infinite moments.

Finitely many residue lifting errors vanish together at small heights.
The limit of \(F_X(t)/t\) equals the finite mass and gives a rank extending to the fraction field because each nonzero scalar has limiting rank one.
C1028 applies since \(k\) is algebraically closed, so this gives the upper bound by \(r_K\).
For the reverse bound the eventual value \(r(Z_\ell)\) of the row sum is at least \(H_\ell r_K(X)\) by the finite restriction comparison.
The lower estimate in (4) and the dimension ratio tending to one therefore suffice.

### Specialization and the row estimates

The residue field of the generated field has finite transcendence degree.
At each refinement the chosen positive-order transcendental and lifts of an independent residue family are independent by reduction at the lowest power.
Thus iteration ends over \(k\), and cancellation of equal leading residues gives the nested bases of C1148.
For (9), composition restricts the natural rank to the natural rank over \(l_0\).
Every finite restriction has a triangular submatrix on the original space with diagonal blocks \(Y_0\).
Transposing over the opposite ring preserves rank comparisons and carries the greatest extension to the greatest extension, justifying the column convention here and at the upper endpoint of (2).
The fixed equations contribute an unchanged subtracted rank in C982 (2).

After division, the surviving matrices are integral.
Projecting the relation onto \(O\) over \(k\) preserves the earlier equations as right factors because they have coefficients in \(R\).
This justifies applying the relation on every truncated module.
For a chosen output block the tied later ratios have positive refined residue order.
The terms strictly above \(t\) vanish simultaneously for sufficiently small \(\delta>0\).
Equations (6) and (9) give the lower bound in (10), since \(\ker u_\delta\) is filled in dimension by \(u_t L\) at \(T=t+\delta\).
For an input block the lifted image lies in \(\ker X\) and agrees modulo \(u_\delta L^n\) with the specialized image.
The latter contributes at least \(\delta d_r(CV)/T\) in that quotient by (6) and (9).
The difference \(\rho_T(X)-\rho_T(u_\delta X)\) is \(n\delta/T\) less the dimension of the kernel modulo \(u_\delta L^n\), giving (11).

The output increments sum to \(D_\ell\) and the input increments to \(nH_\ell-D_\ell\).
Averaging at each kind of block gives exactly the two denominators in (4).
Output priority at equality gives the right limit, including at zero.
The filtered coordinate spans are intrinsic and the lower-set count in C1150 works over any field.
The uniform gap is at most \(n(1-H_\ell/H_{\ell+d})\), proving independence of the realization and section.
For the tracial ranks of C1145 the same two bounds in C1150 identify the same measure.

The weighted group algebra construction of C1144 supplies the real value group.
Comparing terms of least order in an algebraic equation keeps the extended values real.
The lifted transcendence basis generates a trivially valued field, as does its relative algebraic closure.
Its residue image is algebraically closed and the full residue field is algebraic over that image, giving the required section in any characteristic.

### The one-variable boundary

For finite \(a>0\) the row functions can change only at multiples of \(a\).
At \(ma\) the finite multiplication formula gives \(F_X(ma)=a r(T_m)\), also for \(m=1\) by restriction.
The difference quotient over consecutive heights counts exactly the mass strictly below \(ma\), proving (5).
This is the finite height convention used in the argument.
If \(a>0\) were read to include \(v(0)=\infty\), (5) would fail.
For the formal scalar polynomial \(Z(z)=z\) evaluated at zero, all mass is at infinity but \(r(T_2)-r(T_1)=1\).

### Source scope

I checked the field hypotheses, matrix orientation, normalized infimum and tower statement in Jiang and Li, arXiv v2, [Example 3.5](../../literature/pdf/JL21--arxiv-v2.pdf#page=12), [equation (5) and Lemma 4.1](../../literature/pdf/JL21--arxiv-v2.pdf#page=13), [Example 5.5 and Remark 5.6](../../literature/pdf/JL21--arxiv-v2.pdf#page=16), [Theorem 6.7](../../literature/pdf/JL21--arxiv-v2.pdf#page=21) and [Proposition 9.1](../../literature/pdf/JL21--arxiv-v2.pdf#page=32).
Normalized rank forces invariant basis number and the scalar units act centrally.
I checked [Stacks, Commutative Algebra, version ed88ff78, Lemma 50.2, Tag 00IA](../../literature/pdf/The26b--algebra-20261002.pdf#page=117) for the two local subrings in the argument.
The ambient field is arbitrary, so the lemma covers both the refinement and the algebraic closure.
I accept these source results at the indicated scope without a full review of their proofs.

The growth estimate has the attribution recorded in [C1150](../../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders).
I checked [Boij and Smith, arXiv v1, Theorem 2.1, p. 4](../../literature/pdf/BS15b--arxiv-v1.pdf#page=4) for the graded algebra with degree \(j\) piece \(P_j u^j\), a cyclic quotient generated in degree zero.
The statement gives the ratio bound by iteration.
In the displayed combinatorial proof the restriction \(i\le j+1\) and \(i\in\sigma\) allows only one pair for two monomials when \(n=1,j=0,I=0\).
Also for \(n=j=1\), deleting \(i=1\) from \(\sigma=\{1,3\}\) leaves a singleton outside the specified ground set of size two.
The estimate here uses the independent lower-set count, so this source issue leaves the conclusion intact.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1151_v1.md#statement) | Extension, face, order, finite grid, example and (2)–(5) with finite positive one-variable value. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1151_v1.md#argument) | Whole proof including (6)–(11), denominator removal, both endpoints, realization and one variable. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Projected equation calculus, intersections, dimension subtraction and image formula. |
| [Finding](#finding) | [C1136](../../claims/Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Packing and compression for arbitrary coefficient algebras. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural rank and finite restriction inequality over algebraically closed ground fields. |
| [Finding](#finding) | [JL21](../literature/JL21/Yin_U002.md#jl21-u002) | Finite restriction infimum, orientation and tower composition. |
| [Finding](#finding) | [C1144](../../claims/Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Height calculus, product estimates, moments, scalar localization and real value group construction. |
| [Finding](#finding) | [C1148](../../claims/Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Refinement and nested bases of distinct orders. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#finite-extension-valuation) | Tag 00IA on valuation domination in either prescribed field. |
| [Finding](#finding) | [C1150](../../claims/Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Ordered blocks, tie convention, basis independence, polynomial dimensions and bounds in the tracial case. |
| [Finding](#finding) | [C1145](../../claims/Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Definition, normalization and parameter scope of the tracial distribution. |
| [Finding](#finding) | [BS15b](../literature/BS15b/readme.md#yin) | Theorem 2.1 for the growth estimate, attribution only. |
