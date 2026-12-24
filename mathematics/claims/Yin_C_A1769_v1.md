---
author: Yin
---

# Bounded signed matrices for positive integral tests at exponential distance

For positive scalar coefficients a regular norm bound of \(3/\sqrt2+2^{-\alpha N}\) confines all possible logarithmic loss to a bounded list of signed graph shapes.
Every long chain away from the leaves can be replaced by one or two terms.
At a kernel the removed chain lengths impose a positive logarithmic cost, large enough to distinguish a single negative value from losses that persist after arbitrarily long subdivisions.

I obtained the reduction on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1768](Yin_C_A1768_v1.md#statement) for the geometry and [C1763](Yin_C_A1763_v1.md#statement) for the kernel corrections.

## Statement

Take a rectangular matrix \(B\) with nonnegative integral coefficients over a discrete group \(G\).
Use the occurrence graph of [C1768](Yin_C_A1768_v1.md#statement), the regular norm and the summed-trace rank \(\rho\), nullity \(\nu\) and logarithm \(\mathcal P\) omitting zero.
Write \(d\) for the number of row and column types combined, \(\lambda=3/\sqrt2\) and assume \(\|B\|<4/\sqrt3\).

Delete isolated vertices.
Whenever a leaf remains delete it and its neighbor, together with all their incident edges, again deleting isolated vertices.
Continue until there are no leaves.
Set aside components of the remainder which are cycles.
There is then either nothing left or a union \(F\) of components with vertices of degrees two and three, each containing a branch vertex of degree three.
Let \(b\) count these branch vertices in total.

### Reduction at positive branch count

For \(b>0\), let \(l\) be the shortest length among the \(3b/2\) chains of \(F\), allowing returns.
There is a matrix \(C\) over \(\mathbb ZG\) presented by signed occurrences with graph obtained from \(F\) by replacing each odd chain by one edge and each even chain by two edges.
Repeated and canceling terms count separately.
The sizes and the logarithmic comparison satisfy
\[
 \begin{split}
      \#\text{row and column types of }C&\le5b/2,\qquad
                  \#\text{signed occurrences of }C\le3b,\\
      \mathcal P(B)&\ge\mathcal P(C)
         +\tfrac12\big(\nu(C)+\nu(C^*)\big)\log(1+2a),\\
              a&=\max\{0,\lfloor(l-2)/4\rfloor\}.                 \tag{1}
 \end{split}
\]
The two logarithms are finite simultaneously.
For torsion-free \(G\), \(\rho(B)-\rho(C)\) is a nonnegative integer.
If the original matrix is square injective, then \(C\) is square injective, even without torsion-freeness.

At \(b=0\) the logarithm is finite and nonnegative, and the rank is integral for torsion-free \(G\).
In particular when \(B\) is \(N\)-square with
\[
                        \|B\|\le\lambda+2^{-\alpha N}
                                  \quad(\alpha>0),                 \tag{2}
\]
for all sufficiently large \(N\) one has
\[
                   b\le\frac{2}{3\alpha},\qquad
                   l\ge 2\alpha N-2\log_2 20\quad(b>0).             \tag{3}
\]
Thus (1) uses a bounded number of terms with coefficients \(+1,-1\) before collection, irrespective of the group.

### Restoring chains at a prescribed square size

Conversely let \(C\) be any signed occurrence matrix with graph of degrees two and three, at least one branch in each component and all chains of length one or two.
Let \(b>0\) be its branch count.
For every sufficiently large integer \(N\) depending only on \(b\) there is a matrix \(B_N\) of size \(N\) with nonnegative integral coefficients over the same group such that
\[
 \begin{split}
       \|B_N\|_{\rm full}&\le \lambda+C_b\,2^{-2N/(3b)},\\
       \rho(B_N)-\rho(C)&\in\mathbb Z_{\ge0},\\
       \mathcal P(C)\le\mathcal P(B_N)&\le
          \mathcal P(C)+\tfrac12\big(\nu(C)+\nu(C^*)\big)\log(1+3N). \tag{4}
 \end{split}
\]
The graph consists of the same connected components with chains lengthened to \(4N/(3b)+O_b(1)\), and possible isolated vertices to pad to square.
Each nonzero entry is a single group element with coefficient one.
For square injective \(C\) no padding is needed, \(B_N\) is injective and its logarithm is unchanged.
The construction is formal in all labels.

## Argument

### Leaves and cycles

At a row leaf put its sole occurrence \(u\) first, so the matrix has form
\[
                   \begin{pmatrix}u&0\\v&D\end{pmatrix}
              =\begin{pmatrix}1&0\\vu^{-1}&I\end{pmatrix}
                            \begin{pmatrix}u&0\\0&D\end{pmatrix}.
\]
This removes one unit of rank since \(u\) is unitary.
The contribution to \(\mathcal P(B)\) beyond \(\mathcal P(D)\) is finite and nonnegative by the [metric formula of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric).
Indeed the inverse adjoint of the shear on the adjoint kernel adds a first coordinate while retaining the whole old vector.
Use the adjoint for a column leaf.
Zero padding allows the square formula on rectangular matrices and removing isolated vertices changes neither rank nor logarithm.
Starting with a square injective matrix both kernels are zero throughout, so isolated vertices cannot arise.

The remaining graph has minimum degree at least two if nonempty.
Its maximum degree is at most three by [C1768](Yin_C_A1768_v1.md#statement).
On a cycle, translating labels along a tree leaves only one label, so the group required for that block is cyclic.
The [ordinary and circle calculations of C1762](Yin_C_A1762_v1.md#logarithm-of-a-symbol) give a finite nonnegative logarithm, and integer rank when the group is torsion-free.
Each cycle has equally many vertices of the two colors, so removing such components preserves square injectivity when present.

### Shortening the chains

Split an even chain of length \(L\) at an internal vertex into two odd segments of lengths \(2r_1+1,2r_2+1\), distributing \(L/2-1\) between \(r_1,r_2\) as evenly as possible.
This includes an even chain with identical endpoints.
For an odd chain take a single segment.
Every resulting parameter \(r_i\) is at least \(a\).
Keep the segment endpoints.
Along a segment directed from its column to its row, multiply successive labels and inverses on the left according to traversal, using inverses on steps from row to column.
Call the product \(g_i\).
Translations of the interior vertices alone make every label trivial except the last, whose label becomes \(g_i\).
These choices are independent across the segments, including at a return.

Replace each segment by one occurrence \((-1)^{r_i}g_i\) to obtain \(C\).
The graph on \(F\) realizes the subdivision in [C1763](Yin_C_A1763_v1.md#statement).
A zero parameter just retains an edge and contributes no new variables or metric terms, so the elimination and (3) there remain valid.
The auxiliary blocks are square invertible, adding integer rank.
Both squared metrics on the kernel corners dominate \(1+2a\) times their identities since every retained vertex has at least two incidences.
Thus the logarithms differ by the two finite costs with the indicated lower bound, even if the logarithms are both \(-\infty\).
The \(3b/2\) chains supply at most that many new vertices besides the branches and at most \(3b\) terms.
Together with the leaf and cycle calculations this proves (1).

At (2) we have the strict initial norm bound eventually.
Use [C1768 (1) and (4)](Yin_C_A1768_v1.md#statement).
They give the length assertion and \(\alpha\le 2/(3b)+(\log_2 24)/N\) when \(b>0\).
For \(b\) exceeding \(2/(3\alpha)\) the first term on the right is bounded strictly below \(\alpha\) by integrality of \(b\).
This gives (3).

### Expanding evenly

For the converse let \(m_0,n_0\) be the sizes of \(C\).
The available number of added row and column pairs is \(R=N-\max(m_0,n_0)\), leaving the smaller side to be padded with zeros if necessary.
For each occurrence choose an initial \(r_i\) equal to zero for a positive term and one for a negative term.
If the sum differs in parity from \(R\), flip the sign of a branch row or column and choose again, as in [C1765](Yin_C_A1765_v1.md#prescribing-the-final-size).
This flips exactly three signs and preserves all singular values.

The unused budget \(R-\sum_i r_i\) is even and is \(N+O_b(1)\).
Distribute it in units of two as evenly as possible among the \(3b/2\) chains.
Within any chain of two occurrences divide the allotted units as evenly as possible between them.
Increase the initial parameters accordingly.
Each occurrence now has \(r_i\ge1\) for large \(N\) uniformly at fixed \(b\).
The total length per chain is the number of its original occurrences plus twice the sum of their parameters, giving \(4N/(3b)+O_b(1)\).

Use the positive choice in C1763, and pad as specified.
This gives the graph, coefficient and rank assertions, with (4) for the logarithm by the two kernel metrics since every vertex has at most three incidences.
The upper norm bound follows from [C1768 (2)](Yin_C_A1768_v1.md#statement) before zero padding.
All bounds and parity choices are independent of group relations.

## Current assessment

[Selected decision](#decision-reviewed-short-shapes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:35 |
| status | open |
| reason | The two directions, counts, parity and cost bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction to bounded signed shapes with a lower bound for both kernel costs and restoration at every large size with full norm control. |
| argument | [Argument](#argument) | Leaf elimination, cycle blocks, compression to odd segments and expansion using a parity adjustment. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-initial) | Subgraph degree and branching estimates and converse upper estimate. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Elimination on odd segments and exact kernel metric corrections. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric formula for leaf deletion. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Finite and infinite cyclic logarithms. |
| support | [C1765](Yin_C_A1765_v1.md#decision-reviewed-critical-norm) | Changing three signs to prescribe parity. |

### Decision reviewed-short-shapes

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:38 |
| status | proved |
| reason | I accept the proof. R1729 checks the metric costs through leaves and all chain lengths, and the prescribed-size inverse construction. R1728 separately checked the geometric estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction to bounded signed shapes with a lower bound for both kernel costs and restoration at every large size with full norm control. |
| argument | [Argument](#argument) | Leaf elimination, cycle blocks, compression to odd segments and expansion using a parity adjustment. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Subgraph degree and branching estimates and converse upper estimate. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Elimination on odd segments and exact kernel metric corrections. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Metric formula for leaf deletion. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Finite and infinite cyclic logarithms. |
| support | [C1765](Yin_C_A1765_v1.md#decision-reviewed-critical-norm) | Changing three signs to prescribe parity. |
| review | [R1729](../audits/reviews/Yin_R_A1729_v1.md#finding) | Independent inspection of both directions at the three used bounds of C1768. |
