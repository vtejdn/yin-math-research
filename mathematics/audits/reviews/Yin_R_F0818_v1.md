---
author: Yin
---

# Independent review of the sharp bounds for two local resonance tests

<a id="finding"></a>
## Universal bounds and sharpness

An isolated agent for Yin reviewed the complete [candidate of 2026-12-27T19:52](../../claims/Yin_C_F0814_v1.md#decision-uniform-resonances-candidate) on 2026-12-27T19:59 UTC.
The reviewer took no part in developing the proof and received the fixed candidate, its specified inputs and the review instructions without development discussion or previous findings.

**The proof establishes both universal criteria** as stated for each of \(b=4,8\) and each choice of local event.
I found no mathematical gap or outstanding correction at this scope.
The estimates apply uniformly to choices meeting the lower bound at the size under consideration.
The first size from which that bound holds may depend on the deterministic sequence.

### Count estimates

In either row the correction to \(u-a_0\) in (2) is eventually positive, so the corresponding probability comparison in the [configuration result](../../claims/Yin_C_F0813_v1.md#statement) applies.
The questions reduce respectively to \(T_n\to0\) and \(\sum_n J_n<\infty\), including the prescribed zeros on untested sizes and at forbidden parameters.
For the latter equivalence the multiplicative error is eventually at most \(1/2\) in absolute value and the additive error is summable.

For a positive count, \(s\ge\lambda/2\), \(s\le 400\ell/d+1\) and \(d\ge\lambda^2\) give \(\lambda=O(\ell^{1/3})\).
Also \(s=O(\ell^{1/3})\) and \(d\le 2\lambda^2\).
The three log errors from the falling factorial, the powers of \(d\) and the exponential cost are respectively \(O(s^2/n)\), \(O(sd/n)\) and \(O(sd^2/n)\), all \(o(1)\).
The trapezoidal estimate for \(\log(l!)\) retains the half logarithm with a bounded remainder because the second derivative on the \(j\)-th interval has modulus at most \(j^{-2}\).

For the two centers, the ordered choice with the smaller side first leaves a divisor of two only when the leaf counts agree.
The \(s-1\) independent edge signs give \(2^{s-1}\).
Writing \(v=i+j\), the logarithm before the occupation cost is therefore
\[
  \ell+(v+1)(2\log\lambda+\log 2)-\log(i!j!)+O(1).
\]
Here \(i,j=\lambda+\Delta/2\pm\sqrt{\lambda\Delta+\Delta^2/4}\).
The second-order remainder for \(x\log x\) is bounded in this range, and \(\tfrac12\log(ij)=\log\lambda\).
Subtracting \((v+1)\log\lambda-v+O(1)\) and then \(b\lambda^2(v+2)\) gives (4).
The coefficient of \(\Delta\) is eventually negative and the pair \(i=j=\lambda\) realizes \(\Delta=0\).

For the cycle, the two interchangeable triangle vertices contribute a divisor of two, against four positive-product sign patterns, two signs on the additional edge and \(2^k\) leaf signs.
There are \(s=k+4\) powers of \(p\), so no \(\ell\) remains.
After subtracting \((k+1/2)\log k-k\), the terms before the occupation cost are
\[
  (k+15/2)\log\lambda+k(1+\log4)+O(1)
\]
because \(k=\lambda/2\).
The cost \(b\lambda^2(k+4)\) gives (5).

### The correction and the integer sizes

With the constants of (6), the identity
\[
  t^3+at^2=(u+v)^3-\tfrac{a^2}{3}(u+v)+\tfrac{2a^3}{27},
  \qquad t=u-a/3+v
\]
leaves \(3u^2v\) as the sole unbounded contribution involving \(v\).
Since \(c_0=bh\), the \(u\log u\) terms cancel and the linear coefficient is \(h(C_0+ba^2/3-\alpha)\).
The shift in \(t\log t\) contributes \(-ha\log u/3\).
Thus the logarithmic coefficients are \(1/3-6b\beta\) and \(37/6-3b\beta/2\), with residuals \(-6b\omega(u)\) and \(-3b\omega(u)/2\) up to bounded error.

The tail Lipschitz constant of \(f(u)-u\) tends to zero, including the term \(\omega(u)/u^2\) by the Lipschitz and growth bounds.
Consequently \(u_t=f^{-1}(t)\) has gaps bounded above and away from zero at either spacing, and \(N_t=\exp(c_0u_t^3)\) has successive ratios tending to infinity.
Both proposed roundings of \(\lambda\) satisfy \(\lambda=u+O(1)\).
The smaller root gives \(d=2\lambda^2/(1+\sqrt{1-4\lambda^2/n})\sim u^2\), hence \(d<8\ell\) eventually.
The available size divided by \(u\) tends to \(800b\) or \(200b\), respectively, exceeding the required limits \(2\) and \(1/2\).

For P, eventual decrease of \(F_T\) bounds every positive count at the lower endpoint.
At \(n=\lfloor N_t\rfloor\) one has \(0\le u_t-u=O(1/(N_tu_t^2))\), so rounding up realizes every large integer \(t\) by one sequence.
If P holds, its balanced counts tend to zero, forcing the sum of the explicit terms in (6) to tend to \(-\infty\) along the \(u_t\).
This sum is Lipschitz, so bounded gaps give this same condition on the real tail.
The critical logarithmic coefficient is zero, giving \(\beta_0=1/(18b)\) and then exactly \(\omega(u)\to+\infty\).

For S, at most \(N_{2k}\) admissible sizes can contribute for a given \(2k\) on the tail.
Rounding up to an even integer attains that value throughout \([N_{2k}/2,N_{2k}]\), since \(0\le u_{2k}-u=O(u_{2k}^{-2})\).
These disjoint intervals contain order \(N_{2k}\) integers each, so the same sequence attains the upper sum up to constants.
Replacing \(u_{2k}\) by \(2k\) in the unbounded terms of (6) costs \(O(1)\) by Lipschitz continuity.
The linear term becomes \((\alpha_0-\alpha)k\), and the critical power is \(-1\), giving \(\beta_0=43/(9b)\).
At equality the resulting series is exactly (3) up to constant factors.
In both rows \(\omega=o(\log u)\) preserves the strict lexicographic comparisons.
For \(\omega=c'\log\log u\) the S series reduces to the integral test with logarithmic exponent \(3bc'/2\), including divergence at one.

### Scope and source completeness

A fixed positive slack above \(u-a_0\) absorbs all smaller corrections, while the failing constructions with \(\alpha<\alpha_0\) still satisfy the additive equality bound.
At \(d=u^2\), monotonicity on \(d\le n/2\) and \(\lambda=u-o(1)\) give sufficiency even at the leading coefficient.
The same failing constructions satisfy every strictly smaller positive leading coefficient since \(d/u^2\to1\).

Summability gives eventual absence for each coupling by the union bound on tails.
For the first model \(X_\Sigma=e_2\), so absence of \(A_n\) is (23) on tested sizes.
For the second model the component decomposition identifies absence of \(B_n\) with vanishing of (30) almost surely eventually on tested sizes.
If S fails, the constructed sequence for \(B_n\) has divergent probability sum.
Independence across sizes bounds the probability of avoiding all failures on any finite tail interval by the exponential of minus that partial sum.
This gives infinitely many obstructions for the specified ordinary axes and primary lists in the second model.
These statements leave necessity for weak convergence and the general coupling question open.

The fixed project results supply the probability and spectral implications at the scopes below.
I checked the interfaces and the normalization of the counts, taking the underlying configuration classification and spectral theorems as established inputs.
I found no missing substantive source for the new estimates, which use elementary calculations.
This finding covers the candidate proof and makes no separate assessment of the full proofs behind those inputs or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0814_v1.md#statement) | Both local events, both models, all three scales, endpoints and stated consequences. |
| [Finding](#finding) | [Count estimates](../../claims/Yin_C_F0814_v1.md#argument) | Exact normalizations, positive ranges, uniform errors, tree imbalance and single cycle. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0814_v1.md#expansion) | Cubic shifts and all unbounded terms in (6). |
| [Finding](#finding) | [Integer sizes](../../claims/Yin_C_F0814_v1.md#resonant) | Both necessity constructions, upper estimates and Lipschitz endpoint tests. |
| [Finding](#finding) | [Coarser bounds](../../claims/Yin_C_F0814_v1.md#simple) | Additive and degree comparisons in both directions. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Cross-size coupling question at the scope of these examples. |
| [Finding](#finding) | [Configurations](../../claims/Yin_C_F0813_v1.md#statement) | Definitions, windows, arithmetic constraints and probability comparisons (3)–(6). |
| [Finding](#finding) | [First model](../../claims/Yin_C_F0810_v1.md#exact) | All-site kernel test (23) and spectral sufficiency for (22). |
| [Finding](#finding) | [Second model](../../claims/Yin_C_F0811_v1.md#classify) | Eventual equivalence for (30) and spectral sufficiency for (29). |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_F0811_v1.md#failure) | Nonvanishing of (30) and failure of the specified first matching. |
