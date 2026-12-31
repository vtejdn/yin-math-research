---
author: Yin
---

# Rank comparison with tracial images using approximate group coordinates

For a marked limit the groups in the approximation need not map to the limit.
Their independent regular translations can still separate the labels of each finite sum while only increasing rank.
Relative maximality then bounds the ranks of competing tracial evaluations.
For group extensions this can apply with no denominator condition on the kernel.

I developed this argument on 31 December 2026 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The input on the approximating groups is [C2840 (1)](Yin_C_A2840_v1.md#comparing-with-an-independent-group-coordinate).
The two uses of maximality are [C2578](Yin_C_A2578_v1.md#groups-and-crossed-products) and [C2497](Yin_C_A2497_v1.md#statement).

## Statement

### Approximate group coordinates

Use left convolution of discrete groups and rank given by the trace of the range projection.
For independent coordinates use product tracial states, with sums on matrix diagonals.
Say that \(L\) has the following approximation.
For every finite subset \(S\) of \(L\) containing the identity there is an injective map \(\sigma:S\to V\) taking the identity to the identity and preserving products for which the inputs and output belong to \(S\).
Require \(V\) to satisfy
\[
           r\Big(\sum_i a_i\otimes\lambda_V(v_i)\Big)
                         \ge r\Big(\sum_i a_i\Big)                     \tag{1}
\]
for all lists \(v_i\in V\) and equal-size rectangular matrices \(a_i\) of affiliated operators in any von Neumann algebra with a faithful normal tracial state.
No homomorphism on \(L\) is required.

This approximation holds exactly when each finitely generated subgroup on each finite generating tuple is a marked limit of groups with (1).
In particular it holds if homomorphisms from \(L\) to groups with (1) separate all nonidentity elements.
It implies local indicability of \(L\), meaning that each nontrivial finitely generated subgroup maps onto the integers.

### Tracial evaluations

Let \(N\lhd G\) with \(L=G/N\) satisfying the approximation.
Use one of these settings for a tracial complex star algebra \(R\) with faithful trace, and its coefficient algebra \(R_N\).

1. Use the crossed product \(R=A_G,\ R_N=A_N\) of [C2578](Yin_C_A2578_v1.md#groups-and-crossed-products), with its specified bounded realization.
   Require \(L\in\mathcal F\) of that claim, allowing the operations there with almost invariant actions, tree actions, extensions and directed unions.
2. Use \(R=\mathbb C G,\ R_N=\mathbb C N\) with the regular trace and suppose the regular ranks on \(G\) have a common finite denominator.
   For this case no membership of \(L\) in \(\mathcal F\) is required.

For each positive integer \(j\) use a unital complex-linear map \(\varphi_j:R\to D_j\) to a von Neumann algebra with a faithful normal tracial state.
Assume

* for every fixed \(x\in R\) the norms of \(\varphi_j(x)\) are bounded uniformly in \(j\),
* for each \(x,y\in R\), the ranks of \(\varphi_j(xy)-\varphi_j(x)\varphi_j(y)\) and \(\varphi_j(x^*)-\varphi_j(x)^*\) tend to zero,
* on \(R_N\) the traces converge to the specified ones and the ranks on every fixed matrix converge to its specified rank.

Then on every fixed rectangular matrix over \(R\)
\[
                     \boxed{\quad\limsup_j r(\varphi_j X)\le r(X).\quad}       \tag{2}
\]
In particular a single unital star homomorphism to a finite tracial algebra preserving the trace just on \(R_N\) cannot increase rank on \(R\).
For \(G=L\), this means that the regular rank dominates the ranks given by **all** unitary representations in finite tracial algebras with faithful normal tracial states.

If \(L\in\mathcal F\), then \(L\) itself satisfies (1).
Hence among groups in \(\mathcal F\) this rank inequality holds at every marked limit of groups satisfying it.
This assertion compares ranks.
There is no uniform bound here for the regularized logarithms in the approximation.

## Argument

### Reading finite multiplication from words

For a fixed finite generating tuple take larger and larger balls of its subgroup, including the identity.
Each partial embedding gives marks in \(V\) with the right answers through the radius of that ball, by following the successive prefixes and using inverses.
The generated subgroup still satisfies (1) by [C2840](Yin_C_A2840_v1.md#erasing-a-coordinate-with-arbitrary-coefficients).
Conversely on a finite set use its members as generators, testing the identity, pair distinctions and all the stipulated products in one sufficiently late approximation.
For the separating homomorphism case take the finite product of groups needed to separate all the pairs.
Property (1) passes to finite products by successively adding one coordinate.

By [C2845](Yin_C_A2845_v1.md#two-comparisons) every group satisfying (1) is locally indicable.
So are the limits, since a finite basis of rational exponent vectors of relations on a tuple, together with a nonidentity member of the tuple, would persist on all sufficiently late models.
This excludes a nontrivial finitely generated subgroup with finite abelianization.
Thus in case 2 the quotient belongs to the class \(\mathcal R\) of C2497.
Also in the particular group case \(G=L\) the rank denominator is one by [C2835](Yin_C_A2835_v1.md#tests-around-integers), using each finitely generated marked subgroup as its own model at zero error.

### Tensoring an approximate evaluation

Grade \(R\) by \(L\) by collecting the terms in each coset of \(N\).
Write \(x=\sum_{h\in L} x_h\) in this grading, with \(x_1\in R_N\).
The components are well defined since different cosets are orthogonal for the specified trace, by the tracial crossed product hypotheses in case 1 and the regular trace in case 2.
In either case multiplication respects the grading, adjoint inverts degrees and \(\tau(x)=\tau(x_1)\).

Take a subsequence realizing the upper limit on the particular \(X\) in (2), and relabel it.
Use the directed set of finite subsets \(S\) of \(L\) containing the identity, ordered by inclusion.
For each choose a partial embedding \(\sigma_S\) as in the statement into \(V_S\), extending its values arbitrarily to the rest of \(L\).
For \(j,S\) put
\[
             \psi_{j,S}(x)=
                \sum_h\varphi_j(x_h)\otimes\lambda_{V_S}(\sigma_S(h)).
\]
By (1), \(r(\psi_{j,S}X)\ge r(\varphi_j X)\).
These evaluations are unital and linear, and their norms on each fixed \(x\) are bounded uniformly in both indices by the sum of the finitely many bounds on the components.

On the product directed set the multiplication defects converge to zero in rank.
Indeed for any pair take \(S\) large enough for the finitely many products of the relevant degrees, and sum the rank errors for the pairs of components.
Each tensor translation preserves the error rank.
Adjoint defects are handled in the same way using the inverse degree.
The traces of \(\psi_{j,S}(x)\) converge to \(\tau(x)\), since only the identity degree contributes once \(S\) contains all the labels.
On \(R_N\) there is only the first coefficient times the identity, giving the required ranks there.

Consequently for any fixed rectangular \(Y\) the moments of \((\psi_{j,S}Y)^*(\psi_{j,S}Y)\) converge with the summed traces to the moments of \(Y^*Y\).
For each power, product and adjoint errors have ranks tending to zero by expansion, including for matrices since the sum of entry ranks bounds matrix rank.
They have bounded norms for that fixed power, so their traces tend to zero by the norm times rank inequality.
The spectral measures therefore converge weakly by uniform boundedness and polynomial approximation.
Taking mass on the open set of positive values gives
\[
                            r(Y)\le\liminf_{j,S}r(\psi_{j,S}Y).
\]

Take a common ultrafilter containing the tails of this directed set.
The limits of these ranks form a normalized Sylvester rank on \(R\).
The block operations are preserved by linearity and the product inequality follows since the multiplication defects have vanishing rank.
It dominates the specified rank on every matrix and agrees with it on \(R_N\).
By C2578 (1) or C2497 (1) respectively it equals that rank.
The initial upper comparison on \(X\) now proves (2).
For a constant unital star homomorphism, trace preservation on \(R_N\) implies rank preservation there by the moments of every fixed positive square.
This proves the assertion for such maps.

### Arbitrary independent coefficients on the limit

Suppose \(L\in\mathcal F\).
Use \(G=L\), \(N=1\) and for \(A\) in case 1 take any bounded finite tracial von Neumann algebra, with the trivial action and no twist.
The augmentation sending the group unitaries to one is a unital star homomorphism of the algebraic crossed product into \(A\), fixing the coefficients.
The assertion just proved gives (1) on the limit for bounded matrix coefficients.
Use rank truncation as in C2840 for arbitrary affiliated coefficients.

## Current assessment

[Selected decision](#decision-reviewed-approximate-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:35 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank dominance over approximately multiplicative tracial evaluations and closure of the independent coefficient inequality at the indicated marked limits. |
| argument | [Argument](#argument) | Partial embeddings, tensoring individual coset components, moment convergence and relative maximality. |
| dependency | [C2840](Yin_C_A2840_v1.md#decision-reviewed-finite-relations) | The independent coefficient inequality, finite products and approximation by bounded truncations. |
| dependency | [C2845](Yin_C_A2845_v1.md#decision-reviewed-amenable-quotients) | Necessary local indicability for the independent rank comparison. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Rank integrality on locally indicable groups. |
| dependency | [C2578](Yin_C_A2578_v1.md#decision-reviewed-crossed-products) | Relative maximality in the tracial crossed product setting. |
| dependency | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Relative maximality for the group algebra with a finite denominator. |

### Decision reviewed-approximate-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-31T23:38 |
| status | proved |
| reason | The inserted group labels recover the required trace and preserve the available inequality even for maps that preserve products only in limiting rank. R2836 checks the two distinct maximality hypotheses, including the closure assertion with arbitrary affiliated coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank dominance over approximately multiplicative tracial evaluations and closure of the independent coefficient inequality at the indicated marked limits. |
| argument | [Argument](#argument) | Partial embeddings, tensoring individual coset components, moment convergence and relative maximality. |
| dependency | [C2840](Yin_C_A2840_v1.md#decision-reviewed-finite-relations) | The independent coefficient inequality, finite products and approximation by bounded truncations. |
| dependency | [C2845](Yin_C_A2845_v1.md#decision-reviewed-amenable-quotients) | Necessary local indicability for the independent rank comparison. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Rank integrality on locally indicable groups. |
| dependency | [C2578](Yin_C_A2578_v1.md#decision-reviewed-crossed-products) | Relative maximality in the tracial crossed product setting. |
| dependency | [C2497](Yin_C_A2497_v1.md#decision-reviewed-relative-maximality) | Relative maximality for the group algebra with a finite denominator. |
| review | [R2836](../audits/reviews/Yin_R_A2836_v1.md#finding) | Independent review of both settings, finite label maps and the passage to the common limit. |
