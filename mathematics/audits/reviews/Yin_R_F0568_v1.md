---
author: Yin
---

# Independent review of the two Schur matrix error bounds

## Finding

At 2026-12-26T07:31 UTC an isolated agent working for Yin reviewed the complete statement and argument of [the product estimate](../../claims/Yin_C_F0565_v1.md#statement) in the revision identified by [the candidate decision](../../claims/Yin_C_F0565_v1.md#decision-product-candidate).
The reviewer took no part in development and received the fixed candidate, its specified mathematical inputs and the applicable rules without development discussion, author defenses or prior findings.

**Verdict.** The proof establishes (2) and (5) with the stated order of choices, polynomial dependence on \(K\) for each \(m\), and common base data for both orientations.
I found no mathematical gap or outstanding source issue in this scope.
The comparison on the original cube, the comparison on the restriction in use and both section tests remain hypotheses for any application.
The finding leaves their availability in a random model and the planar convergence question open.

### Construction and extension

The unitary reduction preserves the section costs, the span of the entries of \(F\) and the distance to \(\mathcal W(F)\).
Indeed, for \(S\mapsto P S Q_0\) the product becomes \(\det(Q_0)U\operatorname{adj} S\operatorname{adj} P\).
The reduction admits a Borel choice even at a repeated singular value.
Project the coordinate vectors onto the top eigenspace of \(S(e_0)^*S(e_0)\), normalize the first nonzero projection and use its image divided by \(a\) for the corresponding left vector.
Complete each resulting unit vector \((u,v)\) by the orthogonal unit vector \((-\bar v,\bar u)\).
All subsequent basis choices use finite rank and volume comparisons with fixed ties.

I checked the Boolean differences by grouping pairs of monomials by the union of their supports.
Four indices give the three disjoint pairings in (7).
Three give the three singleton and pair terms and the three pairs of intersecting edges.
Two give (8), including the determinant of the repeated edge.
The mixed basis uses at most four matrices.
Once their axes are removed, (7) applies at every surviving distinct pair even when the mixed matrix being expanded shares an index with that pair.
Its basis coordinates have modulus at most one by the volume replacement test.
This also controls the errors when the coordinates depend on one of the two surviving indices in the third differences.

The two disjoint bases in each interpolation keep all sampled pairs off the diagonal.
Every surviving vector belongs to both spans, including when the rank drops at the second selection.
The first interpolation tests \(Z_{cd}-H_{cd}\) against every original mixed matrix, so it tests against the bounded combination \(Z_{cd}+H_{cd}\) as well.
The resulting pairing is twice the difference of the determinants.
This supplies the last product table needed in (8).
The second interpolation thus covers all original coefficients, with a number of factors bounded in terms of the matrix size alone.
Symmetrization preserves the estimates, and the \(x_0x_c\) correction cancels the diagonal contribution on corners.
This proves (6) and keeps every ordinary coefficient of \(L_0\) a bounded combination of original matrices.

For fixed \(R(x)\), the functional \([R(x),\cdot]\) is complex linear.
Equation (6) controls it on \(S\) over the entire original cube, allowing (4) there to transfer the bound to \(S'\).
Expanding \(\det(S'-R)\) gives the second bound of (10) with the same \(R\).
For the coefficient extension, a difference on \(D\) distinct positive axes of a degree \(D\) form sees only their square-free monomial.
Expanding each argument of the top polar form on a separate column basis therefore controls repetitions as well.
An empty basis leaves all surviving columns zero.
Removing the pure positive part leaves a multiple of \(x_0\), so induction costs at most \(lD(D+1)/2\) axes.
Only the second determinant requires the extra forms in \(YU+VF\).
This verifies the absolute deletion counts and the independence of the first deletion and \(\Lambda\) from all comparisons.

### Scales and linear tests

The lower bound for polynomial multiplication applies before Boolean reduction, by compactness and absence of zero divisors.
The coefficient \(a\) in entry 11 gives the first estimate of (11), and \(aR_{22}+\nu R_{11}=[R,Z_0]\) gives the second.
For off-diagonal entries \(r,s\) and \(\tilde r,\tilde s\) of two remainders, the sum of \(r\tilde s,\tilde r s\) is controlled by (9) and their product equals \((rs)(\tilde r\tilde s)\).
The smaller modulus is at most the square root of the product modulus, which bounds the larger via the sum.
Likewise the two terms in \(r(L_0)_{21}+s(L_0)_{12}\) have product of norms \(|rs|pq\) and their sum has norm \(O_*(a\epsilon+pq)\).
These bounds cover all cross terms in \(bc\).
Thus (12) is defined even for vanishing off-diagonal entries, and \(B_R B_L=\min(bc,a\epsilon)\) on every eligible subset before the comparison is chosen.

For (13), the two lifts away from \(j\) have norms \(O(K^2)\).
In the polarization on their differences from \(e_j\), the common support consists only of \(j\).
Vanishing on the joint kernel consequently controls that diagonal by the mixed coefficients, after which first differences recover the \(x_0x_j\) terms.
On the restriction in use, (4) bounds the two columns of \(\Delta\) by \(O_*(a)\) and \(O_*(b)\), since \(\epsilon+pq/a\lesssim b\).
Polarizing against the lift of \((0,I_2)\) gives these column bounds for \(U\) on the unit ball of \(\ker F\).
The first and second rows of \(\operatorname{adj}S\) cost \(O_*(b)\) and \(O_*(a)\), respectively.
This proves the \(O_*(ab)\) bound in the quotient by \(\mathcal W(F)\), sufficient whenever \(\lambda\) is bounded below by the fixed reciprocal polynomial used in the proof.

### Small \(\lambda\) and the quotient

For sufficiently small \(\lambda\), (11) gives \(pq\gtrsim bc\).
Thus both normalized off-diagonal polynomials have norm \(\gtrsim1\).
The determinant and its pairing both scale by \(1/(bc)\).
The two difference polynomials in the three-point test restrict at \(v=e_0\) to \(B(w),C(w)\).
The product of all eight polynomials has coefficient norm \(\gtrsim1\), so its supremum on the two unit balls is \(\gtrsim1\).
At a maximizing pair each factor has the required lower bound by the upper bounds for the other seven.
At the resulting three points the rank-one correction costs \(O_*(\lambda)\).
The corrected Gram determinant is twice the product of the three off-diagonal pairings, each bounded below in modulus by the displayed difference formula in the argument.
All losses are polynomial in \(K\), so the inverse bound persists for the original values.

Orthogonality here uses the complex bilinear determinant pairing.
The Gram inverse bounds the projection onto the tested span, hence also the complementary projection.
For a unit generator of the complementary line the numerator in that projection has norm bounded below by nondegeneracy, giving \(|\det R_*|\gtrsim1\).
For any matrix with the three pairings and determinant \(O_*(\lambda)\), the component in the span is \(O_*(\lambda)\).
The determinant splits additively across these orthogonal components, bounding the line component by \(O_*(\sqrt\lambda)\).
This proves (16) and applies again to \(DW\mathcal T(W)\).

In (17) the section leaves \(L\) unchanged and the substitution has polynomial cost.
The linear coefficients are the entries of \(U'(z)\operatorname{adj}L(z)D\) in transposed order.
At the three shifted arguments, entry 22 of \(\operatorname{adj}L(z)D\) is \(A(z)a/c\).
Left multiplication in (18) by the bounded \(\operatorname{adj} U'(z)\) therefore gives \(|\det U'(z)|a/c\lesssim\lambda\).
This controls the entire additional quadratic term \(\det D\,\det W\,\det U'(z)\), even for unbounded \(a/c\).
The quartic term gives precisely \(\det(DW\mathcal T(W))\).
After the line estimate, use the basis \(I_2,E_{11}-E_{22},E_{12}+E_{21},E_{12}-E_{21}\) for \(W\).
Each \(W^{-1}D^{-1}\) has norm \(O_*(1)\), giving \(\|\mathcal T\|\lesssim\sqrt\lambda\).
The decomposition \(x=(x-JY(x))+JY(x)\) on \(\ker F\) now gives (19).

For the cubic with \(L\), the difference under \(x\mapsto Qx\) belongs entrywise to \(\mathcal W(F)\) by linear factorization through \(F\).
For the remainder only \(U'\) is projected, retaining the actual corner function \(\operatorname{adj}R'\) of degree at most two.
The adjugate product rule gives \(U'\operatorname{adj}(DSE/a)=(bc)^{-1}U\operatorname{adj}S\,D^{-1}\).
The inverse scaling costs \(bc\|D\|=\max(bc,ab)\lesssim ab\).
Transposing the same completion exchanges \(b,c\), preserves the linear arguments and permits a separate second deletion.
Restriction sends each generator times \(V_2\) into the smaller product space, retaining the bound from the larger set.

The Boolean conventions follow directly from square-free differences.
The two inverse difference identities give \(S_t-S_s=G_{t,i}u f_s+g_t vF_{s,i}=G_{s,i}u f_t+g_s vF_{t,i}\).
Transposing the second expression yields the specified \(F_{t,i}^{\mathsf T}v^{\mathsf T}g_s^{\mathsf T}\) term and the factor \(G_{s,i}^{\mathsf T}\) on the right of the other term.
These algebraic interfaces require no probabilistic conclusion of the comparison result or further external theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0565_v1.md#statement) | All assumptions, quantifiers, Borel choices, common bounds, orientations and restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0565_v1.md#argument) | Whole proof, including unitary changes, Boolean differences and both interpolations. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_F0565_v1.md#extension) | Transfer to the comparison and coefficient extension with bounded deletions. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_F0565_v1.md#scales) | Separate estimates, cross terms and the product bound. |
| [Finding](#finding) | [Differences](../../claims/Yin_C_F0565_v1.md#control) | Disjoint lifts, coefficient control and column bounds on the kernel. |
| [Finding](#finding) | [Normalized tests](../../claims/Yin_C_F0565_v1.md#normalization) | Simultaneous tests, Gram inverse and complementary line. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0565_v1.md#polarization) | Determinant coefficients, diagonal scaling and the full kernel estimate. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_F0565_v1.md#quotient) | Cubic reduction, Boolean remainder, inverse scaling and transpose. |
| [Finding](#finding) | [Corner functions](../../claims/Yin_C_F0564_v1.md#argument) | Square-free functions, degree and norms only. |
| [Finding](#finding) | [Schur notation](../../claims/Yin_C_F0564_v1.md#statement) | Definitions of the block matrices, responses and star change. |
| [Finding](#finding) | [Two-star comparison](../../claims/Yin_C_F0564_v1.md#ordered) | Equation (3) and its reverse-order form only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar sufficiency question only. |
