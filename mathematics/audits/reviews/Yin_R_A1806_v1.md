---
author: Yin
---

# Recovering the variance-weighted drift distribution from a spectral tail

## Finding

On 2026-12-25T03:01 UTC I independently checked the full statement and argument of [C1843 v1 through its initial decision](../../claims/Yin_C_A1843_v1.md#decision-initial).
I was an isolated reviewing agent outside proof development.
I received the fixed proposal and then read its mathematical inputs, comparisons and applicable standards, without development discussions, defenses or prior findings on the submission.
The equivalence and constant in (1) follow for every real \(\beta\ge0\), taking the [initial C1842 estimates](../../claims/Yin_C_A1842_v1.md#decision-initial) as premises.
This finding checks their use and leaves their proof and acceptance to separate review.

### Transfer and error

With the largest coefficient normalized to one in the first weight, the product bounds of C1840 give
\[
 F(t+2\sqrt t)-O(e^{-c\sqrt t})\le F_Y^0(t)\le F(t-\log\|B\|)
\]
for large \(t\), using \(z=\sqrt t\) on the left.
The direct bounds control \(F\) in return.
Likewise (4) there gives \(M(t)\le D(t-2\sqrt t)+e^{-2\sqrt t}\) and \(D(t)\le M(t-\sqrt t)+e^{-2\sqrt t}/2\).
In either direction the known regularly varying tail absorbs the error by its polynomial lower bound, and the shifts have relative size tending to zero.
The scaled integral of \(F_Y^0\) gives the factor \(1/(1+\beta)\), since the dominating power has exponent \(-2-\beta+\eta<-1\).
Conversely the two scaled difference quotients of \(M\) squeeze \(tF_Y^0(t)/M(t)\) to \(1+\beta\), including at jumps.
The finite interval optimum is nonincreasing in cost and the subtracted drift term is fixed, so the ratio bound for \(tD(t)\) follows from that for \(D(t)\).

For either choice of the regularly varying function \(B\) in the error argument, C1842 (3) and finiteness of \(\nu\) give the asserted bound on \(N(t/w)\), including \(w\) larger than a fixed multiple of \(t\).
Each dyadic shell contributes at most \(C2^{-i(j-\beta-\eta)}B(t)\) to \(U_j\).
This constant is independent of the tolerance in C1842 (2), so taking the decay order above \(\beta+\eta\) and then sending the tolerance to zero proves (3).
Under scaling by \(N(t)\) the same shell estimate controls the exponentially decreasing kernel.
For positive \(\beta\) its nonnegative series integrates to \(\beta\Gamma(1+\beta)\sum_{n\ge1}(2n)^{-1-\beta}\).
At exponent zero the unit mass at zero gives \(1/2\), even if \(N(t)\to0\).

### Inversion and endpoints

The kernel ratio gives exactly \(Q(nt)/(nQ(t))\) for the integral of \(B_n\).
At \(\beta=0\) the gap below \(1/2\) of \(B_2\) on each \([0,1-\delta]\) forces the probability there to vanish.
For \(\beta>0\), \(Q(t)\to0\) excludes a mass of \(\nu\) at zero, so the geometric expansion off \(y=1\) suffices for both laws.
For fixed \(L\) inclusion and exclusion over primes up to \(L\) retains the term \(e_n\) and only further terms indexed by \(l>L\).
Their total integral is bounded by \(C\sum_{l>L}(nl)^{-1-\beta/2}\) uniformly for large \(t\), since \(Q\sim tD(t)\) and the ratio estimate holds at every larger argument.
This justifies taking the limit first at fixed \(L\) and then removing the truncation.
Telescoping from the common zeroth moment gives convergence on polynomials and hence on continuous tests by uniform approximation.

For every \(a>0\) the cutoff at \(e^{-2a}\) avoids all limiting atoms and the reciprocal kernel is bounded up to \(y=1\).
Taking \(a=1\) first gives \(N(t)\sim Q(t)/A_\beta\), ensuring eventual positivity, and dividing gives \(N(t/a)/N(t)\to a^\beta\).
Thus if \(\nu\) is identically zero or supported away from zero, the spectral tail cannot be regularly varying in the stated sense.
Fixed threshold changes and either upper endpoint convention are covered by strict bracketing between constant translates.

### Source scope

The recorded Kevei comparisons match the locally proved estimates, with Theorem 12(ii) at \(\rho=-2-\beta,\ \sigma=0\) and the neighboring averages of Section 7 as in C1220.
The tail version uses the averaging argument alone.
For the standard polynomial approximation step I checked the Bernstein form in [VV16, equation (5) and Theorem 3](../literature/VV16/Yin_U001.md#original-source-and-inspection).
For a continuous test depending only on the first coordinate, extended constantly beyond the endpoints, the second binomial sum is one and uniform convergence on the interval applies.
I used the recorded source inspections and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1843_v1.md#statement) | Both implications, exact coefficient for all nonnegative indices, positivity, endpoint and multiplier conventions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1843_v1.md#argument) | Entire transfer, weighted error, kernel integration, integer inversion, moment convergence and recovery at every positive scale. |
| [Finding](#finding) | [C1842](../../claims/Yin_C_A1842_v1.md#decision-initial) | Fixed setting, finite measure and estimates (2)–(3) as supplied premises. |
| [Finding](#finding) | [C1840](../../claims/Yin_C_A1840_v1.md#decision-reviewed-factor-reduction) | Weight normalization, product bounds, integrated quotient tail and comparison (4) in both directions. |
| [Finding](#finding) | [Kevei](../literature/Kev19/readme.md#yin) | Attribution for dyadic ratios, tail integration and neighboring averages. |
| [Finding](#finding) | [C1220](../../claims/Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Comparison with (10) and the recovery of a decreasing tail from its integral. |
| [Finding](#finding) | [VV16](../literature/VV16/Yin_U001.md#original-source-and-inspection) | Uniform polynomial approximation of continuous functions of one coordinate. |
