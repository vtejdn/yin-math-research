---
author: Yin
---

# Independent review of the square sum of logarithmic gains

## Finding

At 2026-12-31T15:17 UTC an isolated agent for Yin, outside proof development, checked the full statement and argument of C2762 v1.
The reviewer received the fixed mathematical texts and the A0006 v2 contract without prior findings, proposer discussion or defenses.
I find the proof valid, with uniformity at fixed \(k,c\) as in (2).
The result gives equivalent tests for the lower bounds and sufficient conditions for their failure.
It leaves the outcome of those tests open.

The summed regular trace of \(I-\pi\) gives the rank \(k-\mathrm t\pi\).
Since \(\|A\|\le c\), replacing its zero singular part by the identity and dividing its positive singular part by \(c\) gives the injective contraction in (3), including \(X=I\) for \(A=0\).
On each right coset the closure of \(\operatorname{ran} A^*\) is \((\ker A)^\perp\).
No closedness of the range itself is needed.
After dividing the squared denominator by \(c^2\), the infimum over Hilbert columns \(w\) is therefore \(\|XPy\|^2\).
Only the finitely many occupied output cosets are needed, and boundedness of \(A^*\) permits finite approximation there.
The squared quotient for a complex \(y\) is a weighted average of those for its nonzero real and imaginary parts, since the operators commute with conjugation.
For a strict test one may thus choose a real \(y\), approximate the residual with a finite real \(w\), then approximate both by rationals on the same supports.
Common scaling preserves the ratio, and deleting any newly unused cosets of \(w\) only improves it.
This proves (4) without assuming an integral minimizer for any fixed \(y\).
For injective \(A\) the residual infimum is zero.

The Gram compression \(B\) has norm at most \(c^2\).
When its rank is \(r>0\), the absolute value of the lowest nonzero characteristic coefficient is the product of its \(r\) positive eigenvalues, hence at least one.
The smallest is at least \(c^{-2(r-1)}\).
Every vector in \(\ker B\) placed at the identity is killed by \(A\), so the self-adjoint compression of \(\pi\) fixes this subspace and preserves its orthogonal complement.
This proves (5) also at rank zero.
With \(U=[X^2]_1^{-1}X\), the identity coefficient of \(UX\) is exactly \(I\).
In C2761 (9) the other blocks then read only children, so the geometric sum terminates on \(Sy\) after power \(n\).
At \(q=1\) the weights give \(x_-=\sqrt l\) and \(x_*/x_-=(l+1)/l\).
In particular (10) gives
\[
 \|y\|\le (n+1)c^{2k}\rho^n\|XPy\|/\sqrt l,\qquad
 \rho=\big(1+(l+1)k(c^{2k}+1)^2/l\big)^{1/2}.
\]
This proves positivity of every denominator and the effective linear bound even at depth zero.

For \(t>0\), the strict test of C2761 (2) at depth at most \(n\) holds exactly when \(g_n>t\), even at a nonattained supremum.
The taper construction there makes \(N(t)\) finite.
For fixed \(u\ge1\) the inner region after exchanging the nonnegative integrals is \(0<t\le u\) with \(t<g_{\lfloor u-1\rfloor}\).
Integrating \(t/u^2\) gives (6).
On each unit interval the factor \(u/(n+1)\) lies between one and two, and the linear bound controls the loss from the cap after squaring.
In C2761 (3) the lower estimate uses the signed permutations with at most one type deleted, leaving a complete set for the diagonal average.
The upper estimate uses the spectral cutoff with squared error at most \(4p(t/2)\) when \(p(t/2)\le1/2\), and the cap suffices otherwise.
Thus the large-\(t\) thresholds are uniform here.
Integrating \(p\) gives \(-\mathrm t\log X\), since \(X\) is injective, and the initial intervals, shift and integrable exponential error cost only bounded additive terms.
This comparison works also for an infinite integral.

The block \(2^j\le n<2^{j+1}\) contributes between \(g_{2^j}^2/2^{j+2}\) and \(g_{2^{j+1}}^2/2^j\), with \(g_0\le g_1\) handling the omitted term.
Rounding a positive depth up to the next dyadic integer costs at most a factor two in its denominator, giving both failure criteria.
Uniform tests use one common coefficient bound \(c\), for example the maximum of one and the template norm before evaluation.
This choice keeps the rank term and comparison constants controlled by the original complexity.
Arbitrarily inflating \(c\) along a family would invalidate that inference even for \(A=1\), where \(g_0=\log^+(c/\sqrt{l+1})\).
The auxiliary free product preserves torsion-freeness by cyclic reduction.

Each finite set of depths permits independent approximation of all its suprema.
For a tested ratio \(R\), strict binary rounding gives \(0\le\log^+R-b\log 2\le\log 2\), including powers of two.
The squared error has summable dyadic weights, and \((a+d)^2\le2a^2+2d^2\) gives the claimed comparison with the added one.
Squaring the strict comparison uses integers only, and free product reduction and cancellation of reversed tree edges require finitely many group equality tests.
This verifies the finite comparisons without asserting decidability of the infinite bound.

For source coverage I checked the tree, depth estimates and parent recovery in C2761 at the uses above.
C1203 (9) and the residual projection in C2559 supply the cited precedent, with the distance and approximation argument justified here directly.
I found no missing substantive source input in this scope.
This finding covers C2762 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2762 statement](../../claims/Yin_C_A2762_v1.md#statement) | All hypotheses, tests, comparisons and failure criteria. |
| [Finding](#finding) | [C2762 argument](../../claims/Yin_C_A2762_v1.md#argument) | Whole proof, including kernel removal, effective constants and the infinite case. |
| [Finding](#finding) | [C2761 statement](../../claims/Yin_C_A2761_v1.md#statement) | Matrix and tree at unit weights, strict depth test and estimate (3). |
| [Finding](#finding) | [C2761 argument](../../claims/Yin_C_A2761_v1.md#argument) | Tree, construction, readings (9)–(10) and depth bounds used by C2762. |
| [Finding](#finding) | [C1203 compression](../../claims/Yin_C_A1203_v1.md#compression-of-the-squared-norm) | Kernel projection in (9). |
| [Finding](#finding) | [C2559 projection](../../claims/Yin_C_A2559_v1.md#upper-bound-by-graph-projections) | Projection of the scaled residual onto the kernel. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, group classes and complexity quantifiers only. |
