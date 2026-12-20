---
author: Yin
---

# Constant terms of regularized logarithms along matrix curves

## Finding

At 2026-12-20T06:58 UTC a separate agent for Yin independently checked the full statement and argument of C886 v1 at its initial decision of 2026-12-20T06:55 UTC.
The reviewer had no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the human requirements for this initial review.
The reviewer read the argument and its three cited passages directly, using the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope, without proposer discussion, defenses or prior findings on C886.

**Mathematical finding.**
The argument establishes (1)–(4) with the summed input trace, including the possible value \(-\infty\) in (2).
It gives a local expansion of the potential in A0009 and leaves the broader Task open.

For the quantile comparison, the spectral projection for \([0,s]\) for one modulus gives a subspace on which the other matrix has norm at most \(s+\eta\).
Projection onto the latter spectral subspace for \([0,s+\eta]\) is injective there by the strict inequality on its orthogonal complement, exactly as in C448 (4).
The two distribution inequalities give the claimed bound for the generalized inverses even at atoms.
These inverses push Lebesgue measure on \((0,n)\) to the respective singular measures, since the sublevel set at \(s\) has length \(\mu([0,s])\).

With \(a=\alpha/\theta\), \(D=\max(1,\|C_*\|)\) and \(w=\max(v,h^\theta)\), the two cases in the proof allow
\[
 c'=\min\{D^{1-a}/2,\ c[2(1+L)]^{-a}\}.
\]
In the first case \(w=v\) and \(v/2\ge D^{1-a}v^a/2\).
In the other case \(w^a\le[2(1+L)]^a h^\alpha\).
Integrating the two logarithmic bounds gives (4) with \(K=n\max\{-\log c',\log(1+L)\}\).
Injectivity removes the zero atom.
For a finite logarithm the negative parts are dominated by \(-\log c'+a\log^-(v)\), and the positive parts are uniformly bounded.
For a divergent logarithm the clipped integral decreases to \(-\infty\) by monotone convergence after subtraction from \(\log D\).
Both arguments apply along every sequence with arbitrary phases under the uniform estimates.

In C852 the truncated shift kills exactly the last coefficient on \(p_j\), and has a bounded inverse on its image after restricting to the orthogonal complement of this kernel.
A solution in that image has constant coefficient in \(I-p_j\), where \(B_{j+1}(0)\) agrees with the injective restriction of \(B_j(0)\).
The coefficient therefore vanishes, leaving precisely the shorter truncated kernel, also at length one with \(b_0=0\).
Iteration gives \(b_k=\sum_{j<k}\mathrm t(p_j)\).
The same restriction implies \(\operatorname{ran}p_{j+1}\cap\ker p_j=0\).
Thus \(p_0\cdots p_{k-1}\) acts injectively on \(\operatorname{ran}p_k\) by applying \(p_{k-1}\) first and continuing downwards.
This proves injectivity of both columns, with the empty product for \(k=0\).
Division shifts the coefficients on \(p_j\) down by one, so order \(k\) suffices even for \(p_k\).

For every fixed \(h>0\) in the proof the input Gram matrix \(H\) stays positive invertible.
Under right multiplication by \(\exp(tp)\), C832 applies to this square matrix and gives
\(\tfrac12\mathrm t(H^{-1}(pH+Hp))=\mathrm t(p)\) by cyclicity.
The dilation times are \(-\log h\) and, when needed, \(-r\log h\), giving exactly the subtraction in (2).
Every multiplier expands norms weakly, preserving the bound \(\lambda h^\alpha\).
The bottom phase cancels \(z^{-k}\) up to \(h^{-k}\) without changing the order of factors.
For \(r=0\) the error is \(O(h)\) with \(1\le\alpha\).
For \(r>0\) the extra dilation gives errors \(O(h^{1-r})\) above and \(O(h^r)\) below, uniformly in angle, so \(\theta=\min(r,1-r)\le\alpha\) works.
Only in this latter calculation is the bottom restricted to \(p_k\).
The limiting Gram matrix then splits over \(I-p_k\) and \(p_k\), giving (3) with the original trace restricted to the corner.
Bounded positive logarithmic parts preclude any indeterminate sum, including for an empty corner or for \(k=0\).

For a polynomial \(Q\) in \(z\), the quantile estimate before division bounds the absolute change in \(F_{\lambda h^\alpha}\) by \(n\|A(z)-Q(z)\|/(2\lambda h^\alpha)\).
The complex clause uses \(o(|z|^\alpha)\) in norm as \(z\to0\) through all directions, and the real clause uses \(o(h^\alpha)\) for a polynomial in positive real \(h\).
Terms of degree above \(k\) satisfy this bound automatically.
A remainder only of order \(O(h^\alpha)\) would not ensure the stated constant.

**Source check.**
The three linked arguments give the needed comparison, recurrence and derivative directly in the finite tracial setting.
I found no missing substantive source input.
The group case cited for comparison in C448 plays no role here.
This finding covers the cited steps at their precise uses, without a new audit of the other results in those claims or of external literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0886_v1.md#statement) | All orders, rectangular columns, extended logarithms, finite expansions and the quantitative perturbation assertion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0886_v1.md#argument) | Whole proof of (1)–(4), including the ordered projection product, uniformity in angle and remainder estimates. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Comparison (4) for spectral subspaces of the two input moduli. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#a-column-that-measures-every-order) | Holomorphic right division, truncated shift, nullity recurrence and projection injectivity. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) | Traced logarithm derivative on invertible Gram matrices for both dilation steps. |
