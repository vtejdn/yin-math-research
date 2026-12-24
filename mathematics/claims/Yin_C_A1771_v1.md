---
author: Yin
---

# The first interval above the critical norm tests precisely signed trinomials

For positive integral matrices of size \(N\) allow a norm excess \(2^{-\alpha N}\) over \(3/\sqrt2\).
When \(1/6<\alpha\le1/3\), only two branch vertices can contribute to failure.
The exceptional configuration consists of three odd paths with the same endpoints.
After elimination, both the rank obstruction and the possible logarithmic loss come from one scalar trinomial.

I obtained the interval and the endpoint estimate on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
The [earlier growth interval of C1727](Yin_C_A1727_v1.md#statement) tests \(1-u-v\) in a directed graph construction.
Here both sign patterns occur and no change of ambient group is needed.

## Statement

Let \(\lambda=3/\sqrt2\) and fix \(1/6<\alpha\le1/3\).
For a torsion-free group \(G\) compare
\[
 \begin{split}
  &B\in M_N(\mathbb ZG)\quad\text{with nonnegative coefficients},\qquad
                   \|B\|\le\lambda+2^{-\alpha N},\\
  &T=\epsilon_1 g_1+\epsilon_2 g_2+\epsilon_3 g_3,
                       \qquad \epsilon_i\in\{1,-1\},\quad g_i\in G .
 \end{split}                                                       \tag{1}
\]
Allow either regular or full norm in (1).
All ranks, nullities \(\nu\) and logarithms \(\mathcal P\) use the summed regular trace, omitting zero from the logarithm.
Use all sufficiently large \(N\) depending only on \(\alpha\).

For every \(B\) either its logarithm is nonnegative and its rank integral, or there is a \(T\) and an integer \(\alpha N\le M\le N\) such that
\[
    \nu(B)-\nu(T)\in\mathbb Z_{\ge0},\qquad
    \mathcal P(B)\ge \mathcal P(T)+\nu(T)\log M.                     \tag{2}
\]
Conversely every \(T\) gives a \(B\) in (1) with
\[
    \nu(B)=\nu(T),\qquad
    \mathcal P(B)=\mathcal P(T)+\nu(T)\log N.                        \tag{3}
\]
This construction preserves bounded invertibility in both directions and has full norm at most \(\lambda+2^{-N/3}\).

Consequently, over any nonempty family of torsion-free groups, at **each** such size the following hold.

* Integer ranks for all \(B\) are equivalent to injectivity of every \(T\).
* Individual determinant class for all \(B\) is equivalent to individual determinant class for the trinomials.
  A uniform finite lower bound on \(\mathcal P(B)\) at that size is equivalent to a uniform finite lower bound on \(\mathcal P(T)\).
* Write \(L(t)=\min\{0,\inf_T(\mathcal P(T)+\nu(T)\log t)\}\) for \(t>0\).
  Then
  \[
                 L(\alpha N)\le\inf_B\mathcal P(B)\le L(N).         \tag{4}
  \]
  The infimum over just the injective \(B\) equals the minimum of zero and the infimum of \(\mathcal P(T)\) over the injective \(T\).

For \(\alpha>1/3\), every \(B\) satisfying (1) at sufficiently large sizes has nonnegative logarithm and integer rank.
Both conclusions also hold in the first interval on every group satisfying the local motion and order hypothesis of [C1731](Yin_C_A1731_v1.md#statement).

## Argument

### At most two branches

Apply [C1769 (1)–(3)](Yin_C_A1769_v1.md#statement) for the regular norm.
The branch count is even and is eventually at most \(2/(3\alpha)\) when positive.
This already proves the assertion for \(\alpha>1/3\).
For \(1/6<\alpha\le1/3\) we need only consider a reduced graph with two branches.
Both are in the same component by parity.
The three chains either all connect the two vertices or consist of one connection and one returning chain at each vertex.
Each return has even length.
Connections have odd length for opposite colors and even length for like colors.

Use the signed edges after reduction and allow translations by group elements at each vertex.
A nonzero sum of two signed group elements is injective with nonnegative logarithm since multiplication by one group unit reduces it to a nonzero cyclic polynomial and the group is torsion-free.
Use the [cyclic calculation of C1762](Yin_C_A1762_v1.md#logarithm-of-a-symbol).
We also use that retaining rows or columns of full positive rank can only decrease the logarithm.
Indeed the column Gram or the row Gram increases on restoring the omitted part, and the total positive masses agree, as in [C1767](Yin_C_A1767_v1.md#rank-at-most-one-after-projection).

### Configurations with even chains

First take three even connections.
After an adjoint if necessary, the matrix has two rows with columns of the form \((1,v_j)^t\) after multiplication by signed units, with \(v_j\) signed group elements.
If two are different then the corresponding two columns form an injective square matrix of nonnegative logarithm, by eliminating the upper left unit and using the difference of the two lower entries.
This gives rank two and nonnegative logarithm for the full matrix.
If all coincide, one column already gives the full rank one and has nonnegative logarithm.

For two returns at like-colored vertices one gets, up to adjoint, two columns each supported on its own row and one further column of two signed units.
The single-row entries are binomials.
If either is nonzero its column and the connecting column give full rank two and nonnegative logarithm by triangular elimination.
Otherwise the connecting column suffices.

For returns at opposite-colored vertices the matrix has the form
\[
                          \begin{pmatrix}u&x\\y&0\end{pmatrix}
\]
with a signed unit \(u\) and two binomials \(x,y\).
If both are nonzero eliminate the unit, leaving \(-yu^{-1}x\), injective with nonnegative logarithm.
Here and in the preceding square eliminations use [determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and unit triangular shears of logarithm zero.
If either binomial vanishes, rank is one and retaining the unit entry suffices.
Thus all these configurations give the first alternative.

### Three odd connections

The compressed matrix in this case is the single entry \(T\).
For lengths \(2r_i+1\) the size of the connected block is \(M=1+\sum_i r_i\).
In [C1763 (3)](Yin_C_A1763_v1.md#the-logarithm) both squared metrics before compression to the kernels equal \(M\), and the kernel traces coincide by polar decomposition.
This gives the exact logarithm of the block on the right of (2) and the same nullity as \(T\).
Its size is at most \(N\) and at least \(\alpha N\) for large \(N\) by the shortest length estimate in C1769 (3).
The other reductions add at most integral nullity on restoration, never decreasing it, and add finite nonnegative logarithmic costs.
This proves (2).

To restore a given \(T\), take \(r_i\) of parities fixed by the three signs, with sum \(N-1\).
First change all three signs if needed to arrange the parity of the sum.
Start with zeros and ones and distribute the remaining units in pairs.
By transferring two from a largest to a smallest value when the range is at least three, one arrives at range at most two, since each such move decreases the sum of squares.
All parameters are positive for large \(N\).
The three lengths \(l_i=2r_i+1\) have mean \(L=(2N+1)/3\) and range at most four, giving \(|l_i-L|\le8/3\).
Use [C1763](Yin_C_A1763_v1.md#statement) with positive labels.
Its elimination gives (3) and equivalence of bounded invertibility.

### The upper endpoint

Set \(s=2^{-1/2}\), \(h=2^{-N/3}\), and choose \(u\in(0,s)\) with \(u+u^{-1}=\lambda+h\).
Use the positive segment weights of [C1768](Yin_C_A1768_v1.md#the-full-norm-and-the-average-length) for this \(u\).
At each branch it suffices to check
\[
             (u^{-1}-u)\sum_i \frac{u^{l_i}}{1+u^{l_i}}
                             \le u+u^{-1}-3u.                      \tag{5}
\]
Indeed each neighboring weight is \(f_{l_i}(u)\), and on the interiors the ratio is \(u+u^{-1}\).

By convexity, bounding \(s^x\) by its chord on \([-8/3,8/3]\) and using the zero mean of \(l_i-L\) gives
\[
             \sum_i s^{l_i}
            \le \tfrac32(2^{4/3}+2^{-4/3})\, 2^{-1/6} h< 4h .
\]
For the last inequality, \(2^{4/3}<2.52\), \(2^{-4/3}<0.4\) and \(2^{-1/6}<0.9\) suffice.
Thus the left side in (5) divided by \(h\) has upper limit at most \(4s\).
The right side divided by \(h\) equals
\[
                  \frac{1/(su)+2}{1/(su)-1}\longrightarrow4,
\]
by factoring out \(s-u\).
Since \(4s<4\), (5) holds uniformly for all large \(N\).
This gives the stated full norm.

Every signed trinomial in (1) is nonzero, since the sum of its coefficients is odd.
Its rank is therefore integral precisely at injectivity.
The equivalences and (4) follow from (2)–(3), using \(0\le\nu(T)\le1\) and the identity matrix for the upper bound zero.
Under the hypothesis of [C1731](Yin_C_A1731_v1.md#statement), use its theorem on three distinct terms, and the cyclic calculation when fewer remain after collection.

## Current assessment

[Selected decision](#decision-reviewed-first-exponents)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:39 |
| status | open |
| reason | The complete first interval including its endpoint and singular cases awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The range above one sixth through one third, exact scalar kernel cost, full norm endpoint and equivalences for torsion-free groups. |
| argument | [Argument](#argument) | Classification of two-branch graphs, cyclic minors and unit pivots, length parity and a three-path weight estimate. |
| dependency | [C1769](Yin_C_A1769_v1.md#decision-reviewed-short-shapes) | Branch count and chain length bounds, rank changes, logarithmic costs and reduction to signed shapes. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Path weights and full norm comparison. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Exact kernel correction and parity choice for three odd chains. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic rank and logarithm formula. |
| dependency | [C1767](Yin_C_A1767_v1.md#decision-reviewed-concentration) | Equal rank comparison for submatrices. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity for the injective square eliminations. |
| dependency | [C1731](Yin_C_A1731_v1.md#decision-reviewed-local-motions) | Trinomial theorem under the indicated additional hypothesis. |
| support | [C1727](Yin_C_A1727_v1.md#decision-reviewed-trinomial-interval) | Comparison with the directed growth test. |

### Decision reviewed-first-exponents

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:42 |
| status | proved |
| reason | I accept the proof. R1731 verifies the two-branch classification, exact logarithmic cost, large-size quantifiers and the upper endpoint with its specified constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The range above one sixth through one third, exact scalar kernel cost, full norm endpoint and equivalences for torsion-free groups. |
| argument | [Argument](#argument) | Classification of two-branch graphs, cyclic minors and unit pivots, length parity and a three-path weight estimate. |
| dependency | [C1769](Yin_C_A1769_v1.md#decision-reviewed-short-shapes) | Branch count and chain length bounds, rank changes, logarithmic costs and reduction to signed shapes. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Path weights and full norm comparison. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Exact kernel correction and parity choice for three odd chains. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic rank and logarithm formula. |
| dependency | [C1767](Yin_C_A1767_v1.md#decision-reviewed-concentration) | Equal rank comparison for submatrices. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic multiplicativity for the injective square eliminations. |
| dependency | [C1731](Yin_C_A1731_v1.md#decision-reviewed-local-motions) | Trinomial theorem under the indicated additional hypothesis. |
| support | [C1727](Yin_C_A1727_v1.md#decision-reviewed-trinomial-interval) | Comparison with the directed growth test. |
| review | [R1731](../audits/reviews/Yin_R_A1731_v1.md#finding) | Independent check of both directions at (1), the equivalent scalar tests and the application of C1731. |
