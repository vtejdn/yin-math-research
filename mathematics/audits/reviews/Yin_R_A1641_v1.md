---
author: Yin
---
# Relative logarithms with an arbitrary affiliated right factor

## Finding

At 2026-12-24T14:07 UTC I independently checked the full statement and argument of [C1681 through its initial decision](../../claims/Yin_C_A1681_v1.md#decision-initial).
I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed proposal first and inspected its cited material at the scopes below, without proposer discussions, defenses or prior findings on the submission.
The proof establishes both integrated tail bounds, the stated extended trace identity, the sign assertions and all the power bounds.
This finding concerns the Claim alone.

An affiliated unit has unitary polar factor, so removing that factor from the left of \(X\) preserves the modulus of \(XY\).
In the bounded positive case \(C_t\ge Y^*Y\ge\|Y^{-1}\|^{-2}I\), and the derivative of the logarithm integrand is bounded uniformly in \(t\) by a constant times \((\|Y^{-1}\|^{-2}+u)^{-2}\).
The factor two in \(\dot C_t\) cancels the half in \(L(W_t)\).
The integrand defining \(\Phi_t\) is a positive map, with integral at \(I\) equal to \(I\).
Moving the outer factors around the trace gives the multiplier \(W_t C_t^{-1}W_t^*=I\).
Consequently compression to \(1_{(c,\infty)}(D)\) bounds \(\tau((D-cI)_+)\) by the full trace of the positive operator \(\Phi((H-cI)_+)\).

I checked the norm and rank splittings in [C1504](../../claims/Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
Truncating the fixed factors leaves norm estimates on bounded products, while every term containing a discarded factor has rank at most that of the factor.
These estimates also apply to adjoints and scale from a tracial state to a finite trace.
Write \(m_A(s)=\tau 1_{(s,\infty)}(A)\) for selfadjoint \(A\).
If \(B\) is also selfadjoint and \(B-A\) splits into errors of norm at most \(\delta\) and rank at most \(\eta\), then \(m_B(s+\delta)\le m_A(s)+\eta\).
Indeed a strict violation leaves a nonzero intersection of the high space of \(B\), the low space of \(A\) and the kernel of the rank error even after bounded domain cuts of arbitrarily small trace loss.
The quadratic forms there contradict the norm bound.
Reversing the comparison gives weak convergence, and the same intersection for \(B\le A\) gives \(m_B\le m_A\).

The resolvents at \(-1\) are contractions, so the resolvent identity controls their differences in measure even with varying factors.
Clipped logarithms are continuous functions of the resolvent on the closed unit interval.
The limiting spectral law has no mass at zero and has arbitrarily small upper tails, so continuity cutoffs make both discarded ranks uniformly small for all sufficiently large indices.
Thus clipping \(Y\) preserves the required limit in measure, and \(0\le D\le\|H\|I\) for bounded \(H\ge0\) gives convergence of all the required traces in this first approximation.

In the second approximation \(H_{n+1}-H_n\) commutes with \(H_n\) and lies between zero and \(I\).
The bounded result applies to this increment with the affiliated unit \(e^{H_n}Y\), hence \(D_{n+1}\ge D_n\).
The exponentials agree with \(e^H\) off \(1_{(n,\infty)}(H)\), so \(D_n\to D\) in measure.
The scalar tails \(m_{D_n}\) increase to \(m_D\) almost everywhere, which suffices for monotone integration on every \([c,\infty)\), even if \(c\) is an atom or the integral is infinite.
At \(c=0\) this also passes the trace equality to the limit.
Replacing the pair by \((e^{-H},e^HY)\) reverses the difference for \(H\le0\).

For general \(H\), the identities \(e^{H_+}Z=e^HY\) and \(e^{H_-}Z=Y\) justify both positive comparisons.
Integrating the tail orders from \(D\le F\) and \(-D\le G\) proves (1).
When both terms are integrable, trace linearity gives (2).
If only \(G\) is integrable, (1) controls \(D_-\), and integrability of \(D_+\) would imply integrability of \(F=D+G\).
Exchanging the roles proves the negative infinite case, even if both original logarithms have divergent integrals.
No difference of two infinite scalar traces is used or claimed.
Adding the bounds at zero gives \(r=1\), and for \(r>1\) the nonnegative kernel \(r(r-1)c^{r-2}\) integrates \((s-c)_+\) to \(s^r\) for \(s\ge0\), allowing either power trace to be infinite.

### Source scope

The invoked measure arguments in C1504 require neither its logarithmic integrability hypotheses nor its Brown measure inputs.
The [C1192 comparison](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) concerns rearrangements.
I checked [Bhatia's article](https://www.sciencedirect.com/science/article/pii/S0024379503006475) at the abstract level and [Conde and Larotonda](https://arxiv.org/pdf/0908.3725#page=10) at Remark 3.13, Corollary 3.15 and Theorem 3.16.
For \(X,Y\) invertible in \(M\), the latter distance comparison applied to \(Y^*Y\) and \(Y^*e^{2H}Y\) yields the norm bound since normalization by \(|Y|^{-1}\) gives a unitary conjugate of \(e^{2H}\).
These comparisons serve as context only.
I found no missing proof input or unresolved attribution at the cited scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1681_v1.md#statement) | All affiliated units, every nonnegative cutoff, both signs, either one-sided finite trace and every finite real power at least one. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1681_v1.md#argument) | Complete logarithmic derivative, both approximations, order and spectral limits, signed decomposition, infinite trace cases and power integration. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Product continuity in measure and spectral comparison for norm and rank errors in the opening part of the argument. |
