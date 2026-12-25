---
author: Yin
---

# Uniform sign comparisons on connected torus subgroups

Two connected subgroups with matching short character relations have close Haar probabilities on every semialgebraic set of fixed description complexity.
The error is at most a constant times the reciprocal of the tested length, even when the subgroups lie on some of the polynomial boundaries.
One coupling works for every set in the family.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [C1802](Yin_C_A1802_v1.md#statement) for large relative changes and the kernel transfer in [C1803](Yin_C_A1803_v1.md#argument) for moderate ones.

## Statement

Let \(G_1,G_2\) be closed connected subgroups of \(\mathbb T^r\), with \(\mathbb T=\mathbb R/\mathbb Z\), \(r\ge1\).
Suppose they agree on triviality of all characters \(y\mapsto e^{2\pi i m\cdot y}\) of length \(\|m\|_1\le N\), \(N\ge2\).
Use the real and imaginary parts of the unit circle coordinates to describe semialgebraic sets.
For any fixed semialgebraic family of subsets \(E_u\) of this torus there is a coupling of the two Haar probabilities with
\[
           \Pr\{\mathbf1_{E_u}(Y_1)\ne\mathbf1_{E_u}(Y_2)\}
                          \le C/N                                    \tag{1}
\]
for each parameter \(u\), using the same coupling and constant throughout.
The order of (1) is sharp even for the difference of the two probabilities.
Likewise if \(0\le h_u\le1\) and its strict superlevel sets belong to one fixed semialgebraic family, then
\[
                     \mathbb E|h_u(Y_1)-h_u(Y_2)|\le C/N .            \tag{2}
\]
The parameter indexing the superlevel sets can be any function of \(u\) and the threshold.
In particular the numerical values of \(h_u\) need not themselves vary semialgebraically.

## Argument

### Relative change of a polynomial

A semialgebraic description uses a fixed finite number of signs of real polynomials of bounded degree with variable coefficients.
On the torus these are trigonometric polynomials of length at most a fixed \(d\ge1\).
Small \(N\) relative to \(r,d\) can be treated by the bound one.
Write \(p\) for any such polynomial and assume \(N\ge2d\).
Its terms combine in the same way on both groups.
If it vanishes identically on one it also does on the other.
Otherwise it is nonzero almost everywhere on both by [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).
Retain one representative of each combined class in the ambient polynomial.
It need only be real on the two groups.

For \(y\) Haar on \(G=G_1\) and \(v\in G\) of maximum coordinate distance \(\delta\) to zero put
\[
                B_v(y)=\frac{|p(y+v)-p(y)|^2}{|p(y)|^2}.
\]
Uniformly for some \(0<\gamma<1/2\) depending only on \(r,d\),
\[
                     \Pr(B_v>t)\le C\delta\max(t^{-1/2},t^{-\gamma})
                                     \qquad(t>0).                     \tag{3}
\]
Indeed the number of retained characters is at most \(s=(2d+1)^r\), with translation length at most \(d\delta\).
For \(t\ge16\) a jump requires \(|p(y+v)|>(\sqrt t-1)|p(y)|\), so [C1802 (1)](Yin_C_A1802_v1.md#statement) suffices with \(\gamma=1/(4s)\), including the vacuous case for a single term.

For \(0<t\le1\) take \(0<d\delta<1/100\), the other cases immediate.
Use the exponential sum \(a(x)\) for \(p(y+xv)\) with the frequencies lifted to \([-2\pi d\delta,2\pi d\delta]\), so its integer samples give the correct translates.
On \([0,T]\), \(T=\lfloor1/(10d\delta)\rfloor\), the square \(|a|^2\) has at most \(C\) monotonicity intervals by [C1802](Yin_C_A1802_v1.md#counting-large-relative-differences-along-integer-translates).
At distance \(l\ge1\) from the nearer endpoint of such an interval, the supremum of \(|a|\) over \([j-l,j+l]\) centered at an integer \(j\) in the interval is at most \(C|a(j)|\).
Indeed one half has this bound with constant one and [C1802 (3)](Yin_C_A1802_v1.md#estimates-on-an-interval) supplies the other half.
The derivative bound there applied to \(a\) itself gives
\[
                         |a(j+1)-a(j)|\le C |a(j)|/l .
\]
Thus at most \(C/\sqrt t\) indices \(0\le j<T\) can have \(B_v(y+jv)>t\) outside the null sets of zero values.
Averaging and dividing by \(T\) proves (3) at small thresholds and hence also at the remaining bounded thresholds.

### A coupling for all the tests

Use [the kernel of C1803](Yin_C_A1803_v1.md#a-fixed-kernel-and-two-conditional-moments) with \(q\) so large that \((2q-r-1)\gamma>1\) and \(m=\lfloor N/(2rq)\rfloor\).
Assume \(N\ge4d\) and large enough that \(m\ge2\).
For \(Y_1=y\) with \(p(y)\ne0\) the conditional probability of a sign disagreement is bounded by
\[
  \min(1,H(y)),\qquad H(y)=Z^{-1}\int_G K(v)B_v(y)\,dv .
\]
Indeed different signs force the modulus of the difference to be at least \(|p(y)|\).
The squared difference test has Fourier length at most \(2d\) in the displacement, so multiplication by the kernel stays within length \(N\).
The conditional test therefore transfers the mean of this squared relative difference to \(G\).

For detail, on the annuli of [C1803](Yin_C_A1803_v1.md#distribution-of-the-conditional-bound) the normalized kernel masses are at most \(C2^{-(2q-r)j}\) for \(j\ge0\), including the inner ball.
Use a maximal evaluation determinant on each ball of radius \(2^j/m\), now for the space of trigonometric polynomials of length at most \(d\).
Its dimension is at most \(s\), so the supremum of \(B_v(y)\) over the ball is bounded by \(s^2\) times the maximum at at most \(s\) fixed sample points, by applying the interpolation to \(p(y+v)-p(y)\).
Thus \(H(y)>t\) requires a sample at some \(j\) with \(B_v(y)>c 2^{(2q-r-1)j}t\).
As in C1803 this follows by assigning a fraction \(2^{-j-1}\) of the threshold to that shell.
Using (3) and \(\delta\le2^j/m\) in the union bound gives
\[
                    \Pr(H>t)\le (C/N)\max(t^{-1/2},t^{-\gamma}).
\]
Integration from zero to one proves the sign comparison.
Taking the union over the defining tests proves (1), including Boolean combinations.
Integrating the disagreement of the two strict superlevel indicators over thresholds in \([0,1]\) gives (2).

### Sharpness

Compare the full two-torus with the curve \((t,Nt)\) for \(N=4k+1\), \(k\ge1\).
The first nonzero relation of the curve has length \(N+1\).
Take the event that the real parts of both unit circle coordinates are positive.
It has probability \(1/4\) on the full torus.
On the curve restrict first to \(-1/4<t<1/4\), then count where \(Nt\in(-k-1/4,k+1/4)\) has distance below \(1/4\) to an integer.
This gives probability \((k+1/2)/N=1/4+1/(4N)\).

## Current assessment

[Selected decision](#decision-reviewed-sign-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:54 |
| status | open |
| reason | The sign test, transfer of squared differences and uniformity over parameters await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matching short character tests give uniform agreement on all signs in a fixed semialgebraic family up to reciprocal error, and the order is sharp. |
| argument | [Argument](#argument) | A relative difference estimate controls sign changes under the kernel coupling, and integrating the disagreements compares the bounded functions. |
| dependency | [C1802](Yin_C_A1802_v1.md#decision-reviewed-relative-translations) | Translation bound (1), derivative and half-interval comparisons in (3) and the bounded monotonicity count. |
| dependency | [C1803](Yin_C_A1803_v1.md#decision-reviewed-conditional-drift) | Conditional transfer for short polynomial tests and the proof of the distribution bound (6) by annuli and finite sample sets. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) for almost sure nonvanishing after combining the terms. |

### Decision reviewed-sign-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:57 |
| status | proved |
| reason | I accept the proof. Only the integer steps require Haar invariance, and the same finite family of signs and the same displacement kernel suffice at all thresholds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matching short character tests give uniform agreement on all signs in a fixed semialgebraic family up to reciprocal error, and the order is sharp. |
| argument | [Argument](#argument) | A relative difference estimate controls sign changes under the kernel coupling, and integrating the disagreements compares the bounded functions. |
| dependency | [C1802](Yin_C_A1802_v1.md#decision-reviewed-relative-translations) | Translation bound (1), derivative and half-interval comparisons in (3) and the bounded monotonicity count. |
| dependency | [C1803](Yin_C_A1803_v1.md#decision-reviewed-conditional-drift) | Conditional transfer for short polynomial tests and the proof of the distribution bound (6) by annuli and finite sample sets. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate (4) for almost sure nonvanishing after combining the terms. |
| review | [R1767](../audits/reviews/Yin_R_A1767_v1.md#finding) | Independent inspection of both uniform comparisons, relative changes, the kernel transfer and the sharpness example. |
