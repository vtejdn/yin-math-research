---
author: Yin
---

# Independent review of the two matrix response tests and both force lists

## Finding

At 2026-12-26T03:31 UTC an isolated agent for Yin reviewed the entire statement and proof of [the second version](../../claims/Yin_C_F0541_v2.md#statement) without participating in its development or revision.
The agent read the fixed candidate, the Task scope and the cited mathematical inputs, including the earlier application only for the comparison of hypotheses.
No prior review, development discussion or author defense was supplied or used.
The two tests, the coordinate criterion and the sparse force applications are justified at their stated hypotheses and the precise site threshold in the experiment.
I found no remaining proof gap.

### Kernel and coordinate estimates

I checked the polarization on the unit ball by scaling \(v+y\) by \(1/2\).
The inequality \(\|HD\|_{\rm HS}\ge s_{\min}(H)u\) supplies the required left singular row \(b\).
For a unit row \(z\) and a unit column \(h\), the respective right inverses realize \(G(y)=b^*z\) and \(F(y)=hw^*\) in separate tests.
Thus \(u\le e^{o(n)}s_{\min}(D)+e^{-t+o(n)}/u\), including the fixed factor between the two matrix norms.
The ratio of the error to \(u\) is at most \(e^{-2\delta n+o(n)}\) even for unbounded \(t/n\).
After right division by \(D\), the same bound controls the error in (3).
For \(A(X)=BXC\) and a right inverse \(J_G\), \(AFJ_G\) is exponentially close to the identity.
This proves bounded inversion at subexponential cost.
The right inverse for \(F\) bounds \(A\), so testing \(A\) and its inverse on rank-one matrices with the known bounds for \(C^{\pm1}\) gives the bounds for \(B^{\pm1}\).
Transposition exchanges \((G,U,V,F)\) with \((F^{\mathsf T},V^{\mathsf T},U^{\mathsf T},G^{\mathsf T})\).

Each entry on the corners has \(2r\) products of linear forms, hence symmetric rank at most \(4r\).
Diagonal dominance after double differences gives at most \(4r^3\) deletions in the union.
This recovers (1) on the restricted space, where surjectivity must still be checked for the kernel test.
For the coordinate criterion, normalization changes the two-sided action to conjugation, and the basis and inverse bounds control the rational expressions in both lists.
In the converse direction the multiplication table controls the multiplicative error of \(T\) on matrix units.
Applying \(T(E_{1b})\) to \(Sx\) for a largest coordinate \(x_b\) of a unit vector gives a lower bound \(r^{-1/2}\|T(E_{11})v\|-e^{-cn+o(n)}\).
This yields the required inverse bound on \(S\), and the intertwining identity and individual coordinates cover even the remaining labels.

### Common sites and polynomial contradiction

I checked both inverse identities in (6) with the factors in the indicated order.
The common kernel loses at most \(20r^2\) dimensions.
One choice of orthonormal directions works for the first determinant polynomial across all sites.
Evaluation on a bounded map sending these directions to the matrix units controls its coefficient norm from below.
The first test and the response bounds therefore control the inverse basis and the six multiplication maps agree to the accuracy in (7).

For three orthonormal \(Y_a\), summing over \(i\) in the matrix-unit identity gives \(\|\sum_a (v_a)_jY_a\|_{\rm HS}^2\) for each \(j\).
Evaluation via \(J_s\) gives the \(3r\) columns minimum stretch at least \(1/(r\|J_s\|)\).
Some unit combination survives the projection unchanged since \(\dim\mathcal L_s\le2r\).
For the last three singular vectors this bounds the third smallest singular value from below up to a fixed factor.
The truncated inverses consequently leave two free coordinates per change and a single common matrix \(B_iH_i\).
The image of the common matrix under the truncated inverses belongs to the comparison subspace exactly, so the distance estimate needs no bound on that matrix.

The additional left factor gives at most \(2r^2+10\) parameters in the quadratic substitution, strictly fewer than \(5r^2\) even at \(r=2\).
The resulting polynomial is common to the sites.
Equation (8) bounds the arguments needed for the approximation after undoing \(B_i\), and specialization at \(H=0\) preserves the full coefficient norm of the original polynomial.
The two exceptional sets together have size below \(2\eta n\), contradicting (5) on \(3\eta n\) common sites.
Exclusion at every positive fraction uses the tests for arbitrarily small fixed \(\eta\).
This argument concerns \(BFC\) alone.

### Passage from the ordinary matrix

The padded solutions have residual supported on the available sources and the deleted site \(j\).
For each force matrix \(A\), the undeleted equations and the force bound give \(s_{\min}(Y)\ge n^{-4}s_{\min}(A)\).
The polar isometry has zero residual outside the same sites.
At widths \(mr,6r\) and degrees \(r^2,d_r\), respectively, inverse substitution on the selected rows costs \(e^{o(n)}\) in coefficient norm.
The uniform polynomial estimate therefore transfers without an upper bound on the inverse columns.

The range condition for the transpose follows by entrywise conjugation of the range of \(K^*\).
The first transpose test uses flattened \(b^{\mathsf T}\), while the second uses \([\iota_k\ U_1^{\mathsf T}\ \cdots\ U_5^{\mathsf T}]\).
The latter list is the conjugate of the original second list when \(U_s=V_s^*\).
The separate hypothesis in this version covers the general case.
Applying the entire experiment in that orientation still requires the other hypotheses, including surjectivity of \((G_k^s)^{\mathsf T}\) at the stated cost.
I checked the cited ordinary estimates as inputs at the tested evaluations, retaining their exceptional-area qualification on sheets, without re-auditing their proofs.
The result gives deterministic implications and does not settle the planar convergence question or the full Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two tests](../../claims/Yin_C_F0541_v2.md#statement) | Both alternatives, transpose, uniform bounds and second-site scope. |
| [Finding](#finding) | [Kernel argument](../../claims/Yin_C_F0541_v2.md#argument) | Polarization, conditioning, unrestricted heights and corner reduction. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0541_v2.md#coordinates) | Both implications for conditioned lists and ordered subsets. |
| [Finding](#finding) | [Experiment](../../claims/Yin_C_F0541_v2.md#experiment) | Six members, both polynomial tests, degree and common-site quantifiers. |
| [Finding](#finding) | [Agreement](../../claims/Yin_C_F0541_v2.md#agreement) | Resolvent identities, common kernel and basis comparison. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_F0541_v2.md#dimension) | Projection estimate, bounded approximation, dimension count and polynomial contradiction. |
| [Finding](#finding) | [Sparse forces](../../claims/Yin_C_F0541_v2.md#use) | Both lists in both orientations, including the adjoint case. |
| [Finding](#finding) | [Earlier application](../../claims/Yin_C_F0541_v1.md#use) | Comparison of transpose force hypotheses only. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_F0012_v4.md#contract) | Scope and limits of this intermediate result. |
| [Finding](#finding) | [Planar problem](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Operator and convergence objectives. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Hermitian arrays, Lindeberg and diagonal conditions and coupling scope. |
| [Finding](#finding) | [Remaining indices](../../claims/Yin_C_F0540_v1.md#ordinary) | Rank threshold and singular directions as context. |
| [Finding](#finding) | [Scalar corners](../../claims/Yin_C_F0473_v1.md#proof) | Double and single differences and rank argument. |
| [Finding](#finding) | [Force bound](../../claims/Yin_C_F0523_v1.md#statement) | Estimate (1) on all channels of boundedly many available sites in both orientations. |
| [Finding](#finding) | [Polynomial observations](../../claims/Yin_C_F0539_v1.md#statement) | Isometries, residual supports, correction ranges, degrees and evaluation scope in both orientations. |
