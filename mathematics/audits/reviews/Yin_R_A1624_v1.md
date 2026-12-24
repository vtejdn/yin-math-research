---
author: Yin
---
# Spectral tails after thinning and optimal exponents on the integers

## Finding

At 2026-12-24T13:05 UTC I independently checked the full [C1664 proposal](../../claims/Yin_C_A1664_v1.md#decision-initial) of 13:03 UTC for Yin.
I had no role in developing the proof.
I read the statement and argument in isolation, then checked the mathematical prerequisites at their invoked scopes.
I received no development discussion, author defense or prior review of this proposal.

**The argument proves the stated estimates and optimality.**
The cited [initial decision of C1663](../../claims/Yin_C_A1663_v1.md#decision-initial) is open, so I checked its comparison for \(p>1\) directly.
Any acceptance relying on a proved C1663 should select the applicable proved decision for that same argument.

### Transfer of moments

At positive shift the inverse on the selected domain has uniform positive lower and finite upper bounds.
The [expected root trace](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) counts all types without conditioning on retention.
In [C1663](../../claims/Yin_C_A1663_v1.md#coupling-and-deleting-a-thin-set), deleting a fraction \(z\) gives the displayed Schur complement by multiplication, with positive difference of trace rank at most \(ntz\).
Comparison of upper spectral subspaces on the kernel of this difference gives the asserted Lipschitz bound at fixed shift.
The off-diagonal squared norm in the deleted corner gains \(z^2\) by independence, so the inverse difference formula and the square root of the corner trace give an \(O(z^{3/2})\) trace norm error.
The [power comparison](../../claims/Yin_C_A1663_v1.md#powers-above-one) follows from the convergent integral for \(1<p<2\) and scalar convexity on spectral slices for \(p\ge2\).
The two Hölder estimates then give \(tF_p'\ge F_p^{1+a}M_p^{-a}\), \(a=1/(p-1)\).
Integrating with \(M_p(t)/t\le M_p(y)/y\) gives the stated factor \(r(1-r^a)^{-1/a}\), \(r=x/y\).
Monotone convergence retains any kernel mass in the limit.

In C1664 exponential integrability follows by integrating the tail of \(V_i^\nu\).
The maximum of \(t^p e^{-ct^\nu/2}\) occurs at \(t^\nu=2p/(c\nu)\), and \(1-r^a\ge a(1-r)\) for \(p\ge2\).
Thus \(s^pF_p(x)\le (C_2sp^{1+1/\nu})^p\), at most \(2^{-p}\) for the proposed real order.
The finite corner trace handles larger \(s\) and all lower orders once a higher inverse moment is finite.

For the [free sum](../../claims/Yin_C_A1658_v1.md#statement), extension by zero multiplies the conditional tail and moments at \(y\) by \(y\).
The strict inequality \(x<q_*\) leaves room for \(x<y<q_*\) in C1662.
In [the smooth construction](../../claims/Yin_C_A1654_v1.md#half-circles-and-injectivity), both cyclic factors are torsion-free and positivity on exactly a half circle gives support traces \(1/2,1/2\), hence [\(q_*=1\)](../../claims/Yin_C_A1660_v1.md#statement).
At full retention the mass at energies at most \(e^{-j^2}\) is at least \(1/(4\pi j)\), forcing logarithmic divergence.

### Sharp examples

Each interpolation interval contains \(N+1\) sites, and the nodes have separation at least \(N\) and size at most \((2k+1)N\).
This gives both the failure estimate and bounded interpolation coefficients.
The vanishing moments give order \(k\) at zero, and integrating \(N^{2k}\theta^{2k-2d}\) below \(1/N\) and \(\theta^{-2d}\) above it gives the claimed power \(N^{2d-1}\).
Testing the coordinate bound on the shifted inverse column bounds the square of its diagonal by \(C_d N^{2d-1}\) times that diagonal.
The omitted root contributes zero.
Taking the integer part in the proposed choice of \(N\) costs only a constant factor at large \(t\).

The interval polynomial has degree \(m(N-1)<mN\).
Each term of the geometric sum before taking the power has real part at least \(\cos(1)\) for \(|\theta|\le1/N\), and \(2d-2m<-1\) gives the claimed upper energy bound on the outer integral.
The normalized energy is therefore at most \(C_3N^{-2d}\).
On full retention of the interval the unit test vector has spectral mass at least \(1/2\) through twice that bound, and the sum of the projection diagonals on the interval dominates this mass.
Averaging the \(mN\) diagonals thus gives the lower bound \(x^{mN}/(2mN)\) with no independence assumption on the projection.
Rounding \(N\) up and absorbing the polynomial factor preserves the exponent \(1/(2d)\).
This equals \(\nu/(1+\nu)\) and excludes any larger diagonal exponent by transfer to a smaller positive probability.
The range \(d>1/2\) covers all \(\nu>0\), and integer powers are finite Laurent polynomials with integral coefficients.

**Source scope.**
The cited project inputs cover the uses above.
The remaining steps are direct estimates, with no outstanding external premise or attribution issue identified.
This finding does not assess other orders in C1663 or completion of a broader task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1664_v1.md#statement) | All retention ranges, moment and spectral conclusions, free sums and sharp examples for all real powers above one half. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1664_v1.md#argument) | Whole proof including the choice of order, interpolation, projection lower bound and both optimality assertions. |
| [Finding](#finding) | [C1663](../../claims/Yin_C_A1663_v1.md#decision-initial) | Direct inspection of the comparison above order one, including shifts, trace convention and passage to the limit. |
| [Finding](#finding) | [C1662](../../claims/Yin_C_A1662_v1.md#decision-reviewed-subcritical-inverse) | Subcritical conditional moments and torsion-free tail bound at an intermediate retention probability. |
| [Finding](#finding) | [C1654](../../claims/Yin_C_A1654_v1.md#decision-reviewed-free-group-examples) | Half-circle supports and divergent logarithm of the smooth example at full retention. |
