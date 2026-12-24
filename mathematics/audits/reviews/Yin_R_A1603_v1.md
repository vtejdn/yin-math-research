---
author: Yin
---
# Inverse moments of determinantal column samples

## Finding

At 2026-12-24T11:37 UTC I found the full statement and argument of [C1643 v1](../../claims/Yin_C_A1643_v1.md#decision-initial) correct, including (1)–(5).
I was the independent reviewing agent and took no part in developing the proof.
I first read the fixed proposal through its initial decision, then checked the mathematical inputs at their uses and the two cited finite formulas.
The isolated review excluded development discussions, defenses and prior findings on this proposal.
It covers the stated application to the increasing selections at each finite scale, without reassessing the other conclusions of the supporting claims or any Task.

### Inverse forms and exterior powers

The [pattern formula](../../claims/Yin_C_A1631_v1.md#finite-probabilities) uses columns, so left multiplication by \(1+B\) indeed leaves identity columns outside \(S\).
In the generating polynomial the selected columns \(b\) force the principal index set \(b\), and choosing the specified variable in each column gives \(\det Z_S[b,a]\) with no factorial or extra sign.
This tests off-diagonal as well as principal minors.
In the singular limit the omitted summands are positive operators in every exterior degree, and every retained inverse converges on its fixed selected space.
For example, \(B=\operatorname{diag}(b,0)\), \(b>0\), gives mean \(\operatorname{diag}((1+b)^{-1},0)\), so equality on the entire space can fail.

The bound \(1-K\ge(1+\|T\|^2)^{-1}1\) justifies the compressed inverse, and elimination of the complement subtracts a positive term from \(A[F,F]\).
The sampled finite block of \(B_F\) is invertible almost surely by its own determinant weights.
Passing to \(A[S,S]\) decreases its inverse.
Tensor telescoping preserves this order, and restriction to alternating tensors on \(C\) gives exactly the exterior power of the compression.

The increasing suprema use a dense union of test spaces, and regularization recovers the reciprocal spectral integral, including any component at zero.
For fixed \(x\) the upper bounds converge by strong convergence of the coordinate cutoffs.
This gives a bounded mean by polarization and almost sure finiteness for each fixed vector.
Countably many finite diagonal limits suffice for simultaneous finiteness on finitely supported vectors, since positive matrix increments have off-diagonal entries bounded by the geometric mean of their diagonal entries.
Consequently the finite exterior matrices converge increasingly and monotone integration applies to their quadratic forms.
For \(x=T^*u\) the supremum is \(\|u\|^2-\operatorname{dist}(u,\operatorname{ran}TE)^2\), which verifies (2) even for a nonclosed range.

### Stationarity and scaling

Finite patterns and exhaustion-independent limits give measurable covariant conditional means.
Finiteness on the coordinate vectors excludes every nonzero kernel vector in \(E\).
Thus polar decomposition equates the summed root traces of \(Q_E\) and \(E\), both equal to \(d\).
By cyclicity the upper bound in (2) has this same trace.
Stationarity and positivity then force the conditional difference to vanish, since every root diagonal has zero expectation.
For \(D=1-K-M\ge0\), the identity \(TDT^*=0\) gives \(D^{1/2}T^*=0\) and hence \(DP=0\).
The trace on \(P\) contributes \(r-d\) to \(\mathrm t(M)\), and the complement contributes between zero and \(n-r\).
Monotone integration of the reciprocal at the selected roots gives precisely this unnormalized trace, even without any logarithmic integrability hypothesis on \(T\).

The [graph projection](../../claims/Yin_C_A1633_v1.md#restricting-the-graph) has input block \((1+e^x A)^{-1}\), which is complemented for the column selection.
The [increasing family](../../claims/Yin_C_A1642_v1.md#two-ordered-sampling-steps) gives this marginal at \(u=d(x)\) for \(r>0\), including dimensions obtained by right limits.
On the spectral subspace of \(|TE_{d(x)}|\) for \((0,s]\), the inverse of the scaled Gram operator is bounded below by \(e^{-x}s^{-2}\), giving the count in (5).
The residual follows from \(A-A(1+A)^{-1}A=K\) and rescales by \(e^{-x}\).
The empty sample works for \(T=0\), and adjunction exchanges input and output types, giving \(m-d(x)\) in the row count.

### Source verification

I checked the finite real positive definite identity at \(\alpha=1\) in [Mutný, Dereziński and Krause, Theorem 1 (6)](../../literature/pdf/MDK20.pdf#page=4) and [Fanuel, Schreurs and Suykens, Theorem 1, first formula](../../literature/pdf/FSS21--arxiv-v1.pdf#page=6).
Their padded pseudoinverse and coordinate inclusion conventions both give \(Z_S\) under the indicated determinant weights.
Remark 1 immediately following the first theorem also states the finite semidefinite inequality for \(j=1\), an additional attribution for that special case.
These comparisons supply no premise of the local determinant proof.
I checked the source statements and conventions only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1643_v1.md#statement) | All quantifiers, inverse form domains, conditional identities and inequalities (1)–(5), including the injective, zero and adjoint cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1643_v1.md#argument) | Whole proof from the finite polynomial through the exhaustion, trace equality, residual and scaled count. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Pattern determinants, restriction, countable construction and covariance of the conditional law. |
| [Finding](#finding) | [C1633](../../claims/Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Complemented graph marginal at finite scale and its trace. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#statement) | Stationary background and conditional law conventions only. |
| [Finding](#finding) | [C1642](../../claims/Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Conditional graph law at each prescribed interior dimension and the two marginal selections. |
| [Finding](#finding) | [Mutný, Dereziński and Krause](../literature/MDK20/readme.md#yin) | Determinant weights, Theorem 1 (6) and adjacent Remark 1 at unit scale. |
| [Finding](#finding) | [Fanuel, Schreurs and Suykens](../literature/FSS21/readme.md#yin) | Preprint v1, first identity in Theorem 1 and its sampling convention at unit scale. |
