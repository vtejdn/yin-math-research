---
author: Yin
---

# Contraction under a cap and loss of rank in marked limits

## Finding

At 2026-12-22T22:24 UTC an isolated agent for Yin independently checked the full statement and argument of [C1320 v1](../../claims/Yin_C_A1320_v1.md#statement) as registered on 22 December 2026 at 22:22 UTC.
The reviewer had no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
No proposer discussion or prior verdict on this claim was supplied.
The review supports both estimates and all stated alternatives for a fixed integral template of width \(n\ge2\).
It gives no decision on the lower bounds asked for in A0006.

### Orbit estimates used in the comparison

I checked [C1319 (1)–(2)](../../claims/Yin_C_A1319_v1.md#infima-and-paths) directly from the 22:19 UTC argument of 22 December 2026, including the infimum over \(W\) for each fixed word in root mean square.
In the infinitesimal construction, inverse prefixes cost only a factor \(1+o(1)\) beyond an original prefix, and the commutator at \(\sqrt h\) multiplies the two first differences, leaving error \(o(h)\).
The rotations have unitary prefixes and conjugating by \(D\) costs at most two before the final inverse.
The displayed combination producing \(15E_{ij}\), translation conjugations and brackets therefore give the required off-diagonal entries and diagonal differences even for \(n=2\).
At most two boundary letters are forbidden, leaving at least two distinct choices for the free word and preventing cancellation in either orientation, including for a finite cyclic subgroup.
For the resulting free factors the orthogonal initial or final spaces bound the mean by \(2/\sqrt l\), which suffices for norm approximation of each nonidentity diagonal coefficient.
Only the sum of the identity coefficients must vanish.
In the repeated words the complete steps accumulate \(k\,o(1/k)\) times a bounded factor, and only the unfinished step incurs the prefix cost.

For \(V=I\) the regularized Gram matrix is strictly positive.
The determinant lower bound uses the trace divided by \(n\) and the trivial determinant contribution of every letter.
The correction moves the kernel to spectral value one, and projection of \(U-A^*W\) onto it gives \(\pi U\).
At fixed finite \(s\) the polynomial residuals in C1319 (5) converge to that projection in trace \(L^2\) before multiplication by the fixed word.
This suffices for the coefficient formula.
For the operator norm bound the corresponding \(T_l\) dominate \(T\), their regularized logarithmic traces converge, and \(B_l\) balances the approximating Gram matrix exactly.
Its logarithm lies in the real norm closure with trace zero.
The scalar power mean estimate on \(C^*\xi\) controls the entire path for \(C=I,F\), so norm approximation at fixed \(l\) gives the simultaneous prefix and endpoint bounds.
Dropping the regularizing row and decreasing its weight to zero gives the unrestricted infimum even at logarithmic determinant \(-\infty\).

### Cap and uniformity

Both cap conventions include the endpoint and the empty word is admissible.
The squared root mean square of the first stack is \(|F_GU|_2^2+e^{-2s}|U|_2^2\), giving (2) for all four norm choices.
With a root mean square objective the coefficient infimum is taken separately for each endpoint, leaving the chosen cap norm unchanged.
For (3) take \(d_G(s)<3d_*(s)/2\) approaching \(d_*(s)\).
Then the prefix estimate has slack at least \(e^s d_*(s)\ge1\) before the error, and the operator bounds imply both required bounds.

The first moment of \(T_G\) in normalized trace is at least \(1/n\) after all possible coefficient cancellations, including the case \(A_G=0\) where \(T_G=I\).
The integrand of the derivative is at least \(x/(K+1)\), hence taking infima preserves both increment bounds with the same \(c\).
At \(R=z(s)\) use (3) at \(s-(\log4)/c\) and (2) at \(s+(\log2)/c\).
Monotonicity and the Lipschitz bound give, for \(s\ge(\log4)/c\),
\[
 f(s)-\frac{\log4}{c}\ \le\ -\log M(z(s))
 \le f(s)+\frac{\log2}{c}+\tfrac12\log(4/3).
\]
Thus the constants and starting point are uniform in the family.
Since \(z\) covers a half-line, positivity follows for every finite cap.
Every finite word eventually qualifies, so the decreasing limit is the infimum of \(e^{\mathcal P_G(A_G)/n}\) over the family.

### Rank and exponent

Marked convergence fixes every word trace eventually.
The bounded-support part of [C726](../../claims/Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace) gives weak convergence for the singular values with total mass \(n\).
Writing \(q_i=n-\operatorname{rk}A_{G_i}\) and \(q_H=n-\operatorname{rk}A_H\), one obtains at a positive continuity point \(t\)
\[
 \limsup_i b_{G_i}(t)=q_H+b_H(t)-\liminf_i q_i.
\]
Conversely along the diagonal subsequence of near maximizers, the eventually trivial words form a normal subgroup and \(q_i\) converges.
For \(t_i\downarrow0\) the limiting value of \(q_i+b_{G_i}(t_i)\) is at most \(q_H+b_H(t)\) for every such \(t\), hence at most \(q_H\).
This verifies both directions of (4), allowing limits outside the family.

The truncated negative logarithm on positive singular values integrates to the stated integral of \(b_G\), with the kernel contributing zero after correction.
The smoothing and positive logarithm errors after normalization are bounded together by \(\tfrac12\log(2K)\).
The pointwise supremum of the tails is monotone, so its endpoint value and its average tend to the same \(D\).
This proves \(f(s)/s\to D/n\) without interchanging integration and supremum.
Constant sequences give \(D\ge0\), and the slope gives \(D/n\le1-c\).
Division by \(z(s)\) therefore gives the stated limit over all large caps.
At zero exponent \(e^{aR}M(R)\to\infty\) for each \(a>0\), and integral ranks make every positive loss at least one.

### Source scope

I checked the kernel and residual identities in [C1203 (8)–(9)](../../claims/Yin_C_A1203_v1.md#compression-of-the-squared-norm) and the right-coset decomposition in [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
The latter preserves the regular norm and the trace at the identity.
I accepted [FK52, Theorem 1 and Lemmas 2–3, pp. 522–524](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at the recorded invertible scope, checking that the traced derivative and polar decomposition apply to the normalized finite matrix trace.
I used [AP18, §2.2, pp. 31–34](../literature/AP18/readme.md#central-spectral-variables) for bounded spectral calculus under the normal trace.
These retained source inspections suffice for the uses here.
I did not re-audit the original source proofs.
[C1193](../../claims/Yin_C_A1193_v1.md#when-the-bound-controls-determinants) is a comparison only.
I found no missing substantive source input and did not assess the infinite-word assertions of C1319.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1320_v1.md#statement) | All four norm choices, both caps, the coefficient formula, uniform comparison, exponent and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1320_v1.md#argument) | Full proof including (2)–(4), the slope and the passage to the limit. |
| [Finding](#finding) | [C1319](../../claims/Yin_C_A1319_v1.md#infima-and-paths) | Both infima in (1), the individual root mean square residual, and (2) from the identity. |
| [Finding](#finding) | [C1319 proof](../../claims/Yin_C_A1319_v1.md#argument) | Infinitesimal words, averaging and determinant matching for these uses only. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#passage-to-an-arbitrary-limit-trace) | Moment convergence to weak convergence with common bounded support. |
