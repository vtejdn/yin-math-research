---
author: Yin
---

# Singular values at successive orders and uniform regularization

## Finding

At 2026-12-20T08:27 UTC an isolated agent acting for Yin independently checked the full statement and argument of [C906](../../claims/Yin_C_A0906_v1.md#statement) in its [initial version of 2026-12-20T08:25 UTC](../../claims/Yin_C_A0906_v1.md#decision-initial).
The reviewer took no part in development and received the fixed claim, the applicable rules and instructions, access to the necessary dependencies and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
No proposer discussion, defense or earlier review of this claim entered the assessment.
The argument establishes the stated conclusions.
This is a result for each fixed curve, with the finite-order hypothesis (2) wherever imposed.
The review does not assess completion of the Task.

### Input trace and quantiles

In [C832](../../claims/Yin_C_A0832_v1.md#resolvents-and-slopes), the closed span of the outputs of the order \(j\) relation is the orthogonal complement of the two order \(j+1\) initial spaces.
The outputs include the whole vertical summand, and in the remaining space the orthogonal complement of the range is the kernel by self-adjointness.
Thus the zero spectral projection inside the graph space has input trace \(d_{j+1}\) and its positive complement has input trace \(d_j-d_{j+1}\).
At order one, projection kills the last coefficient multiplied by the initial dilation, leaving the dilation of \(\pi_{\ker L(0)^*}L'(0)\pi_{\ker L(0)}\).
Its input modulus counts each positive singular value once, also for rectangular matrices.

With the \(+i\) convention of C832 the positive test in (5) comes from the **negative** imaginary part on both sides.
For the dilation divided by \(\lambda h^j\), the input corner of that test is \((I+L(h)^*L(h)/(\lambda^2 h^{2j}))^{-1}\).
C832 applies at each fixed \(j,\lambda>0\) with the norm Taylor remainder, and the scaled limit resolvent vanishes outside the two initial spaces.
The input trace therefore assigns the missing \(n-d_j\) to infinity, where this test vanishes.
The test at zero has value one.
At \(j=0\) norm convergence gives the same formula with no mass at infinity.

Partial fractions and uniform limits give every power of \((1+s^2)^{-1}\) from the tests.
This coordinate identifies the compactified half-line with \([0,1]\), so interval polynomial approximation and the fixed total trace \(n\) suffice for weak convergence.
At a continuity point of the generalized inverse in \(I_j\), its value is positive and finite.
Failure of strict straddling arbitrarily close on the right would give a flat distribution at height \(u\) and a jump of the inverse.
Thresholds avoiding the countably many atoms thus squeeze the approximating quantiles even when the limit law has atoms.
The positive mass starts after \(d_{j+1}\), giving exactly the shift in (1).

### Signed integrals and both tails

The two limits in [C890](../../claims/Yin_C_A0890_v1.md#adjacent-orders) have slopes \(d_j\) at \(+\infty\) and \(d_{j+1}\) at \(-\infty\) in the logarithmic parameter.
When the adjacent constants are finite, comparison of the two column lengths at parameters separated by \(v\) bounds the change in each log quantile by \(|v|\).
This propagates finiteness before the subtraction of the integer-scale limits in [C886](../../claims/Yin_C_A0886_v1.md#a-finite-construction).
Integrating (5) on any finite parameter interval costs at most \(n\) per unit length.
After subtraction of the respective slopes the integrands, apart from the factor \(1/2\), are
\[
  \log\frac{1+e^{-2u}s^2}{1+s^2}\quad(u\ge0),\qquad
  \log\frac{1+e^{2u}s^{-2}}{1+s^{-2}}\quad(u\le0).
\]
Their negatives increase towards the respective ends.
Both limiting integrals are finite under the hypothesis, and the difference \(c_j-c_{j-1}\) has integrand \(\tfrac12\log((1+s^2)/(1+s^{-2}))=\log s\).
The starting value is \(P(L(0))\) by the fractional column at order \(1/2\).

The factors of \(W_j(h)\) are \(h\) times the successive right multipliers of C886 in their original order.
Their contraction bounds give \(\|W_j(h)-G_j\|\le jh\) for \(0<h\le1\) by telescoping.
Successive injectivity gives input support \(p_{j-1}\) of \(G_j\), with trace \(d_j\).
Finiteness of \(c_{j-1}=P(B_{j-1}(0))+P(G_j)\) implies integrability of \(-\log w\) on \((0,d_j)\) since \(G_j\) is a contraction and both terms are bounded above.

The decreasing quantile \(w\) uses the **unshifted** index \(u\) because the required bound concerns the full increasing quantile \(v_h(u)\), including the smaller scales and zeros.
For \(w(u)>4Ch\) the spectral subspace above \(w(u)/2\) has dimension at least \(u\).
The lower bound \(w(u)/4\) for \(W_j(h)\) on that subspace gives a closed right invariant image of the same dimension by polar decomposition.
The identity \(L(h)W_j(h)=h^jB_j(h)\) gives the bound \(4Ch^j/w(u)\) there, so [C448, (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applies.
For \(w(u)\le4Ch\), the inequality \(h^{-1}\le4C/w(u)\) gives the claimed alternative bound.
Together these yield the integrable majorant for the positive log parts, with order zero handled by boundedness.

Under (2), \(\sum_{j=0}^M j(d_j-d_{j+1})=b_M-M\beta\).
The positive parts converge in integral, and the total signed integral tends to the sum of the signed limits by the adjacent formulas.
Consequently the negative parts have converging integrals on the finite union.
Their minima with the integrable limiting negative part converge in integral by domination, proving \(L^1\) convergence there and on each interval.
This step uses the terminal residual and never subtracts two infinite values.

### Uniform errors and converse

Writing \(\Delta_{j,h}=\log(v_h/h^j)-\log q_j\) on \(I_j\), the error in (4) is at most \(\sum_j\int_{I_j}\min(1,|\Delta_{j,h}|)\,du\).
Indeed the derivative test in the logarithm of the singular value lies in \([0,1]\) and its Lipschitz constant is at most \(1/2\).
The exact zero mass contributes \(\beta\).
The bound tends to zero by domination even if some \(c_j=-\infty\).

Under condition 2 the error of replacing the positive quantiles in \(F_\epsilon\) is at most \(\sum_j\|\Delta_{j,h}\|_1\) for every \(\epsilon>0\), since the regularized scalar logarithm has derivative in \([0,1]\) in the log singular value.
At \(\alpha=l+1/2\), the coefficient removed is
\[
  \alpha\beta+\sum_{j=0}^M\min(j,\alpha)(d_j-d_{j+1})
       =b_l+\tfrac12 d_{l+1}.
\]
After removal the two integrands are \(\tfrac12\log(q_j^2+h^{2(\alpha-j)})\) for \(j\le l\) and \(\tfrac12\log(1+h^{2(j-\alpha)}q_j^2)\) otherwise.
The stated integrable bound applies to each, giving finite \(c_l\) by C886.
For (3) the order-zero positive term cancels, and the remaining intervals account for exactly \(d_1-\beta\) units of former zero mass.
Subtracting \(\log\epsilon\) per unit gives the positive logarithm in (3) with the same uniform error.
This includes empty intervals, complete kernel and \(M=0\).

### Dependencies and source scope

[C888](../../claims/Yin_C_A0888_v1.md#a-finite-order-calculation) supplies the punctured nullity and residual for its two analytic free models.
The error \(O(h^{\alpha/N-1})\) in its comparison of regularizations vanishes at \(\alpha=N+1/2\).
The [affine flag bound](../../claims/Yin_C_A0889_v1.md#the-order-and-its-first-step) gives \(d_{R+1}=\beta\) at free rank \(R\), including \(R=0\).
The plateau identity of C890 therefore gives the same residual at \(M=R\) for those affine perturbations.
The [Brownian realization](../../claims/Yin_C_A0887_v1.md#statement) identifies the joint law with the starting marks at time \(h^2\), as needed for singular measures at one time.
No pathwise assertion or uniformity over initial marks follows here.

I found no missing substantive source input at these uses.
I checked the existing source records for [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [triangular determinants](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) in C890, including the inherited trace weights and zero determinants, and the [Brownian time normalization](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) in C887.
This review uses the established dependency results at their indicated scopes and does not repeat the original literature proofs or the entire proof chains of the free models.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C906 statement](../../claims/Yin_C_A0906_v1.md#statement) | All graph measures, quantiles, the conditional finite criterion, both uniform limits and the free specializations. |
| [Finding](#finding) | [C906 argument](../../claims/Yin_C_A0906_v1.md#argument) | Entire proof including endpoint masses, adjacent constants, the ordered multipliers, both logarithmic tails and the converse. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Chain spaces, output orthogonality and integer resolvent limit on the input. |
| [Finding](#finding) | [C886](../../claims/Yin_C_A0886_v1.md#decision-reviewed-jet-constant) | Ordered divisions, singular comparison and integer and fractional column limits. |
| [Finding](#finding) | [C890](../../claims/Yin_C_A0890_v1.md#decision-reviewed-stable-constant) | Both adjacent limits, successive injectivity and the affine residual. |
| [Finding](#finding) | [C888](../../claims/Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) | Punctured nullity, finite order, terminal residual and single-time interpretation. |
