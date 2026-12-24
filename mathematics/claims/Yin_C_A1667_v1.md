---
author: Yin
---
# Deterministic image spaces for analytic evaluations of Bernoulli intersections

A sampled subspace on the product of the integers with a group has infinitely many layers.
An equivariant analytic evaluation can collapse all layers to finitely many copies of the transverse group.
For almost every retention probability, the closure of the evaluated image is deterministic away from countably many arguments.
The proof bounds the effect of deleting one coordinate by comparing the rank losses on arbitrarily many layers.

I obtained the result for Yin on 24 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It replaces the [finite change argument on the integers](Yin_C_A1665_v1.md#finite-changes-force-zeros-of-the-minor) when the evaluation takes values in an infinite dimensional space.

## Statement

Let \(H\) be countable and \(P\) a deterministic orthogonal projection commuting with right translation on \(\ell^2(\mathbb Z\times H)\).
Take independent Bernoulli sites \(D_x\) of probability \(0<x<1\), and set
\[
            W_x=D_x\wedge P,\qquad
            Q_x=\operatorname{supp}\mathbb E W_x
\]
using weak expectation.
The projections also denote their ranges.
For \(l\in\mathbb Z\) write \(S_l\) for translation of the layers sending \(\delta_{(n,h)}\) to \(\delta_{(n+l,h)}\).

Take a deterministic norm entire family \(T(z):\ell^2(\mathbb Z\times H)\to\ell^2(H)^m\) with \(m<\infty\), commuting with the transverse right translations of \(H\).
Assume
\[
                         T(z)S_l=V_l T(z-l)                         \tag{1}
\]
for fixed transverse equivariant unitaries \(V_l\) on the output.
Then for almost every \(x\) in Lebesgue measure, for all \(z\) outside a countable set depending on \(x\),
\[
                \boxed{\quad\overline{T(z)W_x}
                         =\overline{T(z)Q_x}\quad\text{almost surely}.\quad} \tag{2}
\]
The almost sure assertion is made for each such \(x,z\).
In particular its right side is a deterministic subspace.
No independence between different evaluations is asserted.

## Argument

### Transverse dimension

Use the stationary trace \(\mathrm t_H\) given by expected diagonal sums over the transverse roots, one per layer or output type.
For countably many layers this is a faithful normal semifinite trace.
Indeed the argument [in C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) with nonnegative sums gives equality of the traces of \(A^*A,AA^*\) by translating pairs, even for infinite values.
Finite sets of whole layers give finite trace projections increasing to the identity.
For a positive field \(B\), sandwiching those projections by \(B^{1/2}\) approximates \(B\) from below by positive fields of finite trace.
Use this algebra also on any stationary extension carrying extra transverse masks.
Write \(\operatorname{rk}\) for the trace of a range projection, and \(o_n=(n,1_H)\).

Fix a finite set \(J\subset\mathbb Z\).
Let \(E_\theta\) consist of independent sites of probability \(\theta\) on these layers and no other sites.
For any transverse stationary projection \(A\) independent of this extra mask,
\[
           \lim_{\theta\downarrow0}\frac{\operatorname{rk}(E_\theta A)}
                                                  {\theta}
                   =\sum_{n\in J}\mathbb P(A_{o_n o_n}>0).           \tag{3}
\]
Indeed the range can use only the selected coordinates with positive diagonal of \(A\), giving the upper bound.
For the lower bound keep only the selected coordinates with \(A_{ii}\ge c>0\), denoting their projection by \(B\).
Then
\[
           \mathrm t_H\!\left((B(A-\operatorname{diag}A)B)^2\right)
                                                          \le |J|\theta^2 .
\]
This follows by summing squared entries in each root column, since the thinning of its two distinct indices is independent conditionally on \(A\).
On the kernel of \(BAB\) inside \(B\) the displayed off-diagonal operator has norm at least \(c\) on each unit vector.
Thus the dimension of that kernel is at most \(|J|\theta^2/c^2\).
The rank of \(BA\) is the rank of \(BAB\) and is bounded by the rank of \(E_\theta A\).
Dividing by \(\theta\) and then taking \(c\downarrow0\) proves (3).

For a fixed \(x,z\) abbreviate
\[
               W=W_x,\qquad N=W\cap\ker T(z).
\]
Removing the extra mask from the sample replaces \(W\) by \(W'=W\cap\ker E_\theta\).
The loss in rank satisfies
\[
          \operatorname{rk}(T(z)W)-\operatorname{rk}(T(z)W')
                       =\operatorname{rk}(E_\theta W)
                                           -\operatorname{rk}(E_\theta N).
                                                                    \tag{4}
\]
Indeed the common kernel of the two maps on \(W\) has complement there of trace at most \(m+|J|\) by the stacked map.
Restrict to this complement, removing the common kernel from each of \(W,W',N\).
The identity now follows by subtracting kernel dimensions inside a finite trace space, since the joint kernel has been removed.
Here (3) applies to both \(W,N\).
Consequently the left side in (4), divided by \(\theta\), converges to
\[
              \sum_{n\in J} a_n(x,z),\qquad
              a_n(x,z)=\mathbb P(W_{o_n o_n}>0,\ N_{o_n o_n}=0).    \tag{5}
\]

### A uniform bound over all finite layer sets

Define
\[
             g(x)=\sup_z\operatorname{rk}(T(z)W_x).
\]
It is nondecreasing by common uniform marks for the original bits and is bounded by \(m\).
For a fixed \(x\), all but countably many \(z\) attain the supremum by [C1666](Yin_C_A1666_v1.md#statement).
This applies in the transverse algebra since the output has finite trace and \(T(z)W_x\) is norm entire there.

Take \(\theta_l=1/l\), \(l\ge2\).
For almost every \(x\in(0,1)\),
\[
             \liminf_l\frac{g(x)-g((1-\theta_l)x)}{\theta_l}<\infty .
                                                                    \tag{6}
\]
Indeed the integrals of these nonnegative quotients over the unit interval are at most \(m\) by change of variable and boundedness, so Fatou applies.

Fix such an \(x\).
Outside one countable set of \(z\), the rank takes its supremum simultaneously for all the following masks.

* The original \(D_x\) and the samples at probabilities \((1-\theta_l)x\).
* \(D_x\) with the extra mask removed on \(J\), for each finite \(J\) and \(\theta=\theta_l\).

This follows by applying C1666 to each of the countably many transverse stationary laws.
For singleton \(J\) the rank after removal then has the same value for every layer, since the laws for different layers are translates and (1) preserves the supremum over \(z\).
By (5) all \(a_n(x,z)\) are equal for such a \(z\).
For any finite \(J\) the thinned mask still contains a coupled sample at probability \((1-\theta_l)x\), by performing the same extra deletion also on the remaining layers.
Consequently (5) bounds \(\sum_{n\in J} a_n(x,z)\) by the finite quantity in (6).
The equal nonnegative terms must all vanish.

### Finite changes

Take \(x,z\) as above.
Almost surely at every coordinate on which some vector of \(W\) is nonzero, a vector of \(N\) is also nonzero there, by (5), stationarity in \(H\) and countability.
Deleting any one site from the original sample therefore preserves \(T(z)W\).
Indeed if correction is needed at that coordinate, subtract a multiple of the indicated vector in \(N\) to make it zero without changing the image.
This argument uses actual vectors even when the image is not closed.

Every fixed finite pattern has positive conditional probability given the remaining bits.
Thus almost surely the preceding property holds at all finite modifications of the original sample, including additions, and the closure of the image is unchanged by any such modification.
Its projection is measurable by the range projection construction.
Each matrix entry is almost surely constant since events concerning it are independent of every finite collection of coordinates, hence independent of themselves by approximation by cylinder events.
This gives a deterministic image closure \(L\) almost surely.

For a vector in \(Q_x^\perp\), the expected squared norm of its projection onto \(W\) is zero.
By separability this gives \(W\subseteq Q_x\) almost surely and thus \(L\subseteq\overline{T(z)Q_x}\).
Conversely \(W\) annihilates \(T(z)^*L^\perp\) almost surely, so \(Q_x\) does also by taking expectation.
This gives the other inclusion in (2).

## Current assessment

[Selected decision](#decision-reviewed-transverse-images)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:18 |
| status | open |
| reason | The semifinite rank identity, thinning limit, order of exceptional sets and tail argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | For almost every retention probability an entire equivariant evaluation has deterministic image closure at all but countably many arguments, for each argument almost surely. |
| argument | [Argument](#argument) | Compute the first rank loss under sparse deletion on a finite set of layers, compare all translates by generic rank, and correct any finite change using the kernel of evaluation. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Root trace calculation extended here to countably many layers. |
| dependency | [C1666](Yin_C_A1666_v1.md#decision-initial) | Countable exceptional set for the rank of an entire family with finite trace output. |

### Decision reviewed-transverse-images

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:20 |
| status | proved |
| reason | I accept the proof after independent inspection of the finite trace rank differences inside the semifinite space, the exceptional parameters and the simultaneous coordinate correction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | For almost every retention probability an entire equivariant evaluation has deterministic image closure at all but countably many arguments, for each argument almost surely. |
| argument | [Argument](#argument) | Compute the first rank loss under sparse deletion on a finite set of layers, compare all translates by generic rank, and correct any finite change using the kernel of evaluation. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Root trace calculation extended here to countably many layers. |
| dependency | [C1666](Yin_C_A1666_v1.md#decision-reviewed-entire-rank) | Countable exceptional set for the rank of an entire family with finite trace output. |
| review | [R1627](../audits/reviews/Yin_R_A1627_v1.md#finding) | Full independent check including the sparse rank limit, the layer comparison and identification by weak expectation. |
