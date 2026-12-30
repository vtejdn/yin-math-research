---
author: Yin
---

# Rank after deleting blocks when the row and column graph has few short cycles

I obtained this comparison for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
Each block row gives one algebra on the input columns.
A short alternating product with nonzero diagonal would give a short cycle, so the estimate of [C2275](Yin_C_A2275_v1.md#statement) applies with the rank of the free stack.
This avoids any factor depending on vertex degrees, block norms or the number of blocks.
It gives a necessary pattern of short cycles both for a divided residual and for a circuit computing it.

## Statement

### A bound by projections on the columns

Use a von Neumann algebra \(\mathcal M\) with faithful normal tracial state, its sum \(\mathrm t\) on matrix diagonals and range dimension \(r\).
Take a finite block matrix \(T=(T_{ij})\) over \(\mathcal M\), with at least one row and column, using any positive row and column sizes.
Write \(n_j\) for the column sizes, \(n=\sum_j n_j\) and \(T_i\) for the entire block row.
The bipartite graph has one vertex per block row, one per block column and an edge \(ij\) exactly for \(T_{ij}\ne0\).
Use the girth \(g\) counting edges, infinite for a forest.

For projections \(\pi_j\in M_{n_j}(\mathcal M)\) define
\[
  H(T)=\min_{(\pi_j)}
     \left\{\sum_j(n_j-\mathrm t(\pi_j))+
              \sum_i r\big([T_{ij}\pi_j]_j\big)\right\}.              \tag{1}
\]
The minimum exists.
For every \(L\ge1\) integral,
\[
 \boxed{
     r(T)\le H(T),\qquad
     g>4L\quad\Longrightarrow\quad
            r(T)\ \ge\ \frac{L}{L+1} H(T).
 }                                                                    \tag{2}
\]
If \(U\) is obtained from \(T\) by multiplying each whole block by its own complex number, allowing zero, then \(r(U)\le H(T)\).
In particular \(H(T)\) is at least the sum of the block ranks on any matching.
Thus for \(g>4L\) even arbitrary block deletion can increase rank at most by the factor \(1+1/L\).
On forests \(r(T)=H(T)\), and on general graphs the order \(1/g\) of relative error cannot be improved.

### Removing vertices and edges

Suppose rows and columns are indexed by the same label set \(I\), still allowing rectangular blocks.
Use the weight \(w_i=r(T_{ii})\) and write \(w(D)=\sum_{i\in D} w_i\).
Remove both vertices for each label in \(D\subseteq I\) and any set \(F\) of remaining **off-diagonal** edges so that no cycle of length at most \(4L\) remains.
Then
\[
        w(D)+(1+1/L)\sum_{ij\in F}r(T_{ij})
                   \ \ge\ w(I)-(1+1/L)r(T).                         \tag{3}
\]
In particular the union of the labels of any maximal collection of pairwise label-disjoint cycles of length at most \(4L\) has at least the weight on the right.
Two cycles cannot share a label even on opposite sides in such a collection.

### Consequences for a divided residual

Fix \(X,A_1,\ldots,A_s\) of one rectangular shape over \(\mathcal M\), with \(s\ge1\), \(a=r(X)>0\).
Take \(0\le\alpha<a\), a positive integer \(d\), and any partition of \(N\) positions into sets of sizes \(h_i\le d\).
Suppose \(T\) is blocked on this partition with the corresponding multiples of the row and column sizes of \(X\), and
\[
     r(T)\le\alpha N,\qquad
     T_{ii}=X\otimes I_{h_i}+q\sum_{u=1}^s A_u\otimes Z_{u,i},
             \qquad Z_{u,i}\in M_{h_i}(\mathbb Z).                    \tag{4}
\]
The off-diagonal blocks can be arbitrary.
Fix \(L\) with \(a>(1+1/L)\alpha\).
For \(0<\delta<a-(1+1/L)\alpha\) and all sufficiently large positive integers \(q\), every maximal collection as above has at least
\[
       \frac{N}{4Ld}
            \left(1-\frac{(1+1/L)\alpha}{a-\delta}\right)             \tag{5}
\]
cycles.
In particular for \(\alpha<a/2\) one can require four-cycles.
This holds for **every** such partition of a matrix
\(X\otimes I_N+qY\) with \(Y=\sum_u A_u\otimes Y_u,\ Y_u\in M_N(\mathbb Z)\) and the given rank bound.
The threshold for \(q\) is independent of \(N\), the partition and all scalar entries.
There is no cost or norm condition on \(Y\).

### The equations of a circuit

Allow any factorization \(Y=C D^{-1}E\) of compatible sizes over \(\mathcal M\), with \(D\) unit lower triangular of size \(b\).
Use
\[
              T=\begin{pmatrix}
                  X\otimes I_N & q C\\
                         -E     & D
                 \end{pmatrix}.                                      \tag{6}
\]
Take one label for each copy of \(X\) and one for each of the \(b\) scalar gate positions, using weights \(a\) and \(1\), respectively.
Here the word scalar indicates a single coordinate over \(\mathcal M\).
If \(r(X\otimes I_N+qY)\le\alpha N\), then the right side in (3) is at least
\[
                       (a-\alpha)N-(\alpha N+b)/L .                  \tag{7}
\]
In particular \(g>4L\) requires \(b\ge(L(a-\alpha)-\alpha)N\).
This works for any \(q\) and with no restrictions on the path coefficients.
For a circuit with \(l\) signed binary additions and free copies, zeros and unitary left multipliers as in [C2488](Yin_C_A2488_v1.md#fixed-supports-and-increasing-widths), one may take \(b=l+n_0 N\), where \(n_0\) is the input width of \(X\).
The graph in that conclusion is the one of (6), including the copied inputs.
Short cycles can occur already in small pieces of the circuit.
The estimates do not rule out circuits containing them or decide whether a cheap residual exists.

## Argument

### Free comparison on the original input space

Put \(B=\bigoplus_j M_{n_j}(\mathcal M)\subset M_n(\mathcal M)\) in diagonal blocks.
The trace-preserving expectation keeps those blocks.
For each block row \(i\) let \(M_i\) contain all of \(B\) and the arbitrary blocks between distinct columns neighboring that row, with all other off-diagonal blocks zero.
This is a von Neumann algebra, with \(T_i^* T_i\in M_i\).
Adjoin a zero row with algebra \(B\) if there is only one row.

Form the comparison copies free over \(B\) with these same expectations.
They exist by the [reduced tracial construction of C839](Yin_C_A0839_v1.md#statement), using a tree with central algebra \(B\) and one leaf for each \(M_i\), and normalizing and then restoring the trace of mass \(n\).
Use hats in this comparison.
Write \(A_i=T_i^*T_i\) here and let \(\hat p\) project onto the kernel of \(\sum_i\hat A_i\).
Set \(h=n-\mathrm t(\hat p)\).
For any base projection \(\pi=\bigoplus_j\pi_j\) we have
\[
             h\le n-\mathrm t(\pi)+\sum_i r(A_i^{1/2}\pi).
\]
Indeed the free stack of the square roots has rank \(h\), the contribution outside \(\pi\) is at most \(n-\mathrm t(\pi)\), and on \(\pi\) the rank is at most the sum of the row ranks, each preserved in its copy.
The individual ranks are \(r(T_i\pi)\) by their Grams.
Equality holds at the support of the expectation of \(\hat p\) by the [free kernel identity C2263 (5)](Yin_C_A2263_v1.md#splitting-at-the-free-kernel).
That identity uses just the free model, before comparison with the actual stack.
Thus \(h=H(T)\) with attainment.

The same trial upper bound applies to \(r(T)\) in the original algebra, proving the upper bound in (2).
It works also for \(U\), since for each \(i\) the row \(U_i\pi\) is \(T_i\pi\) times a diagonal matrix of block scalars.
Keeping just the blocks in a matching gives the matching assertion by direct sums.

### Counting steps between columns

Take a product of \(k\) centered elements of the \(M_i\), neighboring indices different, with \(1\le k\le 2L\).
In a diagonal block every potentially nonzero term must follow a closed walk of length \(2k\) in the bipartite graph.
Each factor goes from a column through the indicated row to a different column since centered elements have zero diagonal blocks.
There is no immediate reversal at an intermediate column since the neighboring rows are different.
Such a walk contains a simple cycle of length at most \(2k\), by taking a shortest nonempty closed segment between repeated vertices.
Under \(g>4L\) this is impossible.
This verifies [C2263 (1)](Yin_C_A2263_v1.md#statement) for the full algebras.

Consequently [C2275 (1)](Yin_C_A2275_v1.md#a-common-lower-bound-in-the-base) bounds the actual kernel trace minus the free kernel trace by \(h/(L+1)\).
The actual sum is \(T^*T\), proving (2).
For the order of the error take a scalar cyclic permutation \(P\) of length \(k\ge3\) and \(T=I-P\).
Then \(g=2k\), the diagonal matching gives \(H(T)=k\), and \(r(T)=k-1\).
Deleting the off-diagonal blocks gives rank \(k\).

### Charging the removed blocks

Apply (2) to what remains after the deletions and use its diagonal matching.
Its rank is at least \(L(w(I)-w(D))/(L+1)\), also for an empty remainder.
It is at most \(r(T)+\sum_{ij\in F}r(T_{ij})\) by compression and rank subadditivity.
This proves (3).
Removing all labels of a maximal collection as specified leaves no short cycle by maximality.

For (4), use [C2493 (5)](Yin_C_A2493_v1.md#bounded-pieces-with-a-denominator) in the square scalar shapes up to \(d\) with denominator one.
In that argument one may take its word count at least \(d\), since \(s\ge1\), and any smaller positive tolerance if needed.
This gives \(w_i\ge(a-\delta)h_i\) uniformly for large \(q\).
If \(D\) consists of all labels in the collection, (3) gives
\[
           (a-\delta)\left(N-\sum_{i\in D}h_i\right)
                    \le w(I)-w(D)\le(1+1/L)\alpha N .
\]
Each cycle uses positions of total size at most \(4Ld\), proving (5).
Restricting the scalar matrices \(Y_u\) to the diagonal parts of an arbitrary such partition gives (4).

Finally block elimination in (6) gives \(r(T)=b+r(X\otimes I_N+qY)\) and the weight sum is \(aN+b\).
This gives (7).
For the circuit first introduce one internal coordinate for each input copy, equated to the corresponding original input.
Introduce one further coordinate per addition in evaluation order.
In these equations all unitary multipliers, signs and copies are incorporated in the coefficients of earlier coordinates.
Coefficients of repeated inputs to a gate are added.
The equations have the form \(D z=E x\) for the input \(x\) and internal column \(z\), with unit lower triangular \(D\).
Each output is a linear function of \(z\), including outputs obtained directly from inputs, so use \(Cz\).
This proves the claimed size, also in a finite trace-preserving extension allowing the unitary multipliers.

## Current assessment

[Selected decision](#decision-reviewed-short-cycles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:07 |
| status | open |
| reason | Independent verification is pending for the free comparison and the cycle, congruence and circuit estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rank bounds, relative order, deletion estimates, cycle counts for every bounded partition and circuit consequence. |
| argument | [Argument](#argument) | Column algebra and free comparison, girth, removals, uniform diagonal estimates and linearization. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Existence of free comparison copies over the diagonal block algebra. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Finite order condition and the free stack identity (5) at its expected kernel support. |
| dependency | [C2275](Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Bound (1) with the free rank as numerator for any number of summands. |
| dependency | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Arithmetic bound (5) for bounded scalar shapes. |
| support | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | The signed addition model and allowed extensions only. |

### Decision reviewed-short-cycles

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:11 |
| status | proved |
| reason | Each block row gives an algebra on the original input. The free comparison then bounds the relative rank change without a degree factor. The diagonal tests give uniform short cycle counts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rank bounds, relative order, deletion estimates, cycle counts for every bounded partition and circuit consequence. |
| argument | [Argument](#argument) | Column algebra and free comparison, girth, removals, uniform diagonal estimates and linearization. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Existence of free comparison copies over the diagonal block algebra. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Finite order condition and the free stack identity (5) at its expected kernel support. |
| dependency | [C2275](Yin_C_A2275_v1.md#decision-reviewed-projection-comparison) | Bound (1) with the free rank as numerator for any number of summands. |
| dependency | [C2493](Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Arithmetic bound (5) for bounded scalar shapes. |
| support | [C2488](Yin_C_A2488_v1.md#decision-reviewed-factor-cost) | The signed addition model and allowed extensions only. |
| review | [R2474](../audits/reviews/Yin_R_A2474_v1.md#finding) | Full rank and deletion comparison, order, cycle counts for bounded partitions and circuit consequence. |
