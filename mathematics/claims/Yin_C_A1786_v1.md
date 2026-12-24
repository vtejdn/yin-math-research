---
author: Yin
---

# Two optimal circulations and a nontrivial square in the cyclic cover

A tied maximum need not lose any logarithmic lower bound.
For two optimal circulations exchanged by complementation and a half turn, the group word around their difference is a square.
Its square root has nonzero image in the cyclic quotient, so the two contributions cannot cancel in a torsion-free group.

I obtained the argument on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses the cyclic scores of [C1492](Yin_C_A1492_v1.md#realizing-prescribed-scores) in a two by two presentation of a scalar.

## Statement

Let \(G=\langle a,b\rangle\) be torsion-free, let \(q:G\to\mathbb Z/d\) be onto with \(d\) even and put \(r=q(a)\), \(s=q(b)\), both nonzero.
Let \(\zeta=e^{2\pi i/d}\), and assume there is a function \(V:G\to\mathbb C\) satisfying
\[
        V(xy)=\zeta^{q(y)}V(x)+V(y),\qquad V(a)=1,\quad V(b)=0 .
\]
Equivalently we may normalize it at the two generators in reverse order, by subtracting a multiple of \(\zeta^q-1\) and rescaling.

Use the directed graph on residues with two arcs out of \(j\), of types \(a,b\), to \(j+r,j+s\) respectively.
A circulation selects some arcs with the number selected entering each vertex equal to the number selected leaving it.
Score it by the sum of \(\operatorname{Re}(\gamma\zeta^j)\) over the selected arcs of type \(a\) starting at \(j\), or instead over those of type \(b\), for a complex constant \(\gamma\).
Suppose there are exactly two maximizing circulations and that they are exchanged by translating by \(d/2\) and taking the complement.

For nonzero complex \(u,v,w,z\) with \(D=uz-vw\ne0\) put \(T=u+va+wb+zab\).
With ordinary logarithm \(\ell=\tau\log|\,\cdot\,|\) for regular convolution and a nonzero kernel counted as \(-\infty\), we have
\[
                     \ell(T)\ \ge\ \log\min(|u|,|v|,|w|,|z|,\sqrt{|D|}). \tag{1}
\]
In fact for each of the two circulations \(F\) one has
\[
        \ell(T)\ \ge\ \log|u|+
           \frac1d \sum_j\log|\det S[O_j,I_j]|,\qquad
        S=\begin{pmatrix}v/u&-D/u^2\\1&w/u\end{pmatrix},                  \tag{2}
\]
where \(O_j,I_j\) are the types of its outgoing and incoming selected arcs at \(j\), in the order \(a,b\), with empty determinant one.

## Argument

### Passing to a graph of two types of sites

Use
\[
                      A=I+\operatorname{diag}(a,b)S .
\]
Its lower left entry \(b\) is a unit.
Eliminating the first unknown in the bottom row gives the top coefficient
\[
       -aD/u^2-(1+av/u)b^{-1}(1+bw/u)=-(T/u)b^{-1}.
\]
Thus \(\ell(A)=\ell(T)-\log|u|\) for the trace summed on the diagonal, by [multiplicativity and shears](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

Pass to \(H=\ker q\), choosing representatives \(t_j\) of each residue.
The induced matrix has two columns and two rows at each vertex.
Each row of type \(x\) at \(i=j+q(x)\) may use its identity entry at \(i\) or either entry of row \(x\) of \(S\) at \(j\), with common left factor
\[
                              t_i^{-1}x t_j .
\]
The latter choice selects the arc of type \(x\) out of \(j\).
The columns at \(j\) left available by the identity choices have types \(I_j\), and the rows there using the moving entries have types \(O_j\), indexed here by the starts of their arcs.
A perfect matching therefore gives a circulation.
Conversely all local bijections between these two type sets give perfect matchings for that circulation since all four entries of \(S\) are nonzero.

Use the normalization of \(V\) equal to one on the scored type and zero on the other.
As in [C1492](Yin_C_A1492_v1.md#realizing-prescribed-scores), levels \(\operatorname{Re}(\gamma V(y))\) on both row types at \(y\in G\) give the prescribed scores up to a common summand in a column.
Translations on the right by \(H\) shift all levels by a common amount.
The [row adjustments in C1493](Yin_C_A1493_v1.md#retaining-the-union-of-the-optimal-matchings) apply to this finite matching graph, since the argument there uses just a maximizing perfect matching and the finite set of alternative edges.
By the [equal-level inequality of C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels), retaining precisely the union of maximum-score matchings gives a matrix \(B\) with
\[
                             \ell_H(B)\le d\,\ell_G(A).
\]
Indeed induction multiplies the regular trace by \(d\), and one subtracts \(2d\log t\) in the inequality for \(\log(1+t A^*A)\), takes decreasing limits and divides by two.

### The cycle where the two choices differ

Call the circulations \(F_0,F_1\).
Orient their difference by keeping the orientation on arcs added to \(F_0\) and reversing the orientation on those removed.
This is balanced at every vertex, so decomposes into edge-disjoint simple directed cycles by following arrows and cutting at repeated vertices.
Changing \(F_0\) along any one such cycle is feasible, hence has nonpositive score change.
These changes sum to zero.
Thus every cycle alone gives another maximum and there can only be one cycle.

The translation by \(d/2\) preserves the oriented difference including arc types and whether the orientation was reversed.
Indeed it takes \(F_0\) to the complement of \(F_1\) and conversely.
On the simple cycle it acts as a rotation of order two without fixed points.
The cycle length is therefore even and its sequence of group letters, using \(x^{-1}\) on reversed arcs, repeats after half a cycle.
In order of action on the left the product around the cycle is \(p^2\), with \(q(p)=d/2\).
Consequently \(p^2\ne1\).

### Eliminating the common rows

Assign each row to the vertex of the columns it uses, for each of the two circulations.
At a vertex off the cycle the same two rows are assigned both times.
At a vertex on the cycle exactly one row is shared and the other changes.
Indeed every changed arc transfers one row from its head to its tail for an addition, or from tail to head for a removal.
Thus the transfers run opposite the oriented difference.
An unchanged row is assigned to just one vertex and has at most one common group factor on its entries.

At each vertex and for either assignment, the two assigned rows restricted to its columns have ordinary determinant of modulus \(|\det S[O_j,I_j]|\) after removing their group factors.
To see this first use all identity entries in the assignment and expand along them.
Every local bijection among the remaining rows and columns occurs in an optimal matching for the chosen circulation.
Any additional entries in the retained rows at that vertex have no effect on the determinant, since the identity rows in this restriction must use their own columns.
These determinants are nonzero since the entries of \(S\) are nonzero and \(\det S=z/u\ne0\).

Remove the common group factors of rows with unchanged assignment by row unitaries.
Off the cycle take the two-row determinants just computed.
At a cycle vertex pivot on a nonzero entry of its shared row and subtract multiples of that row from both alternatives.
This gives a single remaining column there.
Each alternative has in this column its own group factor times a nonzero scalar whose modulus is the local determinant modulus for its assignment divided by the pivot modulus.
All pivots use disjoint pairs of columns, and the shared rows have no entries on other vertices.

The remaining matrix is a weighted cycle.
For each changed arc it has one row with a scalar at its original head from the identity possibility and a scalar times \(t_i^{-1}x t_j\) at its original tail from the moving possibility.
The two assignments give its two perfect matchings.
Solving each row for the coordinate at the next vertex along the oriented difference transfers the preceding coordinate by a nonzero scalar times the edge group factor or its inverse, in the chosen orientation.
Successive substitutions are shears with monomial pivots.
The last binomial contains the conjugate of \(p^2\) since the representatives telescope.
More explicitly, after factoring from each row its entry on the next vertex, elimination leaves a binomial \(1-c\,t_{j_0}^{-1}p^2t_{j_0}\) at a starting vertex \(j_0\), with \(|c|\) the ratio of the two absolute matching products.
This includes the cycle with two vertices and two arcs.
By the [binomial calculation of C1491 v2](Yin_C_A1491_v2.md#extreme-products) the cycle contributes the logarithm of the larger of those products.
Restoring the pivots proves (2) for both assignments.

Finally the two off-diagonal singleton minors of \(S\) occur equally often in any circulation.
This follows by counting the total number of selected arcs of type \(a\) at their tails and heads.
Their paired modulus product is \(|D|/|u|^2\).
The remaining local moduli are \(1,|v/u|,|w/u|,|z/u|\), proving (1).

## Current assessment

[Selected decision](#decision-reviewed-half-turn)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:23 |
| status | open |
| reason | The circulation model, the nontrivial square and both local determinant bounds await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower bounds by both optimal circulations under half-turn exchange. |
| argument | [Argument](#argument) | A two by two presentation, a single directed difference cycle, its half-turn word and elimination of the unchanged rows. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and shears. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Matrix induction, trace and score construction in the proof. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite adjustment of the row levels in the proof of (1). |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level inequality in the proof. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | The binomial logarithm calculation. |

### Decision reviewed-half-turn

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:26 |
| status | proved |
| reason | I accept both circulation bounds. Local determinants survive the common row pivots and the half-turn identifies a nonidentity square on the remaining cycle. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower bounds by both optimal circulations under half-turn exchange. |
| argument | [Argument](#argument) | A two by two presentation, a single directed difference cycle, its half-turn word and elimination of the unchanged rows. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity and shears. |
| dependency | [C1492](Yin_C_A1492_v1.md#decision-reviewed-odd-abelian-covers) | Matrix induction, trace and score construction in the proof. |
| dependency | [C1493](Yin_C_A1493_v1.md#decision-reviewed-optimal-permutations) | Finite adjustment of the row levels in the proof of (1). |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level inequality in the proof. |
| dependency | [C1491 v2](Yin_C_A1491_v2.md#decision-reviewed-extreme-products) | The binomial logarithm calculation. |
| review | [R1748](../audits/reviews/Yin_R_A1748_v1.md#finding) | Independent inspection of both inequalities including the opposite score, two-vertex cycle, local determinants and ordinary logarithms. |
