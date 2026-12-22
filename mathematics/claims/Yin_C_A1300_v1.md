---
author: Yin
---

# Bounded degree on subsets and a common tail for affiliated operators

For a fixed degree, a family of polynomials in indicator variables with values in affiliated operators cannot have all its singleton increments separated from zero in measure while the values on the entire cube have a common tail with finite logarithmic integral.
Inputs of degree one need not have the same distribution.
The higher degree assertion uses a restriction of the cube on which all the highest coefficients tend to zero in measure.

I developed this argument for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S3](../strategies/Yin_S_A0003.md#route).
It is the estimate needed when the two-coordinate calculation of [C1290](Yin_C_A1290_v1.md#two-distinguished-blocks) is replaced by higher alternating differences.
A comparison with the local [partial sum estimate](Yin_C_A1279_v1.md#partial-sums) and a search on unconditional sums bounded in measure and low degree on subsets supplied the first-degree phase argument there.
We use its proof for varying laws and give the reduction in degree here.

## Statement

Fix \(d\ge1\) and a probability law \(\mu\) on \([0,\infty)\) with
\[
                        \int\log(1+t)\,d\mu(t)<\infty .
\]
Work in any von Neumann algebra with a faithful normal tracial state, allowing the algebra to vary.
For an affiliated operator \(X\) write
\(D_X(t)=\tau\mathbf1_{(t,\infty)}(|X|)\), and let \(F(t)=\mu((t,\infty))\).

Let \(A(S)\) be affiliated operators indexed by subsets of a finite set \(I\), with
\[
        A(\varnothing)=0,\qquad
        A(S)=\sum_{\varnothing\ne E\subseteq S,\ |E|\le d} b_E,
        \qquad D_{A(S)}(t)\le F(t)\quad(t>0).                       \tag{1}
\]
Use affiliated sums and no commutation hypothesis.
For each \(\epsilon>0\) the number of \(i\) with \(D_{A(\{i\})}(\epsilon)\ge\epsilon\) is bounded in terms of \(d,\mu,\epsilon\) alone.

In particular, suppose \(A(\varnothing)=0\) and \(|A(S)|\) has law \(\mu\) for **every** nonempty subset at arbitrarily large sizes.
If
\[
             \sum_{J\subseteq\{1,\ldots,d+1\}}(-1)^{d+1-|J|}
                         A\left(\bigcup_{j\in J} S_j\right)=0          \tag{2}
\]
for all pairwise disjoint nonempty \(S_1,\ldots,S_{d+1}\) at those sizes, then \(\mu=\delta_0\).
The same conclusion holds when the differences in (2) tend uniformly to zero in measure along those sizes.
Here uniformity means the maximum of \(D_X(t)\) over the indicated differences \(X\) tends to zero for each \(t>0\).
No positive power moment of \(\mu\) is required.

## Argument

### A common bound for subset sums

In degree one suppose there are \(n\) such indices and retain just them, with \(a_i=A(\{i\})\).
We detail the changes to [C1279](Yin_C_A1279_v1.md#bounded-linear-combinations-in-measure).
We may take \(0<\epsilon<1\), by decreasing the threshold.
For any complex \(z_i\) of modulus at most one, the four real components from the positive and negative parts of the real and imaginary parts have binary expansions.
Consequently at level \(l\ge1\) the sum \(\sum z_i a_i\) uses at most four subset sums with multipliers of modulus \(2^{-l}\).
The right cuts of those subset sums at \(R2^{l/2}\) intersect at trace cost at most \(4\sum_{l\ge1}F(R2^{l/2})\).
On the intersection the norm is bounded by \(4R\sum_{l\ge1}2^{-l/2}\).
As in C1279 one can first cut all the finitely many \(a_i\) at a further common bound to identify the converging series, then let that bound tend to infinity.
The tail sum tends to zero as \(R\) increases by the logarithmic moment.

Put \(\rho=\epsilon/8\) and choose \(K\) from this estimate to make the mass above \(K\) less than \(\rho/2\) throughout the polydisk.
Take \(L>\epsilon\) with \(nF(L)<\rho/2\), and set \(c_i=a_i\mathbf1_{[0,L]}(|a_i|)\).
By restriction to the common right cut the combinations of the \(c_i\) have mass less than \(\rho\) above \(K\), while \(D_{c_i}(\epsilon)>3\rho\).

For \(T=\sum z_i c_i\), the [trace logarithm argument in C1279 (4)](Yin_C_A1279_v1.md#averaging-one-complex-coefficient) gives
\[
  \partial_{\bar z_i}\partial_{z_i}\tau\log(1+T^*T)
       =\|(1+TT^*)^{-1/2}c_i(1+T^*T)^{-1/2}\|_2^2
       \ge c,\qquad c=\rho\epsilon^2/(1+K^2)^2.
\]
Indeed the compression of \(c_i\) by the left and right cuts of \(T\) at \(K\) still has at least \(\rho\) of trace above \(\epsilon\), by the two codimension bounds.
The circle mean inequality in each variable and then the [sublinear upper estimate](Yin_C_A1279_v1.md#the-sublinear-upper-bound) give
\[
          nc\le 2\log n+\sum_i\tau\log(1+c_i^*c_i/n)
                   \le 2\log n+n\int\log(1+t^2/n)\,d\mu(t).
\]
The last comparison uses domination of each tail for an increasing function, as follows also by integrating its nonnegative derivative.
The right side is \(o(n)\) by domination by \(2\log(1+t)\) in the integral.
This bounds \(n\), proving the degree one assertion.

### Removing the highest degree

We use the [tracial ultraproduct limit for operators tight in measure in C1191](Yin_C_A1191_v1.md#taking-limits).
In particular, given finitely many sequences tight in singular law, we can take simultaneous affiliated limits preserving finite sums.
A sequence tending to zero in measure has zero limit, and the singular laws are the weak limits along the ultrafilter.
This applies without any control of operator norms.
Equivalently, take the ultraproducts of the bounded transforms, whose moduli have no mass at one by tightness, and recover the affiliated elements using spectral cuts.
A common tail bound \(F\) passes to the limit by continuous approximation from below on \((t,\infty)\).
A mass lower bound \(\epsilon\) on \((\epsilon,\infty)\) passes to the closed interval \([\epsilon,\infty)\) by continuous approximation from above there.

Suppose \(d\ge2\) and arbitrarily many singletons violate the proposed bound in degree \(d\).
Restrict to \(n\) of those indices.
For fixed \(D\) of size \(d-1\) consider the alternating difference on subsets \(S\) of its complement
\[
           \sum_{J\subseteq D}(-1)^{|D|-|J|} A(S\cup J)-b_D
                       =\sum_{i\in S} b_{D\cup\{i\}} .              \tag{3}
\]
Indeed only terms containing \(D\) survive before subtracting the constant.
The coefficient \(b_D\) is the alternating sum at \(S=\varnothing\).
Thus the partial sums on the right have tails bounded by
\[
                          \min(1,2^d F(t/2^d)).
\]
Intersect the \(2^d\) right cuts at \(t/2^d\) and use the triangle inequality there.
This nonincreasing right-continuous bound is a probability tail on the positive half-line, allowing an atom at zero, and its logarithmic integral is finite by change of variable.

For any fixed \(\delta>0\), the first-degree result applied to (3) bounds the number of \(i\) with \(D_{b_{D\cup\{i\}}}(\delta)\ge\delta\) by a constant \(C_\delta\) independent of \(D,n\).
Hence at most \(C_\delta\binom n{d-1}\) sets of size \(d\) have that property.
A uniformly chosen \(m\)-subset, \(m\ge d\) fixed, contains an expected number at most
\[
                     C_\delta\binom n{d-1}
                           \binom md\big/\binom nd
\]
of them.
For large \(n\) this is less than one.

For each fixed \(m\) take such a restriction with none of the indicated sets, for a sequence \(\delta\downarrow0\).
Relabel on a common \(m\)-set.
All \(A(S)\) have the required common tail and all coefficients are finite alternating sums of those values, hence tight in measure.
In their simultaneous affiliated limits the degree \(d\) coefficients vanish.
The remaining polynomial has the original tail bound and each singleton still has mass at least \(\epsilon\) above \(\epsilon/2\).
This gives degree at most \(d-1\) examples for arbitrarily large \(m\), contrary to induction at \(\epsilon/2\).
This proves (1).

### Differences on disjoint subsets

On a fixed finite set every \(A\) with \(A(\varnothing)=0\) has the unique expansion of the form in (1) with all degrees allowed, by
\[
                    b_E=\sum_{J\subseteq E}(-1)^{|E|-|J|} A(J).
\]
Summing over \(E\subseteq S\) recovers \(A(S)\) by cancellation.
The left side of (2) sums the coefficients contained in the union and meeting each of its \(d+1\) blocks, since missing a block gives cancellation.
Consequently (2) forces all coefficients above degree \(d\) to be zero.
For a set of size \(d+1\) partition it into singletons.
For a larger set take any partition into \(d+1\) nonempty blocks and use induction on size to remove all proper subsets meeting them all.

If (2) holds only up to the stated errors, restrict to a fixed \(m\)-set and take simultaneous limits as before.
The law \(\mu\) is retained on every nonempty subset of this set, and (2) holds exactly.
This gives examples with (1) for every \(m\).
If \(\mu\ne\delta_0\), a small enough positive \(\epsilon\) satisfies \(F(\epsilon)\ge\epsilon\), contradicting the singleton bound.
The exact case follows as well.

## Current assessment

[Selected decision](#decision-reviewed-subset-differences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:29 |
| status | open |
| reason | The common tail version of the phase estimate, degree reduction and difference criterion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound on the number of large singletons and both versions of (2). |
| argument | [Argument](#argument) | First degree estimate, (3), counting, limits at fixed cardinality and cancellation on each partition. |
| dependency | [C1279](Yin_C_A1279_v1.md#argument) | Binary approximation, circle averages with both spectral cuts and sublinear upper estimates in degree one. |
| dependency | [C1191](Yin_C_A1191_v1.md#taking-limits) | Simultaneous affiliated limits under tightness in measure. |

### Decision reviewed-subset-differences

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:32 |
| status | proved |
| reason | I accept the proof. Only a common dominating tail enters the degree one bound. The restriction argument then removes the highest coefficients simultaneously at each fixed size, including a possible atom at the singleton threshold. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform bound on the number of large singletons and both versions of (2). |
| argument | [Argument](#argument) | First degree estimate, (3), counting, limits at fixed cardinality and cancellation on each partition. |
| dependency | [C1279](Yin_C_A1279_v1.md#argument) | Binary approximation, circle averages with both spectral cuts and sublinear upper estimates in degree one. |
| dependency | [C1191](Yin_C_A1191_v1.md#taking-limits) | Simultaneous affiliated limits under tightness in measure. |
| review | [R1251](../audits/reviews/Yin_R_A1251_v1.md#finding) | R1251 checked the phase estimate, common tail, counting, joint limits and disjoint block test for both exact equations and uniform errors in measure. |
