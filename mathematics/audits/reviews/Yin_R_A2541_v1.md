---
author: Yin
---

# Entropy through six coordinates and the two-factor determinant estimate

## Finding

At 2026-12-30T15:16 UTC I independently reviewed the full statement and argument of C2562 v1 for Yin.
I worked in a separate context outside proof development, with the fixed proof, the specified mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
No earlier findings, development discussion or author defenses informed this review.
I find the assertions proved, with a local equation-reference error in the uses of the line estimate.
The stronger estimate needed there is explicitly invoked in the paragraph immediately after (4).

### The two different logarithmic gains

The finite-system calculation in [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) applies with the initial ring \(\mathbb QJ\).
The relevant dimensions are differences of two integral nullities by the assumed rank condition over \(\overline{\mathbb Q}J\).
Rational cuts, intersections and closed coordinate images stay in the regular closure.
The quotient intersection dimension is the rank of the image in the first quotient minus its rank after the further quotient, so taking closures introduces no extra dimension.

I checked [C2421 (5)–(7)](../../claims/Yin_C_A2421_v1.md#subspaces-quotients-and-complements) with the summed trace and [C676, condition 2](../../claims/Yin_C_A0676_v1.md#statement).
An equality cut preserves the density on both pieces and the determinant factors.
Complementation uses the inverse metric by the Schur complement and preserves strictness by testing the orthogonal rational complement.
Scaling cancels since \(r=n\rho\).
The lower bound for the determinant-one infimum uses the nonpositive partial sums of the intersection increments minus \(\rho\) paired with the increasing corrected logarithms of the lattice pivots.
Thus the objective with penalty \(\varepsilon\log\operatorname{Tr}B\) has compact sublevels and its minimizers approach the unpenalized infimum in value by comparison with each fixed metric.
At such a minimizer the first variation gives \(|\operatorname{Tr}(E(P[B])L)|\le\varepsilon\|L\|\) for real traceless symmetric \(L\), which yields the stated convergence since the expectation is real symmetric of trace \(r\).
This argument works in size six.

In [C692 (7)](../../claims/Yin_C_A0692_v1.md#changing-the-inner-product) use the integral coordinate quotient in the adapted lattice basis.
The squared singular values on their positive support have mass \(b\) and sum \(\rho(n-l)+o(1)\).
The error in the sum is bounded by \((n-l)\|E(P[B])-\rho I\|\), independent of the moving plane.
Jensen on that support and subtraction of the doubled logarithm give exactly (4).

For \(l=1,\ a=0\) the displayed (4) alone gives \(r\log(n/(n-1))\).
For example, \(3\log(5/4)<\log(5/2)\).
The references to (4) for (5), the first cut of (6) and the last six-dimensional estimate should point to the stronger line case cited just below (4), [C2421 (9)](../../claims/Yin_C_A2421_v1.md#removing-one-short-direction).
Indeed, for the transformed unit direction \(w\), the doubled logarithm equals \(\tau\log(I-w^*P[B]w)\) by matching the nonzero spectra of the two compressions.
Disjointness excludes a kernel of this last positive operator, and the weighted height inequality ensures finiteness.
Jensen in the one-coordinate state gives the required upper bound \(\log(1-\rho)+o(1)\), uniformly in \(w\).
This justifies the line gain with the cited input already in the argument.

### The cuts and constants

The [Korkine–Zolotareff statement](../literature/KZ77/Yin_U001.md#kz77-u001) applies to the squared length at Gram determinant one, giving \(c\le 2^{3/5}\).
At rank three in dimension five, integrality and coprimality force strictness and the quotient intersection bounds \(1,1,2\).
Only a full rational line can violate density \(3/4\).
Its inverse image \(W\) has intersection rank one, with no rational line there, and subtracting one from the preimage bounds for dimensions three and four gives \(0,1\) for the residual rank-two quotient.
Thus the two pieces satisfy their respective scalar tests.
The primitive flag allows one lattice basis for both computations.
The logarithmic determinants of the second line and final quotient are \(u-\log c\) and \(-u\).
The line calculation therefore has coefficient \(1/3\) on \(u\), while the direct plane calculation has coefficient \(1/2-2/3=-1/6\) and gain \(2\log(10/9)\) by (4).
Weights \(1/3,2/3\) cancel \(u\) before passage to the limit, even with no control on its size.
The two cases give uniform bounds, so alternation causes no loss.

I checked Mordell's exponent and normalization on [Bacher, arXiv v2, page 1](../../literature/pdf/Bac08--arxiv-v2.pdf#page=1).
The local proof also suffices since the primitive dual vector gives layer spacing \(1/\|w\|\), section covolume \(\|w\|\) and squared minimum at most \(\gamma_5\gamma_6^{1/5}\) for the original lattice.
Hence \(\log c\le(3/4)\log 2\) in size six.
I accepted the stated five-dimensional theorem at the cited source-unit scope and checked the six-dimensional deduction directly, without auditing either original paper's proof.

For \(r=1,2,3\) in the strict six-dimensional case the preimage bounds are respectively \((0,0,0,0),(0,0,1,1),(0,1,1,2)\), all bounded termwise by \(rl/5\).
The five-dimensional loss is at most \((3r/20)\log 2\) before adding the line gain.
I evaluated the indicated rational series with its tail bound, using opposite endpoints for negative coefficients.
The two five-dimensional lower bounds exceed \(1.759619\) and \(1.752467\), respectively.
The three six-dimensional bounds exceed \(1.352766,1.949920,2.133630\), and the entropy targets are below \(1.351684,1.909543,2.079442\).
The [smaller-size bounds](../../claims/Yin_C_A2421_v1.md#statement), equality splits and duality cover the remaining cases, including zero and full ranks where both sides vanish.

### The determinant estimate and its scope

For [C692 (6)](../../claims/Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric), the complex scalar test implies the rational one.
The stable-metric induction uses the entropy estimate in the current size at an interior obstruction, and restrictions and quotients of smaller size on the boundary.
Subsequent flag blocks have size at most six.
No height extension to a larger group or higher-dimensional entropy estimate is required.

I checked the dimension dependence in the [C2421 stack argument](../../claims/Yin_C_A2421_v1.md#the-stack-with-private-variables), taking its private-block and free-sum identities as inputs.
With \(c_i=h_i(R_i)\), C676 (1) on the full domain gives \(\mathcal P(X_i)\ge c_i\), and C676 (5) with \(W=R_i,\ B=Y_iD\) gives \(\mathcal P(Z_iD)+c_i\ge h_i(\ker Z_iD)\).
The middle quotient in (12) involves only common coordinates.
For a flag prefix of dimension \(k\), let \(q_i\) be the two kernel intersection dimensions and \(\nu\) the joint nullity.
Then \(q_1+q_2-k\le\nu\) by the dimension formula and \(q_2\le k\).
In the integration of (12) the combined prefix contribution is \(k-q_2\ge0\) below \(\log s\) and \(k-q_1-q_2\ge-\nu\) between \(\log s\) and zero.
This gives \(\nu\log s\), precisely the kernel contribution to remove before decreasing \(s\) to zero.
The remaining limit is twice the omitted logarithm by monotone convergence applied to a finite upper bound minus the regularized logarithm.
The costs therefore enter once each with negative sign, independently of private sizes and kernels.
With zero common inputs the direct sum already gives the result.
I found no missing source for the direct uses checked here.
This review covers the application of the fixed inputs, without a new audit of their underlying proof chains or a completion finding for arbitrary matrices in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2562_v1.md#statement) | All groups, heights, metrics, ranks, scalar tests, constants and two-factor conclusions as stated. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2562_v1.md#argument) | Whole proof and direct input applications, including the sharper line estimate cited after (4) and the scope of the stack argument. |
