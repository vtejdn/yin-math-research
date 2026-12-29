---
author: Yin
---

# Independent review of the moving interval estimate for free sums

## Finding

At 2026-12-29T13:28 UTC I independently checked the whole statement and argument of [C2335 through its initial decision](../../claims/Yin_C_A2335_v1.md#decision-initial), Git blob `98e852d183b82db57ba259e0e47dfbadc662e486`.
As an isolated agent outside proof development, I read the proposal, its specified mathematical inputs and the A0006 contract without proposer discussion or earlier review findings.
The proof establishes (1), (2), both asymptotic consequences and optimality of the order of the uniform error.
This finding concerns the free sum estimate alone and leaves the torsion-free determinant questions open.

For \(K\ge cI\), the congruence of \(I-D_i\) by \((I+K)^{-1/2}\) has norm at most \(1/m\).
Its support has the trace of \(p_i(0)\) by polar decomposition of \((I-D_i)^{1/2}(I+K)^{-1/2}\).
Thus the logarithmic loss is at most \(\mathrm t(p_i(0))\log(m/c)\), including when \(D_i\) has an atom at one.
The derivative of the identity trial function is \((x-c)/(x(1+x))\).
The minimum trial value after taking the trace is \(n\log m+nc\log(m/c)\), whose second term cancels exactly against the upper error in C2327 (1).

For selfadjoint \(A\) in the base, \(\mathrm t(A_+)=\sup_Q\mathrm t(QA)\) over base projections.
This proves monotonicity of \(b\) and allows the kernel average to be tested before taking the supremum.
Indeed, integrating the kernel from \(d\) to one gives \(u(1-d)/(u+d)\), with value one at zero.
Normality permits this spectral integration, and the strict cut at \(d\) does not affect the integral.
The convex bound at threshold \(c-u\) contributes at most \(\eta(0)\log(m)/c\) from \(\mathrm t(R_u)\).
The remaining nonnegative integral has weight at most \(\int_0^c(u+x)^{-2}\,du\le1/x\) by Tonelli.
The initial lower bounds on the inputs make \(b\) vanish eventually and justify norm convergence of \(\log(T+sI)\) as \(s\downarrow0\).
With the difference \(V(c)-V(s)\) in C2327 (2) this gives (4).

Clipping preserves amalgamated freeness and includes exactly the original strict cuts for \(0\le v<l\).
At \(v=l\) even the lower atom is excluded.
For \(A\le B\), the subspaces of \(B<r\) and \(A\ge r\) intersect trivially, so the former has trace at most that of \(A<r\).
Applying this comparison to \(T'\le e^aT+msI\) and integrating the counts up to \(m\) against \(dr/r\) gives the claimed positive logarithmic part since \(T'\le mI\).
At \(y=e^ax<1\) the contribution to \(\int_a^z f\) is \(-\log\max(y,s)\), including \(l\) at zero, and it vanishes for \(y\ge1\).
Hence \(y+ms\le(m+1)\max(y,s)\) costs at most \(f(a)\log((m+1)/m)\).
Comparing \(D_i\le T\) gives \(mf(a)\le\eta(a)\), accounting for the last term of \(C_m\).
For injective inputs normality gives \(\eta(a)\to0\), uniformly controlling the upper error for all finite \(z>a\).

Monotonicity bounds the integrated difference below by \((z-a)(f(z)-b(a))\).
After division by \(f(a)>0\) in (2), the error on the prescribed square-root interval tends to zero.
Under the deficit hypothesis, \(h=2C_mM/\delta\) gives \(f(a+h)\le f(a)/2\) eventually, including zero tails.
Monotonicity between steps gives exponent \((\log 2)/h\).

The negative limiting logarithm for the free projections ensures positive mass below some \(t<1\).
Choose \(t<e^{-l}<1\) and then \(m\epsilon+(1-\epsilon)t<e^{-l}\).
The raised projections are invertible and their small masses sum to \(c\) throughout the interval, giving zero excess.
Freeness over the direct sum base holds coordinatewise, and the identity component contributes nothing even at the initial cut.
Thus the positive integral and \(\eta(0)\) scale together as \(\alpha\downarrow0\).
Translation by scaling preserves this ratio as the starting point varies.

The cited inputs suffice at the stated scopes.
I checked the interfaces of the fixed Claims and used the FK52 finite-tracial adaptation in U001 (Git blob `91796c060438d12522b4e244e36c6a680c078e79`) with state \(\mathrm t/n\), multiplying the logarithmic identity by \(n\).
I did not re-audit the original article or the full dependency chains of the two Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2335_v1.md#statement) | All hypotheses, strict cuts, interval and pointwise bounds, optimal order and both tail implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2335_v1.md#argument) | Whole proof including the trace comparison, kernel integral, both cutoffs, iteration and example. |
| [Finding](#finding) | [C2327](../../claims/Yin_C_A2327_v1.md#decision-reviewed-sharp-intervals) | Trial error in (1), difference estimate in (2) and the limiting logarithm for the free projections. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic multiplicativity for the bounded invertible congruence with finite trace. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Spectral subspace comparison for strict thresholds, extended by trace scaling. |
