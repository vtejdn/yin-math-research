---
author: Yin
---
# Independent review of the two subtractions in C2966 v1

## Finding

At 2027-01-01T22:05 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2966_v1.md#statement) and [argument](../../claims/Yin_C_A2966_v1.md#argument) for Yin.
I was an isolated agent with no part in developing the proof.
I received the fixed mathematics and its cited inputs, without prior assessments, review findings or development discussion.
I find the argument valid, including the equivalence for the enlarged table under the sequence hypotheses of (3).

### Normalization and transport

The full cube factors with weight \(2^{-N}\), whereas the two constant paths carry weight \(1/2\) each.
The first log volume divided by \(N\) is therefore \(v_D((A+B)/2)\).
Congruence by \((A^{-1/2})^{\otimes N}\) in the second term removes exactly \(Nv_D(A)\) before division by \(N\).
In [C2961's scalar calculation](../../claims/Yin_C_A2961_v1.md#shifted-real-volumes), the \(D^N\) eigenvalue choices give independent sampling even when all factors coincide.
Exact transport gives \(B=L^*AL\), so the half log eigenvalues of the relative matrix have mean zero and absolute value at most \(H_n=\tfrac12\log(R/\kappa_n)\).
For their sum \(S_N\), the logarithm in \(2Nh_N\) lies between \(S_N\) and \(2(S_N)_+\).
Thus \(0\le 2Nh_N\le\mathbb E|S_N|\le\sqrt N H_n\), proving (2) at fixed precision.

The lattice quotient in [C2962](../../claims/Yin_C_A2962_v1.md#arithmetic-of-one-orthogonal) uses the same integer tensor lattice and divisor \(N(D')^N\) in both indices.
Since each test is a word of length at most three including inverses, [its simultaneous approximation](../../claims/Yin_C_A2962_v1.md#simultaneous-approximation) bounds the sum by \(9|\mathcal E|(N-1)C/D'\) with \(D'=bD\) and \(C\) independent of \(b\).
Repetition preserves the normalized eigenvalue laws, and perturbing each orthogonal by at most \(a\) changes each multiplication error by at most \(3a\).
For the [identity columns](../../claims/Yin_C_A2919_v1.md#finite-selections) of a word \(Q\), the word \(s^{-1}Q^{\oplus b}L'\) gives precisely \(W_s=s^{-1}W^{\oplus b}L'\) by the [allowed operations](../../claims/Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
This preserves balance and gives exact transport even if \(L'\) mixes copies.
The perturbation of \(B\) has norm at most \(2Ra\).
In one tensor position, \(C(u)\ge\kappa_n I\otimes Q_1\) for the weighted remaining product \(Q_1\) bounds the inverse sandwiched by \(I\otimes Q_1^{1/2}\) by \(1/\kappa_n\).
Normalized trace differentiation therefore costs at most \(Ra/\kappa_n\) per position, with the factor \(N\) canceled by averaging.
The single average costs at most \(Ra/(2\kappa_n)\), so choosing \(a\) first and then any sufficiently large allowed \(b\) works without small individual indices.

### Independent rates and the enlarged table

The powers forced to the identity form a subgroup by the triangle inequality and orthogonal invariance, including for varying dimensions.
For \(q=1\), \(\rho=\xi+\|L-I\|_{2,D}\to0\) gives \(\|B-A\|_{2,D}\le2R\rho\) by expanding the two compressions.
At shift \(t>0\) the same inverse estimate and normalized trace Cauchy–Schwarz bound either gain by \(R\rho/t\) in absolute value.
Balance applies separately to both words by [C2951 (9)](../../claims/Yin_C_A2951_v1.md#controlling-the-change-under-regularization), including the conjugated operator by traciality.
Each single volume increment is in \([0,\delta_n(t)]\).
Tensor monotonicity gives the upper bound in (4), while the scalar lower bound weights \(v_D(B)-v_D(A)\ge-R\rho/t-\delta_n(t)\) by the mean fraction of ones, as in [C2961](../../claims/Yin_C_A2961_v1.md#removing-the-shifts).
No rank or index assumption enters.

The decreasing regular joins converge strongly, so their log volumes converge at each positive shift by bounded continuous functional calculus.
Taking the infimum over shifts commutes with the infimum over \(n\), giving convergence also at zero shift.
For finite loss, \(\limsup |g_\Omega|\le v(K+tI)-v(K)\) for either family at each fixed \(t>0\), and decreasing \(t\) to zero makes both gains vanish.
For infinite loss the retained \(A\) path gives \(h_N\ge-(\log2)/(2N)\).
In the lower bound for \(d_{n,N}\), the cube estimate combines \(-v(K_n)-\delta_n(t)\) into \(-v(K_n+tI)\).
The [regular join](../../claims/Yin_C_A2951_v1.md#comparing-the-volumes) stays between \(-(\log2)/2\) and \((\log R)/2\) in volume by (5) there and \(J_n\le R I\).
Thus the lower limit is at least \(-(\log2)/2-v(K+tI)\), which diverges as \(t\downarrow0\).
The kernel contributes zero to \(v(K)\) because \(K\) equals the identity there.

The [original table group](../../claims/Yin_C_A2951_v1.md#a-fixed-table-of-products) is finitely presented and torsion-free, so [C2964](../../claims/Yin_C_A2964_v1.md#a-single-presentation) embeds it in \(V\).
The [added tests](../../claims/Yin_C_A2964_v1.md#uniform-tests-with-words-of-unbounded-length) apply to real orthogonals as unitaries and bound \(\|L-I\|_{2,D}^2\) by a fixed multiple of \(|\mathcal E|\epsilon^2\).
This proves \(q=1\) only for the enlarged table.
The trivial assignment with \(W_s=s^{-1}W\) supplies a sequence even with zero arithmetic difference.
For the [shear](../../claims/Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear), \(s\ne e\) still makes the commutator with the free generator have infinite order, giving the required join hypothesis.
Size \(2k\), coefficient sum \(\|B_0\|_{\ell^1}+2k\) and the logarithmic comparison within \(2k\log2\) are unchanged, with divergence simultaneous.
An upper bound \(E\) on one such limit gives \(\mathcal P_G(B_0)\ge-2k(E+\tfrac32\log2)\).
Conversely the upper join bound and \(\|Y\|\le\|Y\|_{\ell^1}\) give the reverse control, with uniformity imposed after the separate limits.
The extension stays fixed for fixed \(G\) and preserves torsion-freeness.
The equivalence itself supplies no bound or divergent example for the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

### Source scope

I found no missing source for the deductions in C2966.
I checked the cited mathematical interfaces as inputs, without independently recertifying the upstream proofs or auditing Task completion.
[Ope26k, p. 39, Theorem B.12](../../literature/pdf/Ope26k.pdf#page=39) discusses centering for the tensor product metric and serves only as motivation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2966_v1.md#statement) | All hypotheses, normalizations, amplification and limit quantifiers, enlarged table and determinant equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2966_v1.md#argument) | Whole proof, including both subtractions, simultaneous approximation, transport, shift removal, both loss cases and the cited group and shear interfaces. |
