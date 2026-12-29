---
author: Yin
---

# Independent review of spectral cuts and trimmed logarithmic means in C2279

## Finding

At 2026-12-29T07:04 UTC I independently checked for Yin the entire statement and argument selected by [C2279 v1, initial decision](../../claims/Yin_C_A2279_v1.md#decision-initial).
I was an isolated reviewing agent with no role in developing the proof.
I read the fixed proposal and then the five declared inputs at their points of use, without development discussions, author defenses or prior findings.

**The argument passes** with the positive integer moment parameter \(L\) of C2275 and C2263.
This convention is implicit in the proposal and matters for (1), since \(L=0\) would make its right side zero with no moment condition.
For \(L\ge1\) the fixed matrix size bounds both counts when \(N\) lies in a bounded range.

**Uniformity and localization.**
The free product is itself an allowed construction in C2276 and realizes the scalar free comparison in C2275 with the given traces.
The graph equations use bounded terminal rows and a fixed number of coordinates even for relative inverses, a scalar shift or passage to \(X^*X\).
Thus the free rank in C2275 is uniformly bounded.
The complement of its test at \(e^{2y}\) vanishes on the kernel and equals \(w(u-y)\) at singular value \(e^u\).
This gives C2279 (3) and (4) with the kernel limit and summed traces.
The two powers in C2276 give the two exponential tails by Markov's inequality.
The inequalities
\[
 G_\mu(y+H)-M e^{-2H}\le\mu((y,\infty))
 \le\mu([y,\infty))\le G_\mu(y-H)+M e^{-2H}
\]
hold with \(M\) the input dimension.
In each gap between the radius \(4H\) intervals the two endpoint counts in (5) have the same reference integer.
The total mass estimate handles the lower unbounded gap, including the empty reference law.
Even for coincident centers the \(m_j\) are nonincreasing, so the upper estimate at \(m_j+4H\) needs only the last \(r-j+1\) tail bounds and the lower estimate at \(m_j-4H\) only the first \(j\).
A common \(D\) larger than both error constants and \(K\) ensures (6) and keeps every trimmed interval within the actual positive mass.

**Spectral cuts.**
For \(T=X-cI\) the absolute integral of the scalar sign kernel is \(\pi/2\) at each nonzero spectral value and zero at zero.
This justifies integration against the finite spectral measure even for unbounded \(T\).
The trace norm estimate in C2275 (4) bounds the difference of the scaled traces on a set of length at most \(10H\operatorname{rk}(\widehat T)\).
Off that set the exceptional mass \(O(1/N)\) costs at most \(\pi/2\) per unit, while the other mass contributes only the kernel tail beyond distance \(H\).
For dimension \(d\), sign trace \(s\) and kernel mass \(z\), the strict and weak counts are \((d-s-z)/2\) and \((d-s+z)/2\).
The rank estimate therefore suffices at atoms as well.
Squaring a nonnegative singular threshold preserves each comparison for \(X^*X\), and negative singular thresholds give empty lower cuts.

**Logarithmic means.**
The removed mass is \(\operatorname{rk}(X)-r+2r\delta\), and normalization adds \(2r\delta\).
This gives the claimed total variation bound, with each retained unit now of mass one.
In (7) the common step for each pair of units cancels even across arbitrarily long gaps.
Integrating the two errors beyond \(5H\) costs \(O(e^{-2H}+e^{-5\alpha H/2}+e^{-5H})\) per pair.
Inside the union its length times the uniform bound gives \(O(H/N)\).
The tail at \(y\) in (8) uses the singular cut at \(e^y\), with normalization covered by the same total variation estimate.
The laws \(\rho\) and \(\hat\mu\) have finite first absolute moments by (6) and the free tails.
Tonelli's formula for the primitive is correct, and its correction to the positive part is absolutely continuous with derivative of \(L^1\) norm \(\log 2\).
Thus (8) controls the correction uniformly in the translate, including at atoms.
The resulting uniform error survives the infimum over \(b\) for each initial mass.
Splitting an atom at a quantile gives equality for interior masses, and integrability gives the two endpoint limits.
The stretched quantiles stay decreasing, so consecutive differences give (2).
There is no assertion on the logarithmic integral of discarded mass.

**Group applications and sources.**
Including the generators in the two cyclic markings preserves fixed sizes for any fixed expression in powers.
The centered Laurent polynomial test extends by separate normality as in C2263.
The required lengths satisfy \(2\lfloor m_j/8\rfloor\le m_j/4\) in C2261 and \(2L\le2L+1\) in C2266.
I found no missing substantive input in the proof.
I checked applicability of the cited results, without reauditing their proofs, external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2279 statement](../../claims/Yin_C_A2279_v1.md#statement) | Both kinds of cuts, trimmed means, all initial portions and power applications for positive integer \(L\). |
| [Finding](#finding) | [C2279 argument](../../claims/Yin_C_A2279_v1.md#argument) | Whole proof, including uniformity, degenerate ranks, atoms and each declared interface. |
| [Finding](#finding) | [C2275](../../claims/Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Graph size, kernel limit, test (3) and scaled resolvent (4). |
| [Finding](#finding) | [C2276](../../claims/Yin_C_A2276_v1.md#decision-reviewed-unit-powers) | Reference construction, integer rank and exponential tails from (1). |
| [Finding](#finding) | [C2263](../../claims/Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Affiliated graph equations and centered cyclic algebra test. |
| [Finding](#finding) | [C2261](../../claims/Yin_C_A2261_v1.md#decision-reviewed-free-restrictions) | Unrestricted powers in part 1 of the generating pair statement. |
| [Finding](#finding) | [C2266](../../claims/Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | Short power test in part 2. |
