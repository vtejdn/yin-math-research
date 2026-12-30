---
author: Yin
---

# Independent review of the cost of the two factors in C2488

## Finding

At 2026-12-30T00:17 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2488_v1.md#statement) and [argument](../../claims/Yin_C_A2488_v1.md#argument) through the initial decision, Git blob `50c683a45fedec1ee39bac85678269f9f7314582`.
The reviewer had no part in developing the proof and received the fixed proposal, its named mathematical inputs and the A0006 v2 contract without proposer discussions, defenses or prior findings on this proposal.
The argument proves (2)–(6) and both signed addition lower bounds at the stated scopes.

**Projection and height.**
Using a single representative at each site makes the intermediate translations cancel, and changing the representatives multiplies the coordinates by units preserving the height.
All finite images, sums and kernels in the height argument have projections in the regular closure by relative inversion.
Extend the projection onto the kernel of \(PX_D\) by zero outside \(D\).
It lies below the projection onto the global kernel of \((I-\pi_{\operatorname{im}U})X\), since \(W\subseteq\operatorname{im}U\).
The global map loses at most \(r_G(U)\) of the rank of \(X\).
The global kernel projection therefore has diagonal sum at most \(n-d\) at each representative.
Summing and subtracting from \(n|D|\) proves the first bound of (7), and using the kernel of \(X\) directly proves the second.
C676 (5) with \(Y_D\) controls the omitted-zero logarithm from below by \(-h(W)\), including when the projected map vanishes.
Scaling by \(q\) adds exactly \(r_K(PX_D)\log q\) to this logarithm, and the compressed norm is at most \(\|X\|\).

Over the infinite cyclic subgroup, a nonzero minor of generic maximal rank bounds the product of the positive singular values from below almost everywhere.
The circle formula gives the determinant sign, with the zero matrix handled separately.
For the specified commuting representatives the projected inclusion has rational entries on the circle by inversion of a generically nonsingular Gram matrix, hence constant rank almost everywhere.
Its singular values are at most one, and multiplying by \(1-z\) adds that constant rank times a zero integral.
This gives the indicated improvement for the difference, while contractivity suffices for the identity.

**Two estimates at a site.**
For \(y=r_0K\) and \(J=r_0Kr_0^{-1}\), keeping the \(J\)-coefficients of \(B=U^*U\) keeps precisely the diagonal blocks on \(Jg\).
The block on \(Jr_0=y\) computes \(U_y^*U_y\) and each block has the same diagonal trace after functional calculus.
At \(x\) the possible input blocks \(Js^{-1}x\) coincide exactly when the corresponding \(sJ\) coincide.
Their number is \(l=|Sy|\) without any normality assumption.
Thus Cauchy–Schwarz gives \(B\le lB_0\).
The trace of the product of \(B\) with the positive difference of resolvents is nonnegative by cyclicity, and the resolvent of \(lB_0\) pairs equally with \(B\) and \(B_0\) by restriction to \(J\).
Integration yields the factor \(1/l\) before \(\mathrm t_G\log(I+lB_0)\), as needed.

For the other estimate the integral basis of the saturated lattice spans precisely the scalar stack image after extension to \(K\).
The logarithm of its Gram determinant is twice the logarithmic covolume.
On the stack image, the map adding translated blocks at each site has norm at most \(\sqrt{c_y}\) and rank at most \(b\).
Dropping nonnegative kernel heights in C676 (1) at both steps gives the stated bound, including the zero stack.
Submodularity applies after zero padding to a common output.
For \(U\ne0\) the denominator in (4) is positive, and the trace and norm are unchanged on passing to overgroups by decomposition on right cosets.
Taking \(D=\{K\}\) counts precisely the left translates meeting \(T\).

**Counting intermediate coordinates.**
Deleting unused pairs of row and site leaves a factorization through \(\sum_i|T_iD|\) coordinates at every prime power dividing \(q\).
For \(p^j\parallel q\) the first \(j\) losses of C663 sum to \(j(r_K(X_D)-r_{p,j}((X_D)_{(p^j)}))\).
All omitted losses are nonnegative, giving the sharper subtraction in (3) and hence its norm version.
A path has a unit triangular minor on the initial sites.
Elimination on a cycle of length \(l\), including \(l=1\), leaves the difference of one and the ordered product \(a_0^{-1}z^la_0\).
This element has infinite order in \(K\), so the cyclic difference has zero logarithm and rank one at every precision by C663 (2).
Disjoint components and the \(n\) copies give full column rank, as does the identity.

**Costs and perturbations.**
With \(K=\langle z\rangle\) at the identity site the deficit is at least \(\delta n\).
The loss \(b\log|S|/2\) is \(O(n)\), while the lower bound before division by \(|T|\) is \(\delta nm\log p\).
Applying the same estimates to the adjoint congruence uses \(z^{-1}\) and gives the height of the stack for \(V^*\), with \(\Phi(V^*)=\Phi(V)\).
The estimates are uniform over all lifts and changes of intermediate coordinates satisfying the support and width hypotheses.

In the Gram calculation \(Z^*Z\ge I\) since the inputs are retained.
The normalized stack is an isometry, so adjoining one wire increases the trace logarithm of the Gram matrix by at most \(\log 5\) for a signed sum of two unitary translates and \(\log 2\) for an output selection.
This works for repeated wires and in a trace-preserving finite extension.
There are at most \(n\) output selections for either factor.
The modular coefficient circuit uses signed binary additions with signs, copying and zero free.
Lifting these gates to the integers preserves the addition count, and recombining the prescribed labels costs only \(O(n)\) extra additions.
This argument gives no bound with arbitrary scalar multipliers free or with extra group labels surviving until reduction.

Choose \(\epsilon>0\) with \(2(1+C)\epsilon<c\), where \(\|A\|\le e^{Cm}\) by the size hypotheses and \(c\) is from (5).
If the spectral mass of \([e^{\epsilon m},\infty)\) were less than \(\epsilon n\), we would have \(\Phi(A)\le 2(1+C)\epsilon mn+O(n)\), impossible for large \(m\).
Intersecting the high spectral space with the kernel of the rank error retains dimension at least \(\epsilon n/2\).
Expansion there is still at least \(e^{\epsilon m}/2\) after the norm error, so the spectral space strictly below this latter threshold intersects it trivially.
Thus (9) still forces order \(mn\) additions for the perturbed operator.
This stability concerns lifted operators.
For C2484 a fixed field with width ratio below one gives \(n=e q_0(s_0m)^5\), and centered coefficients are bounded by \(p^m/2\).
The resulting order \(m^6\) lower bound and the stated stability follow.

**Inputs and limits.**
The fixed results below supply the required hypotheses and normalizations.
I checked the cited uses against their arguments and the recorded source treatments for [regular projections](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [circle logarithms](../literature/Den09/Yin_U001.md#mahler-measure) and [determinant multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms).
I found no missing source input at these interfaces and did not re-audit the original external proofs or the entire dependency chains.
This proof does not settle the cost of computing the divided residual directly or resolve the [A0006 v2 lower-bound questions](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2488_v1.md#statement) | Both coset bounds and refinements, expansion, fixed supports, both addition models, spectral tails, perturbations and specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2488_v1.md#argument) | Whole proof including (7)–(9), arbitrary subgroup compressions, path and cycle ranks, adjoints, lifting and stability. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence under the determinant sign, allowable projections, invariances and inequalities (1), (3) and (5). |
| [Finding](#finding) | [C566](../../claims/Yin_C_A0566_v1.md#decision-reviewed-abelian-primes) | Circle trace, integrability and logarithm of a nonzero integral Laurent polynomial, in particular the cyclic difference. |
| [Finding](#finding) | [C663](../../claims/Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Compatible Sylvester ranks and nonnegative summed losses in (1)–(2) for rectangular matrices and infinite-order differences. |
| [Finding](#finding) | [C2375](../../claims/Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Signed addition model and the Gram increment in the derivation of (8) with summed traces. |
| [Finding](#finding) | [C2484](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports, infinite-order central difference, existence and dimensions for the specialization at a fixed field. |
