---
author: Yin
---

# Scalar tests throughout the first signed interval of norm exponents

At norm excess \(2^{-\alpha N}\) with \(1/3<\alpha<1/2\), the rank and determinant obstructions for large square integral matrices reduce in both directions to two families of scalars.
The labels are arbitrary generators of a noncyclic subgroup.
Each scalar uses their ordered product as the fourth term, with the coefficient table determined by two pairs of coprime integers supported on the primes two and three.

I obtained the equivalences on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [the forward restriction of C1781](Yin_C_A1781_v1.md#statement), [the kernel cost of C1782](Yin_C_A1782_v1.md#statement) and [the realizations of C1783](Yin_C_A1783_v1.md#statement).

## Statement

Fix a nonempty family of torsion-free groups, possibly a single group.
Use the regular or full norm, with the same choice throughout.
Write \(\nu,\rho,\mathcal P\) for the regular nullity, rank and logarithmic integral omitting zero with summed trace.
Fix \(1/3<\alpha<1/2\).
Use the following two collections over the given groups.

* At each size \(N\), take all integral \(N\)-square matrices \(B\) with
  \[
                 \|B\|\le3/\sqrt2+2^{-\alpha N}.
  \]
* Take all [scalars \(T\) of C1783](Yin_C_A1783_v1.md#statement), with their factor presentations.
  Explicitly \(T=u+va+wb+zab\), where \(a,b\) generate a noncyclic subgroup and
  \[
    \begin{pmatrix}u&w\\v&z\end{pmatrix}
          =\operatorname{diag}(p_0,p_1) M\operatorname{diag}(q_0,q_1),
    \qquad
    M=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
       \quad\text{or}\quad
      \begin{pmatrix}-2&1\\-1&1\end{pmatrix}.
  \]
  The four factors are nonzero signed integers with no prime factors except two and three, coprime within each pair.
  Set \(L=\sqrt{p_0^2+p_1^2}\sqrt{q_0^2+q_1^2}\).

### Equivalences

Each row gives equivalent obstructions.
The matrix column applies for every sufficiently large \(N\).
Equivalently it may be required for arbitrarily large \(N\).
In the last row the infimum is taken separately at each size and the scalar coefficient choice is fixed while the groups and labels in the family may vary.

| Matrix obstruction | Scalar obstruction |
| --- | --- |
| A nonintegral rank | A noninjective \(T\) |
| A logarithm \(-\infty\) | A logarithm \(-\infty\) |
| A logarithm \(-\infty\) on an injective matrix | A logarithm \(-\infty\) on an injective \(T\) |
| A negative logarithm on an injective matrix | A negative logarithm on an injective \(T\) |
| Infimum \(-\infty\) for the logarithms | Infimum \(-\infty\) at one fixed coefficient table |

The same conclusions hold with \(2^{-\alpha N}\) replaced by \(K2^{-N/2}\) for **some** constant \(K>0\) independent of \(N\), allowed to depend on the obstruction.
With this latter bound at a fixed \(K\), only finitely many coefficient tables are needed for the forward implications.
The existence of a matrix obstruction at that \(K\) is not asserted from every scalar witness.

### Quantitative comparison

Write \(E_N\) for the infimum of \(\mathcal P(B)\) and put
\[
  I(x,y)=\min\left(0,\ \inf_{\log L\le x}
               \big\{\mathcal P(T)+\nu(T)\log(yL)\big\}\right),
                               \qquad x\ge0,\quad y>0 ,
\]
where the infimum on an empty set is \(+\infty\).
For \(2^{-\alpha N}\) there are \(0<c<1<C\) depending only on \(\alpha\) such that for every sufficiently large \(N\)
\[
                     I(CN,cN)\le E_N\le I(cN,CN).                 \tag{1}
\]
In particular a lower bound \(-O(N)\) for these matrices for all sufficiently large \(N\) is equivalent to a lower bound \(-O(\log L)\) for the scalars.
The latter is the logarithmic height bound since the largest coefficient modulus is between \(L/2\) and \(2L\).

## Argument

### Passing to an ordinary maximal minor

Take \(t=\lfloor\alpha N\rfloor-3\) for the first bound.
For the bound with fixed \(K\) take \(t=\lfloor N/2\rfloor-O_K(1)\), with a large enough constant.
The regular norm satisfies the squared bound of [C1781 (1)](Yin_C_A1781_v1.md#statement) in both cases since the full norm dominates it.
We have \(6t-2N\to\infty\).

Consider a matrix with nonintegral rank or negative logarithm.
Use the sole noncyclic component, passing to its adjoint if the central orientation requires it.
All other components have integer ranks and nonnegative logarithms.
The ordinary maximal minor in [C1777](Yin_C_A1777_v1.md#choosing-a-maximal-minor) gives an actual square submatrix \(F\) of that component.
Its commuting determinant is the table of \(gT\) in C1781, where \(g\ge1\) is the removed common factor.
Its order \(r\) is the commuting generic rank of the component.

The ranks of \(F\) and the component are equal.
Indeed [C1776 (3)](Yin_C_A1776_v1.md#statement) applies both to the component, for which (2) there is excluded, and to its full square minor, with the same ordered scalar.
Both ranks are \(r-1+\rho(T)\).
Thus the logarithm on the component dominates \(\mathcal P(F)\) by the singular value comparison at equal positive mass in [C1776](Yin_C_A1776_v1.md#minors-with-a-separated-determinant).

To use C1782 for the second pairing, move the second label from its row incidence to its column incidence.
This preserves the product \(b\) from the column port to the row port, as both end edges are traversed from column to row.
A common translation on the internal vertices of this attachment makes the change and restricts to the corresponding rows and columns of the minor.
The same numerical determinant table is obtained since the two incidences are used together in every matching.
The ordered scalar is therefore unchanged as well.

The minor has all four initial stretches through at least \(t-511\) internal degree-two vertices by [the two-state argument of C1781](Yin_C_A1781_v1.md#the-graphs-seen-between-two-copies-of-the-square).
The original lengths of the two coefficient pairs in product give \(gL\).
Using [C1782 (1)](Yin_C_A1782_v1.md#statement) now gives for some absolute \(c_0>0\) and all sufficiently large \(N\)
\[
       \mathcal P(B)\ \ge\ \mathcal P(T)+\log g+
                                             \nu(T)\log(c_0 NL).  \tag{2}
\]
Indeed scaling the scalar adds \(\rho(T)\log g\), and the kernel term supplies the remaining \(\nu(T)\log g\).
We have \(\log L=O(N)\) by C1781, or \(O_K(1)\) at the second scale.

### Equivalences and the two infima

The scalar is nonzero since the four group elements are distinct.
Thus a noninteger rank forces \(0<\rho(T)<1\).
The forward implications for logarithms follow from (2), and injectivity passes from a square by C1781.
For the infimum at any one sufficiently large size, the height bound leaves only finitely many tables, so at least one must have infimum \(-\infty\).

Conversely use [C1783](Yin_C_A1783_v1.md#statement) for any fixed coefficient table at every sufficiently large \(N\).
Its full norm bound works for the first scale since \(\alpha<1/2\), and for some fixed \(K\) on the second scale.
The constructed nullity equals the scalar one and is always less than one.
An injective scalar keeps its logarithm exactly, and negative divergence always persists.
For an infimum \(-\infty\) the correction at each fixed \(N\) is bounded above independently of the group and the labels, as the table is fixed.
This proves all the equivalences.

For (1), the forward implication is (2) and the height bound, since only negative values need testing.
In reverse choose \(c\) small enough that the realization size is admissible and its norm bound is satisfied simultaneously for \(\log L\le cN\).
Indeed if \(C_1\) is the absolute constant in C1783, it suffices to have \(C_1c<1\) and \(C_1c<(1/2-\alpha)\log 2\).
Use the upper logarithmic bound there, and include zero via the identity matrix.
This proves (1) after increasing \(C\) and decreasing \(c\) as needed.

A logarithmic height bound gives the matrix bound by (1), since \(cN\ge1\) eventually.
Given the matrix bound choose \(N\) above its fixed starting size and just large enough to have \(cN\ge\log L\) as well.
Then \(N=O(\log L)\) since \(L\ge2\).
The upper comparison in (1) gives a lower bound for \(\mathcal P(T)\) after subtracting at most \(\log(CNL)=O(\log L)\).
Finally each factor pair has a largest entry at least its Euclidean length divided by \(\sqrt2\), and the entries of \(M\) have moduli between one and two.
This verifies the height interpretation.

## Current assessment

[Selected decision](#decision-reviewed-first-signed)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:12 |
| status | open |
| reason | The equivalences and the two quantitative comparisons await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank, individual divergence, injective negative logarithms and uniform divergence at each size, with a two-sided comparison between size and height. |
| argument | [Argument](#argument) | Passage to the maximal ordinary minor at full regular rank of the component, recovery of the common factor and realization with uniform control of the kernel. |
| dependency | [C1781](Yin_C_A1781_v1.md#decision-reviewed-prime-factors) | The prime restriction, size of the factors, injectivity and the four retained stretches. |
| dependency | [C1782](Yin_C_A1782_v1.md#decision-reviewed-kernel-price) | Logarithmic lower bound with the full coefficient norm product. |
| dependency | [C1783](Yin_C_A1783_v1.md#decision-reviewed-realization) | Realizations for all large sizes, with uniform norm, rank and logarithm estimates. |
| dependency | [C1777](Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | The choice of ordinary minor, cyclic components, label placement and matching tables. |
| dependency | [C1776](Yin_C_A1776_v1.md#decision-reviewed-two-terms) | Rank equality between the component and the chosen minor and monotonicity at equal mass. |

### Decision reviewed-first-signed

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:15 |
| status | proved |
| reason | I accept the equivalences after checking equality of the two regular ranks, the contribution of the common factor and the uniformity of both comparisons over all presentations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank, individual divergence, injective negative logarithms and uniform divergence at each size, with a two-sided comparison between size and height. |
| argument | [Argument](#argument) | Passage to the maximal ordinary minor at full regular rank of the component, recovery of the common factor and realization with uniform control of the kernel. |
| dependency | [C1781](Yin_C_A1781_v1.md#decision-reviewed-prime-factors) | The prime restriction, size of the factors, injectivity and the four retained stretches. |
| dependency | [C1782](Yin_C_A1782_v1.md#decision-reviewed-kernel-price) | Logarithmic lower bound with the full coefficient norm product. |
| dependency | [C1783](Yin_C_A1783_v1.md#decision-reviewed-realization) | Realizations for all large sizes, with uniform norm, rank and logarithm estimates. |
| dependency | [C1777](Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | The choice of ordinary minor, cyclic components, label placement and matching tables. |
| dependency | [C1776](Yin_C_A1776_v1.md#decision-reviewed-two-terms) | Rank equality between the component and the chosen minor and monotonicity at equal mass. |
| review | [R1746](../audits/reviews/Yin_R_A1746_v1.md#finding) | Independent inspection of both norm scales, all five equivalences and the two quantitative bounds. |
