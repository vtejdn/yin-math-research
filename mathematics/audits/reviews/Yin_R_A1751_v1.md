---
author: Yin
---

# Stationary weights and uniform logarithmic tails

## Finding

At 2026-12-24T22:42 UTC an independent agent checked the complete [initial submission](../../claims/Yin_C_A1789_v1.md#decision-initial) of 2026-12-24T22:40 UTC.
The reviewer had no part in development and received the fixed proposal, its invoked mathematical inputs and the governing rules in isolation, without prior findings on the submission, proposer discussion or defenses.
The argument passes, with the usual convention that the exponential decay rate \(c\) in (3) is positive.
This finding covers the Claim alone.

### Determinant and block test

The canonical trace selects closed paths even on periodic orbits.
For each fixed power only boundedly many sites see an endpoint, and the common spectral bound \(4\) permits polynomial approximation at each fixed regularization.
Integrability of both logarithms excludes zeros along almost every orbit.
With \(P_i=\prod_{p<i,\,p\ge0}g_p/f_p\), the inverse factors into the lower triangular matrix of ones with row factors \(P_i/f_i\) and column factors \(1/P_j\).
Thus the interlacing criterion in C1206 applies, and each row endpoint contributes \(-F_i\) even for a diagonal entry.
After merging adjacent intervals, every trial on \(N-1\) sites has room for its last endpoint.
For the upper estimate each distinct endpoint contributes at most \(t/4\) plus the stated excess.
The penalty left after reserving \(t/2\) for the interval maximum gives \(e^{-bt/2}\) in the squared minors, yielding the error in (5) after division by \(2N\).

Cutting costs at most one penalty per boundary, and the expected remainder is bounded by its length times \(\mathbb E Y_+\).
Complementation on the positive drift set costs at most one penalty in either direction since optimal intervals are components of their union.
Invariance gives \(nD_n=\mathbb E(S_n Z)_+\), equal to \(\mathbb E|S_nH|/2\) at zero drift.
Each interval has at most \(2n\) sites outside its full blocks, so their truncated contributions fit into \(t/2\) without counting any excess twice.
The telescoping and truncation argument gives \(L^1\) convergence and hence \(D_n\to0\) for each system.
Taking \(t\) large first in the upper bound and using \(k_t(Z)\ge0\) identifies the decreasing limit as \(\mathbb E F+\mathbb E\mu_+\).
Finiteness and faithfulness exclude a kernel.

The scalar regularization error above \((W-t)_+\) is bounded by \(e^{-t}\) on \(W<t/2\) and by \((\log 2)/2\) everywhere.
This verifies the uniform spectral comparison.
Uniform integrability of \(F,G\) controls the two excesses in (1) at fixed \(n\), while its lower bound gives the converse at fixed \(t\) followed by \(n\to\infty\).

### Dyadic estimate and scope

Only the two boundary parents can contribute maximal children at a given proper scale.
The centered sums bound the signed gains because the conditional drift of \(Z\) is nonpositive.
The centered sums at scales with \(b_i=0\) vanish almost surely, and each remaining aligned block is used at most once.
For \(b_i>0\) the expected weighted square sum over all aligned blocks at scale \(i\) is \(NV_{2^i}/(2^i b_i)=Nb_i\).
This gives the factor \(4/t\) in (2), with \(t/(2N)\) from cutting, including \(N=1\).
Reversal exchanges the weights and changes the centered sum by a sign and a stationary translation.
At regularization \(t/2\) the spectral bound contributes another factor \(2/t\).
The choice \(N\asymp t^{1/(1-\beta)}\) gives \(t^{-2}N^{1-2\beta}\asymp N^{-1}\), with the two extra logarithmic powers precisely at \(\beta=1/2\).

The positivity of \(c\) is essential and worth making explicit.
For the identity action and \(f=g=e^{-Y}\) with \(\Pr(Y\ge u)=(1+u)^{-3/2}\) for \(u\ge0\), all variances vanish and the excess is bounded by \(2\).
The spectral mass in (3) is at least \(\Pr(Y\ge t+\log 2)\) since \(|1-U|\le2\).
Thus the reading \(c=0\) would fail at \(\beta=1/2,\ a=0\).

### Source check

I checked the cited C1206 argument directly at the triangular minors and interval penalties.
[Deninger, arXiv:0712.0667v2](../../literature/pdf/Den11--arxiv-v2.pdf#page=8), Proposition 5, pp. 8–9, (27), gives the comparison for continuous nonvanishing weights and a uniquely ergodic homeomorphism of a compact metrizable space.
By (16) and (18) on p. 6 the corresponding choices are \(\gamma=\sigma^{-1}\), \(b=f\) and \(a=g\circ\sigma^{-1}\), with unchanged log integrals.
The comparison is accurate and supplies no premise for the measurable proof.
I did not audit Deninger's proof or the rotation asymptotics of C1206.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1789_v1.md#statement) | Injectivity, determinant, (1), uniform equivalence and zero drift, (2), reversal and (3) with positive exponential decay rate. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1789_v1.md#argument) | Whole proof including both endpoint bounds, the invariant sign choice, spectral comparison, dyadic decomposition and exponent calculation. |
| [Finding](#finding) | [C1206 selection](../../claims/Yin_C_A1206_v1.md#decision-reviewed-rotation-tail) | Only the interval and inverse-minor method invoked in C1789. |
| [Finding](#finding) | [C1206 argument](../../claims/Yin_C_A1206_v1.md#disjoint-intervals-in-a-triangular-inverse) | Row differences, interlacing, penalty bounds and complementation as adapted to two weights. |
