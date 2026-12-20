---
author: Yin
---

# Free circular and semicircular sums, the saddle point and the determinant

## Finding

At 2026-12-20T06:02 UTC, an isolated reviewing agent for Yin inspected the full [statement](../../claims/Yin_C_A0874_v1.md#statement) and [argument](../../claims/Yin_C_A0874_v1.md#argument) at the initial open decision of 2026-12-20T05:58 UTC.
The reviewer had no role in proof development and received the claim, its mathematical inputs, the applicable rules and the assigned scope.
The reviewer checked the claim and the cited interfaces, consulted [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope and verified the source passages below.
No proposer discussion, defense or earlier review of this claim entered the assessment.

**Mathematical verdict.**
The argument establishes (1)–(5), the characterization of equality for the positive-scale comparison and the example of an injective sum with zero determinant.
The example establishes nonattainment of both two-variable infima in (5).
The sentence about attainment requires this scope qualification if read as a separate assertion about each infimum.

For the displayed \(d=1\) example, \(\log\eta(V)=-2/x+\log V\) with \(\log V\) bounded.
Thus \(\Delta(\eta(V))/\Delta(V)=0\) for **every** \(V\in\mathcal D\), so the one-variable infimum is attained.
Both two-variable quotients have positive numerator \(\int UV\exp(-2/x)\,dx\) and positive denominator, yet their infima are zero by (5).
There is therefore no guarantee of simultaneous attainment.
The submitted proof leaves a separate assertion of possible nonattainment of the one-variable infimum unsupported.
The injectivity assertion is valid since both tensor factors have full support for their absolute values, the second by the identity-coefficient case of the already proved (5).

### Checks of the argument

In each noncrossing pairing the first matched interval has even interior length.
In \(L_n\) its contribution before the suffix is \(\lambda_i a_i R_k a_i^*\), and in \(R_n\) it is \(\lambda_i a_i^* L_k a_i\).
This accounts for both orders and uses only the scalar law in the second tensor factor.
The power series converge in norm for \(t\|D\|^2<1\), and norm analyticity and the resolvent lower bound extend the equations and permit inversion at every positive \(t\).
The positive moments extracted from the logarithm determine the law of \(D^*D\) on a bounded interval with total mass one, hence also the singular law including its zero atom.

In [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) the trace derivative follows by cyclicity in the locally convergent rescaled logarithm series.
At matrix size one it gives the two gradients \(I-X^{-1}+t\eta(Y)\) and \(I-Y^{-1}+t\eta^*(X)\) with the stated trace.
On the prescribed paths the logarithmic trace slopes are \(\tau H,\tau K\).
The mixed term is \(\tau(B^*e^{sH}Be^{sK})\), whose second derivative is the squared norm of \((L_H+R_K)e^{s(L_H+R_K)/2}B\).
Faithfulness makes the sum of the linear trace terms strictly convex along every nonconstant path.
All endpoints in the cone are connected by such paths, so the resolvent solution supplies the unique minimum.
Differentiating its value leaves \(\tau(X\eta(Y))=\tau(Y\eta^*(X))=\tau(I-Y)/t\), exactly the spectral derivative at fixed weights.
The zero limits fix the additive constant.

At a simplex boundary the two bounds on the directional quotient converge to the same slope by norm continuity of the resolvents, even for an entering zero weight.
The vertex slopes are nonpositive with weighted mean zero, giving equality at all active indices.
Any other minimizer of the maximum would also minimize the weighted objective, so every maximizing vector gives the same unique minimizing pair.
For the meet \(p\), trace subadditivity for joins bounds the complement by \(2\delta+2\delta\).
Monotonicity of each traced mixed term in each positive argument gives \(4b_i(X,Y)\ge\tau(pa_i p a_i^*)=\|pa_ip\|_2^2\).
If all coefficients vanish the pair is \((I,I)\), \(\delta=0\) and \(p=I\).

The integral of \(\log(D^*D+t^{-1}I)\) decreases from a finite upper bound for \(t\ge1\) to \(2\log\Delta(D)\), possibly \(-\infty\).
The two scaled logarithms cancel the subtracted \(\log t\) because \(\tau(I)=1\).
In (6) taking the infimum in \(t\) removes precisely the positive trace remainder.
Adding \(\epsilon\tau(U)\) for fixed \(V\) and interchanging infima gives the \(U\)-infimum via \(B+\epsilon I\), \(B=\eta(V)\), even for a nonintegrable logarithm.
This leaves \(-1+\tau\log B-\tau\log V\).
Scalar optimization instead contributes \(\inf_{r>0}(rb-\log r)=1+\log b\), also valid for \(b=0\) in the extended sense.
Both constants give the factor \(\mathrm e\) in (5).
Compactness of the simplex and the nested closed superlevel sets justify taking the maximum through the decreasing limit, including the case when every determinant vanishes.
The scalar optimization applies unchanged to the maximum of the mixed terms by positive homogeneity.

The traced logarithm under congruence by an invertible \(a\) has the claimed constant shift by the same derivative formula and polar decomposition.
Strict scalar Jensen equality and faithfulness force \(U,V\) scalar in the equality case, since each trace excess and every weighted mixed excess is nonnegative.
Then each active \(a_i a_i^*\) is scalar of determinant one, hence the identity.
Invertibility gives unitarity, and the converse follows from both covariance maps fixing the identity.
No equality condition on inactive coefficients is needed beyond the original hypotheses.

### Source coverage and limits

The retained NS06 edition confirms Proposition 11.4, Theorem 11.16, Definition 11.22 and Example 11.23 on printed pp. 175–176, 183 and 187, and (14.5) on p. 228.
These give the moment expansion, mixed vanishing, the two circular covariances of value one and the equal-index semicircular pairing rule with scalar insertions.
I accept these textbook inputs at statement and applicability level.

In MS24, arXiv:2406.15922v1, Lemma 3.5(ii) and Remark 3.6 on p. 12 confirm the finite-matrix covariance comparison.
The finite-matrix semicircular case of the first equality in (5) also recovers [MS24, Definition 1.1 and Theorem 1.2](../literature/MS24/Yin_U003.md#exact-statement) on p. 3.
With coefficients \(\sqrt{\lambda_i}a_i\) and normalized matrix trace, rescaling \(V\) to ordinary determinant one identifies the first infimum with \(\operatorname{cap}(\eta_\lambda)^{1/m}\) at size \(m\).
This identifies the known special case for attribution.
The general proof uses the local variational argument throughout.
I checked the cited primary pages without reauditing the source proofs.
This finding covers the centered sums with state normalization and the zero-inclusive determinant, with no completion assessment of A0009 or claim about its omitted-zero potential.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0874_v1.md#statement) | All hypotheses and conclusions, including the precise nonattainment qualification above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0874_v1.md#argument) | Entire proof, both families, saddle point, projection, determinant limits, example and equality test. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) | Traced logarithm derivative at positive bounded invertibles. |
| [Finding](#finding) | [NS06 U003](../literature/NS06/Yin_U003.md#inspected-passages) | Free circular cumulants and scalar pairing normalization. |
| [Finding](#finding) | [NS06 U004](../literature/NS06/Yin_U004.md#inspected-mathematical-input) | Standard semicircular moments with scalar insertions. |
| [Finding](#finding) | [MS24 U002](../literature/MS24/Yin_U002.md#covariance-and-hermitization) | Finite-matrix covariance pair and alternating products as comparison. |
| [Finding](#finding) | [MS24 U003](../literature/MS24/Yin_U003.md#exact-statement) | Attribution and normalization of the finite-matrix semicircular specialization only. |
