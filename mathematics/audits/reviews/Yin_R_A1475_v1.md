---
author: Yin
---
# Finite logarithmic tests and substitution at several centers

## Finding

At 2026-12-24T00:32 UTC I independently checked the full [C1516 proposal](../../claims/Yin_C_A1516_v1.md#decision-initial) dated 2026-12-24T00:31.
I worked in a separate context outside proof development, reading the fixed statement and argument and then their cited mathematical inputs.
I received no development discussion, defense or earlier review of this proposal.
The proof passes for both (3) and (4), including the Haar example at its stated rank scope.

The right side of (1) is finite even at a test point.
The Brown potential has integrable positive part there and at every other scalar, so an atom anywhere would contradict (1).
Each translated polynomial has the original maximum rank and degree bound.
A section test gives a finite reduced limit and a finite mean at radius one by C1514 (1), hence a regular point on that translated circle.
A direct test supplies a regular point immediately.
One such point \(w\) suffices for C1513 (3) at every center, without a separate single-point cost assumption.
Normalizing the trace and then restoring its mass gives companion mass \(dh\), including any padding by zero leading coefficients.

Write \(x=1-(a-w)\lambda\).
The circular mean of \(\log|x-su\lambda|\) is \(\log\max(|x|,s|\lambda|)\), by factoring out \(s|\lambda|\) when \(\lambda\ne0\) and using the scalar circle identity, including equality of moduli.
At \(\lambda=0\) the mean is zero.
The estimate \(1\le |x|+|a-w||\lambda|\) gives the claimed lower bound on the maximum.
The positive part is controlled for \(s\le1\) by \(\log(1+(1+|a-w|)|\lambda|)\), integrable by the companion moment.
Thus the slopes from radius one converge under the integral by domination by one, and their limit counts exactly \(x=0\), an empty event if \(a=w\).
The finite reduced limit in C1514 forces its subtracted mass to equal this one.
On the event the residual is \(\log|\lambda|\), while off it monotone convergence after subtraction from the radius-one integrand gives the ordinary log integral.
For a direct test finiteness excludes mass on the event.
Consequently each \(\phi_a\) is integrable and (5) holds, even if the section bounds use different subsequences.

For \(\lambda\ne0\), the identity \(x=\lambda(b-a)\) at \(b=w+1/\lambda\) accounts for the residual exactly because \(\log^\#0=0\).
The weights sum to one and the comparison at \(\lambda=0\) uses \(c\ge0\).
The product kernel has integrable positive part by the two logarithmic moments.
Integrating the finite weighted lower bound therefore costs \(dhc\) and proves (3).

For \(e=V^*V\) and \(f=VV^*\), every shifted coefficient of \(B\) maps \(f\) into \(e\) and kills \(1-f\).
Right multiplication by the block diagonal copies of \(V\) preserves the positive singular laws of all sections.
On \(e\), \(D(T)=|A|(V^*P(T)e)|A|\) lies in the logarithmic ring.
By (3) its full logarithm is finite, so multiplicativity gives finite logarithms for all factors.
The middle factor forces \(\operatorname{rk}P(T)\ge\rho\), and C1512 gives the reverse inequality.
Compression thus compares exactly the first \(\rho\) units of singular mass, giving (4).
For \(A=P(u)\), diffuse Haar evaluation gives rank \(\rho\), and centrality permits the rank test \(B(u)=A^*AA^*\) even with \(u\) in the coefficients.
The section lower bounds remain separate hypotheses.

I found no missing source input.
I used the recorded HS07 statements and the established project results at the interfaces below, without re-auditing the external proofs.
The order-six cancellation in C1495 motivates the comparison and supplies no premise.
This finding covers the substitution claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1516_v1.md#statement) | All hypotheses, atom assertion, both tests, square and rectangular conclusions and Haar example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1516_v1.md#argument) | Entire proof including the common regular point, reduced limits, coincidence convention, integration and compression. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Universal rank upper bound and diffuse scalar rank at the Haar coordinate. |
| [Finding](#finding) | [C1513](../../claims/Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Companion formula with inherited trace and comparison of the largest singular mass under compression. |
| [Finding](#finding) | [C1514](../../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Formula (1) for each translated section test and finiteness at radius one. |
| [Finding](#finding) | [C1515](../../claims/Yin_C_A1515_v1.md#decision-reviewed-square-test) | Support identification, polar factorization and rank requirements for the Haar choice. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring closure and multiplicativity used in the square corner of C1515. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 for the Brown potential and positive moment, and (2.18) for the scalar circle average. |
| [Finding](#finding) | [C1495](../../claims/Yin_C_A1495_v1.md#decision-reviewed-metabelian-quotient) | Motivating cancellation in the two-permutation calculation only. |
