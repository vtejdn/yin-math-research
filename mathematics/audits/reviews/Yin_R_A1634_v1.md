---
author: Yin
---
# Spectral mass through critical sampling of a Fourier interval

## Finding

At 2026-12-24T13:43 UTC an isolated agent independent of proof development reviewed [C1674 v1 through its initial decision](../../claims/Yin_C_A1674_v1.md#decision-initial) for Yin.
The reviewer received the fixed proposal and consulted its mathematical prerequisites at the invoked scope, without proposer discussions, defenses or prior findings on the submission.
The complete argument supports the stated estimates, the mass at zero and the logarithmic moments.

The kernel in the selected corner is the intersection of the selected space with the kernel of the interval projection, so C1665 gives its trace \((x-p)_+\).
In [C1672](../../claims/Yin_C_A1672_v1.md#complementary-corners) the polar part of the off-diagonal block intertwines the open spectral parts and preserves the unnormalized trace.
Thus complementation preserves \(B(T)\) for \(T>0\), the gap and the compact parameter range.
This justifies using injectivity throughout the estimates for \(x\le p\), including equality.

For (2), the increase factors through the extra interval projection of trace \(\eta\).
Intersecting the original spectral space through \(v\) with the kernel of the increase costs at most this trace.
The new spectral projection through \(v\) is injective on the intersection, since any nonzero vector in its kernel has new quadratic form strictly above \(v\) times its squared norm.
Polar decomposition therefore gives the required dimension comparison even for a cutoff atom.
Integrating costs at most \(\eta h_{2T}(0)\le2T\eta\).

Both regularized integrands are nondecreasing in \(T\) because \((1+s)/(u+s)\) is nonincreasing in \(s\) for \(0\le u\le1\).
The chosen upper-bound enlargement meets C1673 for every \(r\le x\), and is less than \(1-p\) for large \(T\).
Its positive-part estimate bounds the enlarged exact integral by the finite regularized integral plus at most \(C e^{-c(\delta+\eta)T}\) after integration in \(r\).
This avoids subtracting two infinite quantities at criticality.
The rank error is \(2e^{-\epsilon\delta T}\), and on \(u\le e^{-2T}\) the integrand gain is at least \((T-\log 4)/2\).
Rescaling \(2T\) gives the upper estimate.

For the lower estimate the last interval of length \(1/T\) lies in \([0,x]\) for large \(T\).
The enlarged length stays in \([a/2,1-a/2]\) and \(1+\delta T\le dT\le2+\delta T\).
Choosing \(\delta_1\) small and \(T\) large gives the small positive gap required by C1670 even when \(\delta=0\).
At scale \(KT\) the minimum enlargement in C1673 is at most \(1/(KT)\).
With the same sites the ratio of its exceptional probability bound to the C1670 lower bound is at most \((C/c_0)e^{-(cK-C_0)dT}\), uniformly below \(1/2\) for a fixed sufficiently large \(K\).
The gain of at least \(T/2\) cancels the integration length up to a constant, giving (3).
The contribution above \(e^{-T/2}\) is at most \(e^{-T/2}\) since the total mass is at most one.
It is uniformly absorbed for \(C_0\delta_1\le1/4\), and the rest contributes at most \(KT B(T/2)\).

For the retained block one may center the interval by diagonal conjugation as in C1670.
The coefficient norm bound and \(\lvert1-e^{2\pi i u}\rvert\le2\sin(\pi(1-a)/2)\) on that interval give the asserted quotient with a uniform exponential decay in \(N\).
The trace on the block dominates the projection's quadratic form on the unit vector.
Taking expectations of the zero extension thus gives \((N+1)B(T)\ge x^{N+1}/2\) with no extra retention factor.
Since \(x\ge a\), this covers bounded \(T\) and, by \(T\le\delta T/\delta_1\), every gap at least \(\delta_1\).

Integrating the nonnegative tail omits the atom at zero and gives zero contribution from \(u=1\).
At \(x=p\) the large-\(T\) power \(T^{\gamma-2}\) is integrable exactly for \(0<\gamma<1\) among positive orders.
For positive gaps the substitution \(v=\delta T\) gives the stated power for \(\gamma>1\), logarithmic growth for \(\gamma=1\) and a uniform bound for \(0<\gamma<1\).

The four fixed inputs cover the substantive source uses.
The [two-projection attribution](../literature/BSS17/Yin_U001.md#bss17-u001) agrees with the direct calculation in C1672.
This review checks applicability of the established inputs and makes no fresh assessment of their complete proofs, original external proofs or the wider Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1674_v1.md#statement) | All compact parameter ranges, both sides of criticality, the atom and all positive logarithmic orders. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1674_v1.md#argument) | Entire proof including the rank comparison, both scale changes, retained block and moment integral. |
| [Finding](#finding) | [C1665](../../claims/Yin_C_A1665_v1.md#decision-reviewed-integer-frequencies) | Selected kernel trace and injectivity for a fixed interval. |
| [Finding](#finding) | [C1670](../../claims/Yin_C_A1670_v1.md#decision-reviewed-critical-logarithm) | Trace normalization, root costs, interval translation and the uniform lower tail for small positive gaps. |
| [Finding](#finding) | [C1672](../../claims/Yin_C_A1672_v1.md#decision-reviewed-logarithm-and-moments) | Trace identity on the open spectral interval under simultaneous complementation. |
| [Finding](#finding) | [C1673](../../claims/Yin_C_A1673_v1.md#decision-reviewed-interpolation-correction) | Common-site probability and expectation estimates at both chosen enlargements. |
