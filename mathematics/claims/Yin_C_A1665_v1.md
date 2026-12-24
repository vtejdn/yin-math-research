---
author: Yin
---
# Exact rank for Bernoulli samples of an arbitrary scalar projection on the integers

Every scalar translation invariant projection on the integers gives the largest possible expected rank at every independent retention probability.
Equivalently, on each fixed measurable part of the circle, independent integer frequencies give a complete system in the square integrable space when their density reaches its measure.
At the critical density this remains true after any finite deletion when the density is strictly below one.

I derived this result for Yin on 24 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For a finite union of equal grid cells the key point is that one can change finitely many bits to activate a given coordinate without increasing the maximal rank of a family of entire functions.
The determinant of a maximal minor must therefore vanish at every forbidden frequency.

## Statement

Let \(\mathbb T=\mathbb R/\mathbb Z\) with normalized Lebesgue measure \(m\), let \(S\subseteq\mathbb T\) be measurable of measure \(p\), and identify \(\ell^2(\mathbb Z)\) with \(L^2(\mathbb T)\) by the basis \(e_n(t)=e^{2\pi i nt}\).
Let \(P\) be multiplication by \(\mathbf1_S\) in this representation.
These are all orthogonal projections commuting with the bilateral shift, by the spectral representation with multiplicity one.
For independent sites \(D_x\) of probability \(x\in[0,1]\), [the nullity and rank of C1657](Yin_C_A1657_v1.md#statement) satisfy
\[
             \boxed{\quad f_P(x)=(x-p)_+,\qquad
                              r_P(x)=\min(x,p).\quad}               \tag{1}
\]
The formulas include the zero projection with the same definitions.

For \(0<x<1\), almost surely the following statements hold even after arbitrary finite changes of the selected frequencies.

* The restrictions \(e_n|_S\) for selected \(n\) span a dense subspace of \(L^2(S)\) exactly when \(x\ge p\).
* They have no nonzero square summable relation exactly when \(x\le p\), where the series is interpreted by norm convergence.

For all compact \(S\) with \(m(S)<x\) the completeness statement holds on one common event of probability one.
For general measurable sets the assertions in (1) and the two comparisons use a fixed \(S\).

## Argument

### Solutions on a grid

Take \(0<x<1\) and a fixed union \(E\) of \(k\) distinct intervals \([j/N,(j+1)/N)\) on the circle, for some positive integer \(N\).
Suppose \(k/N<1-x\).
For a sample \(D=D_x\), consider the space
\[
       W(D)=\{w\in L^2(\mathbb T): w=0\text{ off }E,\quad
                                     \widehat w(n)=0\text{ off }D\}.
\]
We prove that \(W(D)=0\) almost surely.
All such subspaces are measurable as intersections of two measurable projection ranges, for instance by taking the projection onto the kernel of the sum of the complementary projections.

Let \(c_1,\ldots,c_k\) be the centers of the intervals.
Associate to \(w\in W(D)\) the column of entire functions
\[
           V_w(z)_j=\int_{-1/(2N)}^{1/(2N)}
                                 w(c_j+t)e^{-2\pi i zt}\,dt .
\]
Then \(\widehat w(n)=\sum_j e^{-2\pi i n c_j}V_w(n)_j\).
Each entry is bounded by \(\|w\|_1\exp(\pi|\operatorname{Im}z|/N)\), and is entire by integration of the locally uniformly convergent exponential series.

Let \(r(D)\) be the largest dimension of the span of the values of these columns at any one complex \(z\), with zero allowed.
This integer is measurable.
Indeed the projections onto \(W(D)\) of the standard exponentials have dense linear span there.
One can test nonvanishing minors using these columns at points with rational real and imaginary parts, by continuity in the functions and in the argument.
Translating the selected set by \(l\) multiplies the solution space by \(e_l\), which replaces each column by its translate in \(z\) times the invertible diagonal of \(e_l(c_j)\).
Thus \(r(D)\) is invariant under shifts, and is almost surely a constant \(r\).
Here independence implies ergodicity since any invariant event can be approximated in probability by a finite coordinate event, which is independent of its own sufficiently distant translate.
The same reasoning applies to \(W(D)\ne0\).

### Finite changes force zeros of the minor

Assume \(W(D)\ne0\) almost surely, so \(1\le r\le k\).
Almost surely the same rank \(r\) holds after every finite change of the bits.
Indeed on a fixed finite set every pattern has strictly positive probability independently of the outside, and there are only countably many finite sets.

For each \(n\), the event that some \(w\in W(D)\) has \(\widehat w(n)\ne0\) has strictly positive probability.
These events are measurable by projection, have equal probability by stationarity and their union has probability one by Fourier completeness.
The event that a finite change can realize the indicated nonzero coefficient at \(n\) is invariant under every finite change.
Such an event is independent of every finite collection of bits and hence of itself by approximation.
It has positive probability and therefore probability one.
A finite enlargement of \(D\) suffices since the solution spaces increase under enlargement.

Work on the common event for all integers and finite changes.
Choose \(r\) columns from \(W(D)\) and an \(r\)-row minor with determinant \(F(z)\) not identically zero.
If \(n\notin D\), all the column values at \(n\) satisfy the linear equation
\[
                            \sum_j e^{-2\pi i n c_j}v_j=0.
\]
For some finite enlargement, a solution has a value outside this hyperplane.
The old values therefore span a space of dimension at most \(r-1\), since the larger family still has rank at most \(r\) there.
It follows that \(F(n)=0\) at every \(n\notin D\).

### Counting the zeros

Almost surely the complement of \(D\) in \([-L,L]\cap\mathbb Z\) has size \(2(1-x)L+o(L)\).
For instance on the sequence \(L=j^2\) the variance bound and Chebyshev give summable probabilities of any fixed positive relative error.
The union bound on the tails and monotonicity between consecutive squares give the assertion.

On the other hand \(|F(z)|\le C\exp(\pi r|\operatorname{Im}z|/N)\).
Choose a real \(z_0\) with \(F(z_0)\ne0\) and denote by \(n(t)\) the number of zeros with multiplicity at distance below \(t\) from \(z_0\).
For radii \(L\) with no zeros on the boundary, [Jensen's formula](../audits/literature/DodND/readme.md#unaudited-discovery-overview) gives
\[
      \int_0^L n(t)\frac{dt}{t}
          =\frac1{2\pi}\int_0^{2\pi}
                       \log |F(z_0+Le^{i\theta})|\,d\theta
                                  -\log |F(z_0)|\le 2rL/N+O(1).
\]
Indeed factor out the finitely many zeros inside the disk.
The log modulus of the zero-free factor is harmonic and has circle mean equal to its central value.
A zero at distance \(d\) contributes \(\log(L/d)\), by expanding the logarithm of the linear factor after removing the term \(Le^{i\theta}\).
Summation gives the integral and the exponential bound gives the inequality since \(\int_0^{2\pi}|\sin\theta|\,d\theta=4\).
The missing integers give \(n(t)\ge 2(1-x)t+o(t)\), forcing \(1-x\le r/N\le k/N\) along radii tending to infinity.
This contradiction proves the assertion for \(E\).

### Passing to all measurable sets

Apply the assertion with \(E=S^c\) when \(S\) is a union of grid cells and \(x<p\).
Then \(f_P(x)=0\), including \(x=0\).
At equality use the Lipschitz bound in C1657.
For \(x>p\), use the same result on \(1-P\) at \(1-x\) and
\[
                      f_P(x)-f_{1-P}(1-x)=x-p
\]
from [C1659](Yin_C_A1659_v1.md#both-derivatives).
This proves (1) on the grid, with the extreme projections immediate.

Measurable sets can be approximated in measure by finite unions of grid cells by regularity on the circle.
Changing \(S\) by a symmetric difference of measure \(\eta\) changes \(r_P(x)\) by at most \(\eta\).
Indeed the projection difference has rank \(\eta\) and this bounds the rank of the difference after column restriction.
Rank subadditivity follows by taking closed sums of ranges in the stationary algebra.
Thus (1) passes to general measurable \(S\).

The trace of the failure of density inside the space of \(P\) is \(p-r_P(x)\).
The trace of exact square summable relations is \(f_P(x)\).
When such a trace is zero, faithfulness gives vanishing of the space almost surely.
When it is positive, shift ergodicity gives nonvanishing almost surely.
The finite change argument used for \(r(D)\) applies to these conclusions for fixed \(S\).
Finally a compact set of measure below \(x\) is contained in a finite union of grid cells of measure below \(x\), by taking sufficiently small cells meeting the set.
Completeness on that union implies completeness on the subset by extension by zero.
There are only countably many grid unions, giving the common event.

## Current assessment

[Selected decision](#decision-reviewed-integer-frequencies)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:11 |
| status | open |
| reason | The finite change argument, the bound on integer zeros, the endpoint and the simultaneous quantifiers await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact nullity for scalar projections on the integers, completeness and independence for fixed measurable sets, stability under finite changes and simultaneous completeness on strictly smaller compact sets. |
| argument | [Argument](#argument) | Use shift invariance of the maximal pointwise rank, finite changes activating each coordinate and zero counting for a maximal minor, then pass by trace continuity. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Sampled rank, trace convention and continuity in the sampling parameter. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Complement identity for the two nullities. |

### Decision reviewed-integer-frequencies

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:15 |
| status | proved |
| reason | I accept the proof after independent inspection of the rank under finite changes, the simultaneous integer zeros of a single minor, the zero count and the two levels of almost sure assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact nullity for scalar projections on the integers, completeness and independence for fixed measurable sets, stability under finite changes and simultaneous completeness on strictly smaller compact sets. |
| argument | [Argument](#argument) | Use shift invariance of the maximal pointwise rank, finite changes activating each coordinate and zero counting for a maximal minor, then pass by trace continuity. |
| dependency | [C1657](Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Sampled rank, trace convention and continuity in the sampling parameter. |
| dependency | [C1659](Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Complement identity for the two nullities. |
| review | [R1625](../audits/reviews/Yin_R_A1625_v1.md#finding) | Full independent check including endpoint retention, finite modifications, measurable spectra and simultaneous compact sets. |
