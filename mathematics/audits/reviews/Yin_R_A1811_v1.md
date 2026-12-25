---
author: Yin
---

# Independent exponents and an iterated logarithm in a singular tail

## Finding

At 2026-12-25T03:18 UTC I independently checked the full statement and argument of [C1848 v1](../../claims/Yin_C_A1848_v1.md#decision-initial), including the truncated moment in (2).
I had no role in developing the proof.
I read the fixed submission and its mathematical inputs in isolation, without proposer discussion, defenses or prior findings on this submission.
The argument establishes both conclusions given the transfer in [C1847 v1](../../claims/Yin_C_A1847_v1.md#decision-initial).
That input is open at the specified decision, so acceptance requires a resolved transfer with the same scope.
I found no gap in the deduction from it.

Write \(r_i=\|F_i(u_i,\cdot)\|_\infty^2/m_i\).
Independence of the two lists of auxiliary variables gives the product mean and product ratio, since the two essential suprema can be approached simultaneously on a set of positive conditional measure.
When \(m_1m_2\le d\), one mean is at most \(\sqrt d\) and the other ratio is bounded by \(1/4\).
For the half sum the ratio is at most \((m_1r_1+m_2r_2)/(m_1+m_2)\), and a mean at most \(d\) forces both original means to be at most \(2d\).
These bounds prove uniform decay and preserve the size bounds and positive means.
Finite iteration uses only finitely many independent circles and preserves almost sure definition and rationality over \(\mathbb Q\).

For (3), take any even \(k>1/\alpha\) in C1846 with \(j=-1\) and \(l=0\).
Substitution of \(t=e^x\) gives the base case, and \(S_n\ge0\).
The shift from \(x\) to \(x+\epsilon\) costs a limiting factor \(e^{-\alpha\epsilon}\), so the strict tail has the same equivalent.
In the truncated exponential moment the boundary term is \(O(x^{-1}(\log x)^{n-1})\), whereas the integral contributes \((\alpha c_n/n)(\log x)^n\) to leading order.
The same leading term holds at \(\epsilon x\) and \(x/2\) for fixed \(0<\epsilon<1/2\).
Thus under the exponential weight up to \(x/2\) the fraction above \(\epsilon x\) vanishes.

On either half of the convolution the argument of the remaining tail is at least \(x/2\), giving uniform relative error.
The factor \((1-s/x)^{-1}\) is bounded by two there and approaches one in weighted mean by the preceding estimate and then \(\epsilon\downarrow0\).
Also \(\log(x-s)/\log x\to1\) uniformly for \(0\le s\le x/2\).
After the normalization in the proof, the contributions are \(c_1\alpha c_n/n\) and \(c_n\alpha c_1\).
Both the possible double count at equality and the omitted region are bounded by the product of the two inclusive tails at \(x/2\), which is negligible even in the presence of atoms.
Adding the two contributions gives \(c_{n+1}=(n+1)c_1^{n+1}\alpha^n\).
Taking \(n=h+1\) and \(x=\log t\) gives (4), including \(h=0\).

For every permitted pair, choose an even integer \(k>1/\beta\) and an integer \(j>\gamma+1\).
Then \(1/k<\beta_1<\beta\) for all sufficiently large integers \(l\).
Both \(\beta_i\) lie in the finite extension \(K(\beta,\gamma)\) of the field in C1844.
The first logarithmic power is \(j-l(\beta_1-1/k)=\gamma+1\), and the second construction can use its own even \(k>1/\beta_2\).
For each normalized distribution on \([0,1]\), convergence at zero follows from positivity of the mean.
Monotonicity between mesh points and continuity of \(u^{\beta_i}\) give uniform convergence including both endpoints.
Independence then gives the stated integral against \(d(u^{\beta_1})\), with finite positive value even for \(\beta_1<1\).
The half sum contributes a factor \(2^\beta\) to the leading constant and preserves the two logarithmic powers \(\gamma,h\).

The resulting sublevel probability is regularly varying with exponent \(-\beta\).
The transfer applies to this one combined function with the same two-level form and fixed group.
Its multiplier \((1+\beta)A_\beta v_0^{1+\beta}\) is finite and positive by [C1843 (1)](../../claims/Yin_C_A1843_v1.md#statement).
For \(p=2+\beta\) the trace of \((W\wedge t)^p\) equals the integral of \(p v^{p-1}\tau\mathbf1_{\{W\ge v\}}\) from zero to \(t\), with endpoint choices immaterial under integration.
At \(\gamma=-1\) the substitution \(w=\log\log v\) on the tail gives \(pc\int w^h\,dw\) to leading order.
This diverges for every stated \(h\), so the bounded initial interval is negligible and the constant is \(pc/(h+1)\).

I checked C1846 at its [reviewed decision](../../claims/Yin_C_A1846_v1.md#decision-reviewed-prescribed-means), including the scope of [R1809](Yin_R_A1809_v1.md#finding), and checked the group, operator and transfer interface in the initial C1847 proposal.
I found no missing source input in the local argument.
This finding covers neither a separate audit of the transfer proof nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1848_v1.md#statement) | All independent exponent choices, the fixed group and two-level form, and the special moment asymptotic. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1848_v1.md#argument) | Closure of size estimates, both convolutions, parameter selection, transfer and truncation constant. |
| [Finding](#finding) | [C1846](../../claims/Yin_C_A1846_v1.md#decision-reviewed-prescribed-means) | Individual means, allowed parameters and uniform bounds in (1). |
| [Finding](#finding) | [C1847](../../claims/Yin_C_A1847_v1.md#decision-initial) | Fixed group, injective two-level output and applicability of (2) as a premise. |
| [Finding](#finding) | [C1844](../../claims/Yin_C_A1844_v1.md#definition-of-periods-and-the-fields-used-here) | Real period field and real elements algebraic over it. |
| [Finding](#finding) | [C1843](../../claims/Yin_C_A1843_v1.md#statement) | Finiteness and positivity of the factor in (1) for positive exponents. |
