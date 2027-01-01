---
author: Yin
---
# Worst binary tensor error and the two closing blocks

## Finding

At 2027-01-01T22:32 UTC an isolated agent for Yin, uninvolved in proof development, independently checked the full statement and argument of C2973 v1.
The reviewer used the fixed claim, the A0006 v2 contract and the cited mathematical inputs, without consulting assessments, prior reviews, development discussions or drafts.
I find both (1) and (2) proved at their stated scopes, including the estimate for the subtracted gain.

### Tensor orders and weights

In the [congruence calculation](../../claims/Yin_C_A2972_v1.md#tensor-mixtures-with-arbitrary-correlations) conjugation by the tensor power of \(A_0^{-1/2}\) subtracts \(N v(A_0)\) from the half trace logarithm.
The [trace differentiation proof](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) works for every bounded positive invertible congruence since the conjugation path stays between strictly positive scalar bounds.
The remaining factors use only the relative positive operator and the identity at each position, so the product trace gives independent scalar laws even for correlated path weights.
All scalar logarithms are bounded at fixed order for the two invertible pairs.

Replacing just one law and conditioning on the other positions leaves common coefficients \(\alpha,\beta\) with positive sum.
After cancellation of \(\frac12\log(\alpha+\beta)\), the change before division by \(N\) equals \(F_A-F_B\) at \(\beta/(\alpha+\beta)\), including either endpoint if one coefficient vanishes.
Thus the \(N\) changes cost at most the single supremum after normalization.
At each \(\theta\) the Bernoulli product distribution factors the two tensor sums and reproduces the single difference exactly, also for \(N=1\).
This proves equality without a conjugacy hypothesis.

### Uniform estimate and cyclic closure

For \(0<\theta\le1/2\), the derivative in \(x=(1-\theta)/\theta\) in (3) is nonpositive because the inverse difference is negative semidefinite and the trace pairs it with \(D\ge0\).
At \(x=1\), \(D+RI\le2RI\) gives the claimed upper bound.
Conjugating exchanges the two weights and replaces \(Z\) by \(Z^*\), preserving the midpoint volume.
At both endpoints the deficit is zero.
Since \(K_n\ge X\), the [regular join hypothesis](../../claims/Yin_C_A2966_v1.md#the-two-differences) gives a midpoint volume at least \(-\frac12\log2\) by monotonicity of the trace logarithm, adding a positive scalar and then decreasing it to zero if necessary.

The [finite realization](../../claims/Yin_C_A2972_v1.md#the-two-required-lists) applies at each fixed \(n\) to \(K_n^{1/2}s,K_n^{-1/2}\), whose first two log singular lists are negatives in reverse order.
The resulting geometric diagonal \(D\) and relative product give the required cell averages.
Both uniform approximations follow from convergence in \(L^1\) and the slope bound one for \(z\mapsto\frac12\log(1-\theta+\theta e^{2z})\).
For the reference function use weight \(t\) and \(z=\frac12\log R-\frac12\log a\).

Writing \(X\) now for the penultimate block, the two final blocks close the product by \(Y_*XP=I\), including \(P=I\) for \(q=2\).
All cyclic products are conjugate, and the conjugated block diagonal has one summand per outgoing block.
In the chosen singular vector bases the overlaps of the normalized sums with both bases are diagonal with entries \(\sqrt{(1+\alpha_i)/2}\).
Mapping their span to \(E\) therefore bounds both compressions from below, including coincident and orthogonal directions.
With \(D_E=D|_E\), the selected square for \(Z=X\) or \(Z=XP\) has diagonal blocks \(D_E^{1/2}\) and \(D_E^{1/2}P_E Z|_F\).
Its determinant modulus is at least \(\det(D_E)2^{-d/4}\).
Passing to its Gram matrix squares this bound, so after division by \(2d\) and scaling the Gram sum by \(1/2\) the loss is \((1/4+1/2)\log2\).
The midpoint volume for \(XP\) equals that for \(Y_*=(XP)^*\).
No symmetry at other weights is required.

The [opposite-order estimate](../../claims/Yin_C_A2967_v1.md#an-upper-bound-from-opposite-spectral-orders) bounds the regular midpoint volume above by the integral of \(\log a\) over the first half, exactly \(d^{-1}\log\det(D_E)\).
The two closing midpoint volumes are consequently at least \(-\frac54\log2\).
Each closing deficit and the regular deficit belong to the same interval \([0,\frac12\log R+\frac54\log2]\).
Subtracting deficits costs at most its length, and the reference functions differ uniformly by \(o(1)\).
The two exceptional blocks have total weight \(2/q\), yielding exactly the constant in (2).

### Realization, limits and source scope

At fixed \(d\), multiplication by any eigenvalue of the cyclic shift preserves the [limiting uniform root law](../../claims/Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label).
Matching in disjoint small arcs leaves a vanishing fraction unmatched, so the entire repeated table can be conjugated with arbitrarily small normalized square error at the distinguished label and unchanged product errors.
Tensoring the target shift with \(P_b\) leaves its relative singular list unchanged because the positive matrix has identity on this factor.
The [identity-column compression](../../claims/Yin_C_A2967_v1.md#balanced-selections-approximating-a-sorted-diagonal) works for sufficiently large even multiples \(d\) of \(m\), since the arithmetic and geometric cell means converge to the same bounded function almost everywhere.
Permuting repetitions and doubling the real compression give the corresponding approximation after realification, which doubles singular multiplicities while preserving normalized errors.
The [stability argument](../../claims/Yin_C_A2972_v1.md#stability-and-the-prescribed-table) applies throughout at fixed \(\kappa>0\).

After choosing the operator tolerance, the [dyadic transfer](../../claims/Yin_C_A2966_v1.md#the-simultaneous-dyadic-approximation) uses [C2962 (2)](../../claims/Yin_C_A2962_v1.md#simultaneous-approximation) for words of length at most three.
The bound \(9|\mathcal E|(N_0-1)C/D'\) vanishes with amplification and covers exactly the requested finite range of indices.
Taking \(W_s=s^{-1}WL'\) for the repeated selection and final dyadic label gives exact transport.
The real gain comparison holds at all orders by (1).
For the constant paths the independent log variables have mean zero by conjugacy and modulus at most \(\frac12\log(R/\kappa)\).
The weighted arithmetic-geometric mean and the maximum exponent bound the removed gain between zero and \(\mathbb E|\sum_i z_i|/(2N)\), giving the stated error by the variance bound.
One can choose \(N\) sufficiently large for each \(n\) before prescribing \(N_0\ge N\), without uniform invertibility as \(n\) increases.
The infinite-order case follows directly from [C2972](../../claims/Yin_C_A2972_v1.md#statement).

I found no missing source for this deduction.
I checked the cited upstream interfaces as given, including the finite realization and opposite-order inequalities at their recorded scopes, without independently auditing the original external theorems or the complete upstream proofs.
The result gives no decision on the [A0006 v2 lower bounds](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2973 v1 statement](../../claims/Yin_C_A2973_v1.md#statement) | All hypotheses and conclusions, including each tensor order, finite index range, subtracted gain and limiting choices. |
| [Finding](#finding) | [C2973 v1 argument](../../claims/Yin_C_A2973_v1.md#argument) | Whole proof, including both closing blocks, determinant estimates, source applicability and real dyadic realization. |
