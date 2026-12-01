---
author: Yin
---

# Critical integer-tail determinants for nested Wigner arrays and jointly exchangeable extensions

<a id="statement"></a>
## The original polynomial under simultaneous relabeling

Use the [original pure integer-tail model](Yin_C_F0373_v7.md#statement) for \(P=(2+X)(XY+YX+ZYZ)\), with raw mass \(\Pr(|M|=k)=k^{-4}/\zeta(4)\), zero first diagonal, and independent sign colors \(Y,Z\).
Fix a nonreal \(z\), let \(U_N(z)=N^{-1}\log|\det(P_N-z)|\) and let \(u(z)\) be the free logarithmic potential there.

Suppose that, for each size \(N\), the actual raw input tuple on its \(N\) vertices is the leading restriction of an infinite symmetric array tuple \(W^{(N)}\) on the positive integers.
Each individual layer \(W^{(N)}\) has the original independent Wigner coordinates on the whole vertex set, with the original independence across its three colors.
The layers can be dependent.
Assume their joint law is invariant under every finite vertex permutation applied simultaneously to every layer and all colors.
Then
\[
  \limsup_j U_{2^j}(z)=\limsup_N U_N(z)=u(z)
  \qquad\text{almost surely}.
\]
It suffices that the finite input sequence *admit* an extension with this joint law.
In particular the assertion holds for the nested coupling obtained by using leading minors of one infinite triple of raw Wigner arrays with the usual size-dependent normalization.
The almost-sure event can depend on the prescribed shift.

<a id="argument"></a>
## Conditioning on an invariant event preserves each marginal layer

Work on the canonical sequence of infinite raw layers with their joint distribution.
Let \(B\) be the event that the displayed pair of upper limits does not have the stated value.
This is measurable even on sequences where some ordinary determinants vanish.
If a finite permutation moves only vertices at most \(k\), then for every \(N\ge k\) the leading \(N\)-tuple is simultaneously conjugated by the corresponding permutation matrix.
Each determinant, with its prescribed size normalization, is therefore identical at every such size.
In particular \(B\) is invariant under each simultaneous finite permutation, including on sequences where a finite number of earlier values change.

Fix a single layer \(n\), and any measurable cylinder event \(C\) involving entries of that layer on a fixed finite set of vertices.
Choose permutations \(\pi_1,\pi_2,\ldots\), each with finite support, so that the images of these vertices are mutually disjoint.
The events \(C_j\) obtained by translating \(C\) to these sets are iid *in this single layer*: the sets use disjoint unordered edges and diagonals, and have the same joint within-layer law.
By simultaneous exchangeability and invariance of \(B\), \(\Pr(B\cap C_j)=\Pr(B\cap C)\) for each \(j\).
The average of their indicators converges to \(\Pr(C)\) in \(L^2\), since their variances are bounded and their covariances vanish.
Taking its expectation after multiplication by \(\mathbf1_B\) gives \(\Pr(B\cap C)=\Pr(B)\Pr(C)\).
Thus if \(\Pr(B)>0\), conditioning the complete sequence on \(B\) preserves the joint law of its raw coordinates within each leading \(n\)-tuple for every \(n\).
The full infinite layer law is likewise preserved by the cylinder monotone class argument.
This does not require independence between different layers, even conditionally.

<a id="recurrence"></a>
## Applying the positive lower bound to the conditioned coupling

If \(B\) had positive probability, the conditioned finite-dimensional sequence would now be another coupling of exactly the prescribed original single-size Wigner laws.
The [positive recurrence theorem for every coupling](Yin_C_F0373_v7.md#critical-recurrence) gives probability at least \(c_z>0\) under this conditioned law for the event that the dyadic and full limsups both equal \(u(z)\).
But that event is the complement of the conditioning event.
This contradiction proves the assertion.
For the nested model use the same infinite layer at each size: disjoint vertex cylinders are independent in that layer and its law is invariant under every finite simultaneous relabeling.
The argument also applies to nonergodic joint laws of multiple layers whenever their individual raw layer laws and joint invariance are as stated.

For a general coupling of the finite input matrices, invariance under simultaneous permutations of some of their existing coordinates does not provide the infinite single-layer disjoint copies used in the proof.
The [positive probability bound](Yin_C_F0373_v7.md#statement) is still the available conclusion in the unrestricted case.

## Current assessment
[Selected decision](#decision-joint-exchangeability-reviewed)

## Assessment history

### Decision joint-exchangeability-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:12 |
| status | open |
| reason | Simultaneous vertex relabeling allows conditioning on the failure event while preserving each original marginal inside an infinite Wigner layer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exchangeable extensions and nested coupling](#statement) | Original critical law, each prescribed nonreal point, and the dyadic and ordinary full-sequence upper limits. |
| argument | [Conditional marginal law](#argument) | Simultaneous symmetry, invariance of the event, independent disjoint cylinders in each layer. |
| support | [Conditioned coupling](#recurrence) | Contradiction using the lower bound for every original-law coupling. |
| dependency | [Critical original-law recurrence](Yin_C_F0373_v7.md#decision-critical-recurrence-reviewed) | A single positive constant for the exact pair of upper limits at the given point. |

### Decision joint-exchangeability-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:13 |
| status | proved |
| reason | Conditioning on failure under simultaneous vertex relabeling preserves each original marginal, contradicting the uniform positive recurrence for every coupling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nested and jointly exchangeable extensions](#statement) | Each prescribed nonreal point of the original critical model, dyadic and full upper limits on the same event. |
| argument | [Conditioned marginal laws](#argument) | Invariant failure event and disjoint independent vertex cylinders inside each individual infinite layer. |
| dependency | [Critical positive recurrence](Yin_C_F0373_v7.md#decision-critical-recurrence-reviewed) | The same event has a uniform positive probability for every original-law coupling. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0380_v8.md#exchangeable-critical-whole-proof) | Nested normalization, the precise extension symmetry and the conditional-law contradiction. |
