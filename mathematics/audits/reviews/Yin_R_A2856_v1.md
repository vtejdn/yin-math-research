---
author: Yin
---

# Review of translation differences for two real columns

## Finding

At 2027-01-01T03:44 UTC an isolated agent outside proof development independently checked the full statement and argument of C2867 v1.
The review used the contract and the specified parts of C2170 v2 listed below without prior findings or development discussion.
The argument establishes the stated estimates, including the example with the supplied wreath profile.
The weighted comparison leaves the finiteness of the weighted sum open for general signed trinomials and gives no conclusion on the full matrix contract.

For the three real products, write their ordered values as \(z\le y\le x\).
When \(z\le0\le x\), the two endpoints contribute \(x-z\) to the absolute sum and \(|y|\le x-z\).
Otherwise one may reverse the sign of the entire second triple and reorder, preserving both quantities under comparison.
With positive products the factors have matching signs at every index and no zero entry.
The two zero sums force the same exceptional index, whose product is \((a+b)(c+d)\) for positive magnitudes with \(ac=y,\ bd=z\).
The cross terms sum to at least \(2\sqrt{yz}\ge2z\), so this product is indeed the largest and \(2(x-z)\ge x+y+z\).

The adjoint evaluates \(f\) at \(a_i b\) with sign \(\sigma_i\).
The two signs in each uncorrected product cancel.
Subtracting the residuals changes just the first product by \(-\sigma_1r(b)g(a_1b)-\sigma_1s(b)f(a_1b)+r(b)s(b)\).
Its absolute sum is bounded by \(B\), with two incidences in the variation and one in the absolute sum.
Each translate contributes \(\|fg\|_1\), giving the factors \(3,3,6\) in (1).
The difference between the two nonidentity translates costs at most the sum of their differences from the identity.

The resolvents preserve reality, and expansion of the adjacent differences gives the four displayed products with the indicated signs.
For \(d=t/(1+t)\) the multiplier relating \(Q_{n+1}\) to \(Q_n\) lies in \([1/2,2]\), with both increments zero at \(d=0\).
Thus the signed inner product bounds the absolute product mass from below by \(\tau(Q_n^2)/2\), and Cauchy–Schwarz bounds it above by \(2\tau(Q_n^2)\).
Since \(0\le Q_n\le Z_n\) in the same functional calculus, the squared residual is at most \(1/[4(1+2^n)]\).
The weighted errors are summable, so the two comparisons on partial sums persist after adding a constant and passing to the limit.
At the chosen level \(l\), \(1-d\ge1/10\) and \(1/2<2^ld\le1\) give the claimed \(1/120\).
The squared geometric tails cost \(O(l+1)\) with weights and \(O(1)\) without them.
For \(0<t\le9\), \(\log(1/d)\) differs from \((-\log t)_+\) by at most \(\log 2\).
Termwise integration therefore respects the omitted atom, and trace cyclicity gives equal moments and hence equal compactly supported laws for \(TT^*\) and \(T^*T\).
Squaring singular values doubles the negative logarithmic loss.

At a good later scale the trace of the squared inverse for \(D\) is \(\psi+\psi'\ge\psi/2\).
The extra factor \((1-D)^2\) costs at most a factor of \(100\), and the earlier inverse dominates the later one pointwise on the spectrum.
These facts give the lower estimate with the residual bound, while each squared norm is at most its corresponding trace \(\psi\).
For the torsion-free wreath group the row has three distinct letters and \(E=1\) gives exactly this \(D\).
By C2170 v2 (4), strict decrease and continuity give level endpoints asymptotic to \((\pi/\sqrt6)2^{j/2}\) and \((\pi/\sqrt6)2^{(j+1)/2}\).
The integral of \(-\psi'/\psi\) between them is \(\log 2\), ensuring a good point for each large \(j\).
The error there is \(o(2^{-j})\), yielding the asserted two-sided order.
Integrability also follows since integrating \(\psi\) over nonnegative scales gives the spectral integral of \(\log(1+1/d)\), infinite at zero, and the profile has finite integral.
The final two triples have coordinatewise sum of squares equal to one, consistent with the stated limit on combining products.

For source scope, C2170 v2 (2) supplies a comparison with the single-column setting and (4) supplies the asymptotic used above.
Their proofs were outside this review.
The displayed reduction to \(D\) follows directly from \(I-D=(I+H)^{-1}\), so the background reference to L169 requires no additional premise.
I found no missing substantive input in the reviewed argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2867 v1 statement](../../claims/Yin_C_A2867_v1.md#statement) | All hypotheses, estimates and scope limits. |
| [Finding](#finding) | [C2867 v1 argument](../../claims/Yin_C_A2867_v1.md#argument) | Whole proof including the good scales and wreath example. |
| [Finding](#finding) | [C2170 v2 statement](../../claims/Yin_C_A2170_v2.md#statement) | Notation and applicability of (2) and (4) only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and scope comparison only. |
