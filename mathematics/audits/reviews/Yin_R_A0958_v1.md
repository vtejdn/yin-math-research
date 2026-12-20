---
author: Yin
---

# Independent review of the two tests for rectangular tensor substitutions

## Finding

At 2026-12-20T18:01 UTC I checked the complete statement and argument of [C1000 v1 as registered at 2026-12-20T17:59 UTC](../../claims/Yin_C_A1000_v1.md#decision-initial) for Yin.
I was the separate agent conducting the initial review and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I examined the proof and its inputs without proposer discussion, defenses or prior findings on this claim.
I found the argument valid throughout its stated scope.

### The two systems and finite tests

In [C997, (1)–(4)](../../claims/Yin_C_A0997_v1.md#decision-reviewed-quiver-pairing), the vertex arrays have \(a^2+b^2\) entries and either arrow array space has \(2ab\).
The terms of each equation use disjoint input slots because the vertices are distinct and the two relations have separate arrow variables.
Thus both matrices in (1) have the stated entries and size.
The second action is transposed opposite multiplication, with no conjugation of the weight by the opposite map.
The explicit \(h^*\) gives the conjugate multiplicity, so the kernel subtraction is the sum of squares in (6).
The image projections give \(|m_C^h|\le m_C\) and hence the stated mass bound.

The complex path algebra is finitely generated, and the endomorphism ring of each finite-dimensional indecomposable has residue field \(\mathbb C\).
The weight in [C990, (4)](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) therefore recovers \(m_C\) on multiplication by \(n/d_C\) for \(X\) and \((p+q)/d_C\) for \(Y\).
Its linear formula extends from normalized central cuts by restoring the cut masses and approximating complex central weights by step functions.
In [C998, (1)](../../claims/Yin_C_A0998_v1.md#decision-reviewed-two-arrow-spectrum) the generic normalized rank has source mass \(1/2\).
Consequently the finite test uses the source mass times \(q\) minus the rank on the arrows, with each finite label counted by its multiplicity and the generic rank scaled by its remaining total mass.

For a polynomial kernel vector with nonzero leading coefficient, the increasing last-coordinate spaces of C998 have some positive dimension increment.
Its formula (4) identifies the indecomposable as right singular, and duality gives the left singular case.
With both kernels absent, the invertible combination reduces the pair to one endomorphism.
Generalized eigenspaces and the [finite chains of C453](../../claims/Yin_C_A0453_v1.md#finite-root-modules-and-their-chains) leave one Jordan block, including the nilpotent case at infinity.

For the swapped regular test, a right singular chain leaves one free column of height \(i\), and the terminal equation kills a left singular chain.
Equal parameters give \(\min(i,l)\) by the power kernel, while distinct parameters and the generic pair give zero.
Swapping both arrows takes the infinity test to the zero parameter and preserves the singular classes.
For \(L_i\) the reversed equations allow polynomial vectors of degree at most \(i-1\), leaving \((i-j)_+\) parameters on \(R_j\) and none elsewhere.
For \(R_i\) transposition computes the cokernel on the scalar and rational models, so the correction is precisely \(((i+1)b-ia)\tau_M(h)\).
This verifies (4), including \(f(L_0)=0\) and \(f(R_0)=b\tau_M(h)\).

### The independent factor

The full affiliated ring is complete in rank, so [C999, (1)–(3)](../../claims/Yin_C_A0999_v1.md#decision-reviewed-finite-splitting) gives the simultaneous splitting and an actual projective residual.
The finite splitting identities survive tensor inclusion and preserve dimensions on central cuts.
On a label the kernel projection after identification is the product of the finite-test kernel projection and the multiplicity projection.
The omitted source dimension times \(b\) bounds both the absolute tail and the error on passing from finite splittings to (5).
This uses the convergence in rank of the summand idempotents and requires no uniform operator norm bound.

Projecting every variable to its vertex in C997 gives the same formula dimensions on the residual after division by its total dimension, when nonzero.
All finite weights vanish there by C999.
By C998 both vertex dimensions agree and every nontrivial combination saturates both supports.
Faithfulness and relative inversion give actual isomorphisms.
Identifying by the first arrow therefore gives \(Z-\lambda P\) invertible in the source corner for every \(\lambda\).

In [C993, (2)](../../claims/Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) the constant is \(A\), the slope is \(-B\), and the variable is a single element of the normalized second corner.
The tensor difference has zero kernel by [C453, (1)](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) on the two corners because all eigenmodules of \(Z\) vanish.
Empty corners give zero directly.
For central projections \(e,g\) in the two original factors the generic minimum on the first cut, restored to its original scale, is \(\sum_j m_{R_j}^{e}(X)\).
Indeed a scalar outside the countable unweighted exceptional set works on every such cut by positivity and domination.
Restoring the second trace multiplies this by the summed trace of \(gP\), exactly \(u_g(Y)\).
Step approximation thus gives \(r\,u_k(Y)\) even for complex weights, without minimizing a complex trace.
This proves (5) with the ordinary spatial tensor product.

### Uniform bounds and sharpness

The source masses in (5), including the residual, sum to \(q\) at unit weight.
Write \(S\) for the supremum of \(|f(C)|/\dim_{\mathbb C}C_0\) over labels with nonzero source.
The residual value \(r\) occurs already at a scalar point, so \(|r|\le S\).
Each weighted term is bounded in modulus by \(S\) times its unweighted source mass, giving \(|\beta_{h,k}|\le qS\) and thus \(\Theta=S\).
When \(\tau_M(h)=0\) the width-normalized coefficients in (4) are bounded by one.
For \(E=I_q\) all summands have invertible first arrow, eliminating both singular families and the need for the trace hypothesis in the upper bound.
The first \(2N\) possible terms cost at most \(\sqrt{2ND}\), and the rest cost at most \(n/(2N+1)\).
For \(D>0\), \(x=(n^2/D)^{1/3}\ge1\) and \(2\lfloor x\rfloor+1\ge x\), giving the claimed constant.
For \(D=0\) the tail tends to zero.

With zero first weight mass, the singular second differences cost at most \(4(j+1)\Theta\) for \(j\ge1\) and \(2\Theta\) at zero, using widths \(i,i+1\).
The regular differences cost \(4l\Theta\), including \(l=1\).
Each cost is at most \(3d_C\Theta\), proving the lower bound by (6).
In the first example each block contributes \(1/(2v)\) in modulus, giving \(D=l/(2v^2)\) and scalar value \(l/(2v)\).
In the second, the three coefficients give \(D=3/(8l^2)\) and the second difference of the minimum function leaves only \(i=l\) at \(1\), giving \(\Theta=1/(4l^2)\) and zero scalar tests.
These verify sharpness of the exponents uniformly over the stated finite-dimensional examples.

### Source coverage and limits

The [FRS14 source check](../literature/FRS14/readme.md#yin) identifies the classical list in arXiv v2, Section 1.1, equations (1)–(3), with the required basis reversals and interchange.
It supplies attribution for the locally verified classification.
I found no missing source input at the uses checked.
I used the proved dependencies at their cited scopes, inspecting the relevant arguments and their interfaces, without a new audit of the original external proofs.
This finding covers the independent two-arrow tensor calculation and estimates only.
It establishes no general coupling of rank and analytic law or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1000_v1.md#statement) | All independent affiliated pairs, sizes and central weights, rank determination, (1)–(5), restriction of the supremum to finite tests, both exponents and the scalar limitation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1000_v1.md#argument) | Whole argument including (6), the finite classification and tests, projective splitting, residual corner, central cuts, width estimates, examples and all named inputs at their uses. |
