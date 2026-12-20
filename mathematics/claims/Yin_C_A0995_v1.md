---
author: Yin
---

# An integral witness at a prescribed conjugacy class on a direct power

A nonconstant complex center-valued rank can be detected by an integral matrix on a direct power.
We remove the bounded nilpotence hypothesis of [C789](Yin_C_A0789_v1.md#statement) for detection in the rank closure and specify the conjugacy class in advance.
No torsion hypothesis is needed.
The word in the direct power only uses copies of the given word and its inverse, in a fixed order.

The single-class transfer and the number of doublings also follow by iterating [C453, (7)](Yin_C_A0453_v1.md#a-central-pairing-under-extension-of-the-coefficient-field).
See its [group application](Yin_C_A0453_v1.md#passing-from-integral-to-complex-center-valued-ranks) for infinite-order elements of finite conjugacy class.
The comparison with C789 concerns its detection step only.

## Statement

### A single class

Let \(G\) be a discrete group with group von Neumann algebra \(M_G\), affiliated algebra \(U_G\) and group trace \(\tau_G\).
Write \({\rm t}\) for its sum on matrix diagonals.
Use left convolution and put
\[
  Z_G(X)=E_{Z(M_G)}\big(\operatorname{Tr}\pi_{\ker X}\big),\qquad
  a_g(X)=\tau_G(g^{-1}Z_G(X)).
\]
Here \(\operatorname{Tr}\) sums the diagonal entries.
For \(g\in G\) define
\[
               g[0]=g,\qquad
               g[j+1]=(g[j],g[j]^{-1})\in G^{2^{j+1}}.              \tag{1}
\]
Suppose \(g\ne1\) and \(a_g(X)\ne0\) for some matrix over \(\mathbb CG\).
Then there exist \(j\ge0\) and an integral group-ring matrix \(Y\) on \(G^{2^j}\) with
\[
                              a_{g[j]}(Y)\ne0.                      \tag{2}
\]
In fact the nonzero coefficient in (2) is real.
The index \(j\) in (2) may be taken at most the length \(r\) of any list of complex scalars generating a coefficient ring for \(X\) over \(\mathbb Z\), provided the ring after each step before the last is stable under conjugation.
In particular a single complex parameter requires at most the square \(G^2\).
A finite list always suffices.
All direct powers used here preserve finite generation, finite presentation when present, and torsion-freeness when present.

### Consequences at all powers

Let \(G\) be any discrete group and \(H\lhd G\) any normal subgroup.
The following are equivalent.

1. For every \(m\ge1\) all \(Z_{G^m}(X)\) of complex group-ring matrices belong to \(M_{H^m}\).
2. The same holds for all integral matrices just on the powers \(G^{2^j}\), \(j\ge0\).

For \(H=\{1\}\) the condition says that all these center-valued nullities are scalar.
Equivalently the canonical rank on each \(\mathbb C[G^m]\) is extreme among all normalized Sylvester matrix ranks there.
When \(G\) has bounded finite subgroup orders, one may also take \(H\) to be its largest finite normal subgroup and test support on the full finite normal part of each power.

With \(E_k(G)\) denoting the actual rank closure of the star-regular closure of \(kG\), any nontrivial central projection in \(E_{\mathbb C}(G)\) implies a nontrivial central projection in \(E_{\mathbb Q}(G^{2^j})\) for some \(j\).
There is no assertion of finite-stage attainment in the smaller star-regular ring when it is not rank closed.

## Argument

### Complex weights without choosing signs separately

For a finite tracial algebra \(M\), a unital star subring \(A\) of its affiliated algebra, and any bounded central \(h\) now **not required to be selfadjoint**, define
\[
                  h[0]=h,\qquad h[j+1]=h[j]\otimes h[j]^* .
\]
Use the rings \(A^{[m]}\) and weighted rank convention of [C994](Yin_C_A0994_v1.md#a-linear-functional-on-ranks).
The one-scalar assertion there holds if the tests use \(h\) on \(A\) and \(h\otimes h^*\) on \(A^{[2]}\).
Indeed vanishing extends to the respective rank closures of the star-regular closures by the same step function argument with complex weights, or by applying it to the real and imaginary parts separately within each algebra.
For the tensor corner \(K\) of [C994, (4)](Yin_C_A0994_v1.md#one-tensor-square) the equality is now
\[
  {\rm t}((h\otimes h^*)K)
          =\sum_{\lambda,j}
             \left|{\rm t}\big(h(K_j(\lambda)-K_{j-1}(\lambda))\big)\right|^2.
                                                                    \tag{3}
\]
This follows by expanding the two weights independently on central projections in [the cut calculation](Yin_C_A0994_v1.md#the-sum-of-squares).
The second weight conjugates the first pairing since each increment is a projection.
The series is absolutely convergent by the dimension bound there.
Thus the same argument gives the conclusion at every scalar on the rectangular pencil, and on every matrix polynomial by the auxiliary equations.
Iteration uses exactly \(h[j]\) in the \(2^j\)-th tensor power.

In fact for the one-step assertion it suffices to assume that the **real part** of the second test vanishes on the original tensor ring.
Only that part is needed in (3).
For the group application the weights at every stage will have real group coefficients.
For such matrices the coefficients of their kernel projections are real.
Indeed coefficientwise conjugation on the standard group Hilbert space commutes with the matrix and therefore preserves its kernel and orthogonal projection.
A finite conjugacy class average of any such diagonal coefficient is real as well.

### From tensor weights to group words

The Fourier coefficients of a central element are constant on conjugacy classes and square summable, so \(g\) in the hypothesis must have finite conjugacy class.
Let
\[
              h=\frac{1}{|\operatorname{Cl}_G(g)|}
                          \sum_{s\in\operatorname{Cl}_G(g)} s^{-1}.
\]
It is central and \(\tau_G(h)=0\).
The trace pairing with the center gives
\[
                    a_g(X)={\rm t}(h\,\pi_{\ker X}).
\]
In fact the coefficients of a central element at all members of this class agree, and expectation onto the center preserves the pairing with \(h\).

For \(A=\mathbb ZG\), \(A^{[m]}\) in the product representation is precisely \(\mathbb Z[G^m]\).
The Hilbert tensor of the regular representations has the product trace and the regular action of the direct product.
Conjugacy classes in a product are products of classes.
Therefore \(h[j]\) is exactly the normalized class average of the inverse of \(g[j]\).
It has trace zero, so the weighted rank is the negative of the weighted kernel dimension.
If (2) failed for every \(0\le j\le r\), all the rank tests with these weights would vanish.
The scalar extension just proved would imply \(a_g(X)=0\), a contradiction.
The reality assertion holds by the preceding observation, in fact for every integral witness.
This proves the first part.
A presentation for a finite direct power uses copies of the presentations with all generators from different copies commuting, and torsion-freeness follows coordinatewise.

### Support and central projections

The forward implication for \(H\) is immediate.
If the first condition fails, choose an \(X\) on \(G^m\) and a nonzero Fourier coefficient of its central dimension outside \(H^m\).
This is possible since the trace-preserving subgroup expectation retains exactly those Fourier coefficients in the subgroup, by the trace pairing with group elements.
Pad the group with identity coordinates to a power of two.
The kernel projection is unchanged under amplification by the identity and the center-valued nullity becomes \(Z_{G^m}(X)\otimes I\).
Indeed the tensor is central and the trace pairing with any central element is unchanged on passing to the slice by the extra trace, which commutes with the first factor and lies in its center.
The padded coefficient therefore survives.
Applying the first part in this larger group gives an integral witness on a power of two, still outside the corresponding power of \(H\) by (1).
This contradicts the second condition.

The scalar case is the [extremality criterion of C991](Yin_C_A0991_v1.md#consequences), since center-valued image rank and nullity sum to the width.
In the bounded torsion case the finite normal subgroups have a largest member by taking products and using the size bound.
Its power is the largest one in each direct power since coordinate projections carry finite normal groups to finite normal groups.

Finally a nontrivial central projection of \(E_{\mathbb C}(G)\) gives a nonconstant complex center-valued rank on \(G\) by [C991, (1)](Yin_C_A0991_v1.md#the-rank-interval).
The first part gives an integral matrix with nonconstant center-valued nullity on the indicated power.
All spectral projections of this nullity belong to \(E_{\mathbb Q}\).
For clarity the comparison proof of [C991](Yin_C_A0991_v1.md#central-projections-and-comparison-inside-the-closure) uses here only the following operations on the rank-closed ring.
The kernel projection belongs to the ring by matrix regularity.
Joins, meets and orthogonal remainders stay in it by rank limits.
For two projections, take a maximal orthogonal collection of pairs of equivalent pieces over that ring and sum the two families of inverse maps by rank completeness.
A nonzero compressed matrix between the remainders would give another pair by its two supports and relative inverse.
The remainders therefore have disjoint central supports.
These supports are themselves in the ring by joining the ranges of all left translates there.
They are central in the von Neumann algebra since the ring contains all group elements.
Comparing \(l\) copies of the kernel projection to \(k\) copies of the identity thus gives central cuts at each rational level \(k/l\), and monotone joins give all strict upper spectral projections, exactly as in C991.
None of these steps need multiplication by arbitrary complex scalars inside the smaller ring.
A strict upper cut of a nonconstant nullity therefore gives the required nontrivial central projection.

## Current assessment

[Selected decision](#decision-reviewed-weighted-class)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:21 |
| status | open |
| reason | Remove the bounded nilpotence assumption for detecting a complex central rank change by integral matrices and keep track of the exact Fourier coordinate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral witness on a power of two at the recursively specified class, scalar-count bound, all-power equivalence on normal Fourier supports, extremality and detection of a nontrivial central projection in the rational rank closure. |
| argument | [Argument](#argument) | Complex central weights, conjugate tensor factors, the group algebra and class averages, padded tests, and central comparison over the rational rank closure. |
| dependency | [C994](Yin_C_A0994_v1.md#decision-reviewed-weight-detection) | Weighted tensor identity at two central cuts, passage to both closures, the one-scalar implication and the iteration extended here to conjugate weights. |
| dependency | [C991](Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | The extreme point criterion and central comparisons, including the actual operations needed over the smaller ring. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Matrix regularity and rank continuity over the rational coefficient ring. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Conditional expectations and trace pairing. |
| support | [C789](Yin_C_A0789_v1.md#decision-reviewed-integral-detection) | Earlier bounded nilpotence hypothesis and its stronger finite-stage setting. |

### Decision reviewed-weighted-class

| Field | Value |
| --- | --- |
| date | 2026-12-20T17:34 |
| status | proved |
| reason | The conjugate pairing preserves the specified classes under doubling. The conclusion about projections is at the level of rank closure. The single-class transfer for bounded rings was already available from C453. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral witness on a power of two at the recursively specified class, scalar-count bound, all-power equivalence on normal Fourier supports, extremality and detection of a nontrivial central projection in the rational rank closure. |
| argument | [Argument](#argument) | Complex central weights, conjugate tensor factors, the group algebra and class averages, padded tests, and central comparison over the rational rank closure. |
| dependency | [C994](Yin_C_A0994_v1.md#decision-reviewed-weight-detection) | Weighted tensor identity at two central cuts, passage to both closures, the one-scalar implication and the iteration extended here to conjugate weights. |
| dependency | [C991](Yin_C_A0991_v1.md#decision-reviewed-tracial-interval) | The extreme point criterion and central comparisons, including the actual operations needed over the smaller ring. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Matrix regularity and rank continuity over the rational coefficient ring. |
| dependency | [C839](Yin_C_A0839_v1.md#gluing-the-tracial-data) | Conditional expectations and trace pairing. |
| support | [C789](Yin_C_A0789_v1.md#decision-reviewed-integral-detection) | Earlier bounded nilpotence hypothesis and its stronger finite-stage setting. |
| support | [C453](Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Prior bounded-ring transfer by (7), with the inverse-class recursion in its group application. |
| review | [R953](../audits/reviews/Yin_R_A0953_v1.md#finding) | Full review including real part tests, the prescribed sequence of words, support on all powers and the rational comparison without a finite-stage claim. |
