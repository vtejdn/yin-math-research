---
author: Yin
---

# A sharp determinant bound for geometric sums on two paths

For two nilpotent partial permutations, the two alternating geometric sums with a single constant term have a nonnegative omitted logarithm.
There is an optimal positive lower bound per unit of nullity, determined by the shorter of the two allowed path lengths.
It holds over every discrete group.
A comparison of closed walks transfers the required estimate from scalar graphs to graphs carrying group labels and finite subgroup projections.

I obtained the bound on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It extends [C1875 (1)](Yin_C_A1875_v1.md#statement) beyond the case of disjoint cycle and image coordinates.

## Statement

Let \(\Gamma\) be any discrete group.
Let \(P,Q\) be signed partial permutations of size \(N\) over \(\Gamma\), so each row and column has at most one occupied entry, a signed group element.
Suppose \(P^{a+1}=Q^{b+1}=0\) for integers \(a,b\ge1\).
Put
\[
 \begin{split}
 m&=\min(a,b),\qquad B=I-PQ,\qquad e=1_{\{0\}}(|B|),\\
 T&=(I+P)^{-1}+(I+Q)^{-1}-I
      =I+\sum_{j=1}^a(-P)^j+\sum_{j=1}^b(-Q)^j .
 \end{split}
\]
Use the regular trace \(\mathrm t\) summed on matrix diagonals, \(\mathcal P\) for the logarithmic integral omitting zero and \(\nu=\mathrm t(e)\).
Then \(T,T^*\) have the same kernel of dimension \(\nu\), with projection over the division closure of \(\mathbb C\Gamma\) in the affiliated algebra, and
\[
  \mathrm t1_{(0,h]}(|T|)\le4Nh\quad(h\ge0),\qquad
  \mathcal P(T)\ge \nu\,\frac{\log(m+1)}{m}.                           \tag{1}
\]
The lower bound is sharp for every \(a,b\), even over the trivial group.

More precisely, read the cycles of \(PQ\) with return \(\sigma_i g_i\) at a chosen coordinate, where \(\sigma_i=\pm1\), \(g_i\in\Gamma\) and \(d_i\) is the order of \(g_i\).
Among cycles of finite order return label \(g_i\), denote by \(I_+\) and \(I_-\) the lists with \(\sigma_i^{d_i}=1\) and \(-1\), respectively.
For each \(i\in I_+\) put
\[
              p_i=d_i^{-1}\sum_{l=0}^{d_i-1}(\sigma_i g_i)^l .
\]
Let \(p=\operatorname{diag}(p_i)\).
Let \(H\) have one column for each \(i\in I_+\), starting with \(1\) at the chosen site and transporting it along the cycle of \(PQ\) to each other site, with zero elsewhere.
Put \(R=(I+Q)H p\), viewed as a map on \(p\).
Then \(R\) is bounded below there, and in the restricted summed trace \(\mathrm t_p\)
\[
 \begin{split}
 \nu&=\sum_{i\in I_+}1/d_i,\qquad
 p_{\ker T}=R(R^*R)^{-1}_{p}R^*,\\
 \mathcal P(T)&=\sum_{i\in I_-}\frac{\log2}{d_i}
                 +\sum_{i\in I_+}\frac{\log d_i}{d_i}
                 +\mathrm t_p\log(R^*R),\\
 \mathrm t_p\log(R^*R)&\ge\nu\,\frac{\log(m+1)}{m}.                    \tag{2}
 \end{split}
\]
Empty corners contribute zero.
For torsion-free groups the nullity is the number of cycles returning \(+1\).

## Argument

### Both kernels and their contribution

Multiplication gives
\[
                        (I+P)T(I+Q)=B .
\]
By the [path and cycle calculation of C1875](Yin_C_A1875_v1.md#paths-and-cycles), which applies to every signed partial permutation \(PQ\), the two kernels of \(B,B^*\) agree, and \(\mathrm t1_{(0,h]}(|B|)\le Nh\).
The two multipliers have norm at most two and are invertible, giving the count in (1) by [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) and equality of nullities.
For cycle lengths \(l_i\), the same calculation gives
\[
 \mathcal P(B)=\sum_{i\in I_-}\frac{\log2}{d_i}
                  +\sum_{i\in I_+}\frac{\log(l_i d_i)}{d_i}.
\]
Writing \(D=\operatorname{diag}(l_i)_{i\in I_+}\), we have \(H^* H=D\) and \(H p D^{-1/2}\) identifies \(p\) isometrically with \(e\).
Indeed the value at the chosen site must be fixed by its return, and then determines all values on that cycle.
On these columns \(Q H p=P^* H p\) since \(PQ H p=H p\) and \(Q\) takes the cycle sites into the domain of \(P\).
Thus the two kernels of \(T,T^*\) are the same image of \(e\), by \(I+Q\) and \(I+P^*\) respectively.
The first map is boundedly invertible on the ambient space, so \(R\) is bounded below on \(p\).
This gives the projection formula and rationality in the division closure by [Gram elimination in C132](Yin_C_A0132_v1.md#argument) applied to \(R^*R+I-p\).
One can restrict the computation to the finitely generated subgroup of all entries.

For clarity write \(C=e(I+Q)^*(I+Q)e\) on \(e\).
Extend the isometry \((I+Q)e C^{-1/2}\) to a unitary \(S\) by using the polar part of the complementary block from \(I-e\) to \(I-p_{\ker T}\).
That block is invertible there because \(I+Q\) is invertible and maps \(e\) onto the kernel.
Now \(S^*(I+P)^{-1}\) and \((I+Q)^{-1}S\) are respectively lower and upper triangular relative to \(e,I-e\), with first diagonal blocks \(C^{-1/2}\).
Their full logarithms vanish by triangularity of \(I+P,I+Q\) along their paths and unitarity of \(S\).
As in [C1875](Yin_C_A1875_v1.md#the-two-kernel-volumes), multiplying on the complementary corner using [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives
\[
             \mathcal P(T)=\mathcal P(B)+\mathrm t_e\log C .
\]
In the coordinates on \(p\), \(C\) becomes \(D^{-1/2} R^*R D^{-1/2}\).
This cancels \(\sum_{i\in I_+}(\log l_i)/d_i\), proving the equality in (2).

### Walks through the cycle sites

Use \(R=(I+U)Hp\) with \(U=Q\) if \(b\le a\) and \(U=P^*\) otherwise.
Every site supporting \(H\) has an outgoing \(U\)-edge, and every \(U\)-path has length at most \(m\).
On each such path mark the sites supporting \(H\) by their column index \(i\).
A maximal string of consecutive marked sites gives a list
\[
                   0,i_1,i_2,\ldots,i_r,0,\qquad 1\le r\le m ,
\]
where \(0\) denotes a fixed zero variable.
Its \(r+1\) successive pairs correspond to the rows of \(R\) on the marked sites and their first unmarked successor.
These row sets are disjoint, and the remaining rows vanish.
Each row acts by a sum of the two indicated variables with unitary coefficients, omitting the zero variable and allowing repeated indices.
Variables take values in the subspaces \(p_i\).

Let \(\Delta\) be the ordinary real matrix of the form
\[
                    \sum_{\text{pairs } ij}|x_i-x_j|^2,\qquad x_0=0 ,
\]
with multiplicity.
Every marked index occurs on a walk to zero, so \(\Delta\) is positive definite.
For \(0\le t\le1\) set \(S_t=\{i\in I_+:\tau(p_i)>t\}\), where \(\tau\) denotes the group trace.
With \(\Delta[S]\) the principal submatrix and the empty determinant equal to one, we claim
\[
       \mathrm t_p\log(R^*R)
                     \ge \int_0^1\log\det\Delta[S_t]\,dt .             \tag{3}
\]

Let \(c_i\) count all occurrences of \(i\) as an endpoint of a pair, counting a loop twice.
Let \(A\) count the directed transitions between marked indices from both orientations of each pair, again counting loops twice.
Then \(\Delta=\operatorname{diag}(c_i)-A\).
Choose \(\lambda>0\) larger than every \(c_i\), \(\|\Delta\|\) and \(\|R^*R\|\).
Set \(K=I-\Delta/\lambda\) and \(L=p-R^*R/\lambda\) on their respective spaces.
Both are positive of norm strictly less than one for nonempty lists, and \(K\) has nonnegative entries.
In \(L\) the diagonal contributes \((1-c_i/\lambda)p_i\) before including the cross terms.
Each directed transition contributes a term \(-p_i V p_j/\lambda\) for a unitary \(V\), including the two cross terms of each loop.
The corresponding scalar terms of \(K\) are the same diagonal weights and \(1/\lambda\) for every directed transition.

Expand the trace of \(L^n\) in closed walks for \(n\ge1\).
Each term is bounded in absolute value by the scalar weight times the least \(\tau(p_i)\) on that walk.
Indeed cycle the product to any visited projection and compress the remaining contraction there.
That minimum is the length of the interval of \(t\) for which the entire walk stays in \(S_t\).
Consequently
\[
           \mathrm t_p(L^n)\le\int_0^1\operatorname{Tr}(K[S_t]^n)\,dt .
\]
Since \(\mathrm t(p)=\int_0^1 |S_t|\,dt\), the norm convergent logarithm series with coefficients \(-1/n\) gives (3).
Only finitely many principal submatrices occur.

### Counting trees and attaining the bound

For any \(S\) replace each index outside \(S\) by zero.
Each original list still gives a closed walk starting at zero, now possibly passing through zero several times.
The determinant of \(\Delta[S]\) counts spanning trees on \(S\cup\{0\}\) in this multigraph.
Indeed take the matrix of row differences with the zero column deleted and expand its Gram determinant by Cauchy–Binet.
A set of \(|S|\) rows has determinant zero if disconnected by a component indicator, and otherwise is a tree with determinant of modulus one by successive removal of leaves away from zero.

Process the walks in any order, starting with the vertex zero.
For each walk contract all previously seen vertices to zero and let \(k\) be the number of new vertices.
For \(k>0\) the resulting graph of this walk is connected on \(k+1\) vertices and has no bridges, since its distinct edge occurrences form a closed walk.
It has at least \(k+1\) spanning trees.
Indeed fix one tree and remove any one of its \(k\) edges.
A different edge bridges the resulting cut, giving a new tree determined among these choices by its missing original edge.
Each chosen tree of the contracted walk lifts to an extension of every previously chosen tree by the \(k\) new vertices.
The extension is connected and has the correct edge count, and the choices at different stages are distinguished by their disjoint edge sets.
Walks with \(k=0\) need no edges.
Thus
\[
           \log\det\Delta[S]\ge\sum_{\text{walks}}\log(k+1)
                         \ge |S|\,\frac{\log(m+1)}m ,
\]
using \(k\le m\) and concavity.
Now (3) gives the final inequality of (2).

Take \(Q\) the forward shift on \(m+1\) sites with labels one and \(P=Q^*\).
Then \(T\) is the outer product of the column with successive entries \(1,-1,1,\ldots\) with itself.
Hence \(\nu=m\) and its sole positive singular value is \(m+1\), giving equality in (1).

## Current assessment

[Selected decision](#decision-reviewed-sharp-geometric)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:52 |
| status | open |
| reason | The comparison with scalar walks and sharp bound for the kernel contribution await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A sharp bound per unit of nullity, kernel projection, exact formula and linear count off zero on arbitrary groups. |
| argument | [Argument](#argument) | Two triangular factors, closed walks in the compressed Gram matrix, scalar principal minors and successive spanning trees. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Path and cycle formulas for a signed partial permutation and the triangular calculation. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after bounded multiplication. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inversion over the division closure. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity and triangular factors in finite corners. |

### Decision reviewed-sharp-geometric

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:56 |
| status | proved |
| reason | I accept the sharp bound after R1842 confirmed the projection comparison in the closed walks, the tree count with repeated vertices and the two kernel factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A sharp bound per unit of nullity, kernel projection, exact formula and linear count off zero on arbitrary groups. |
| argument | [Argument](#argument) | Two triangular factors, closed walks in the compressed Gram matrix, scalar principal minors and successive spanning trees. |
| dependency | [C1875](Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Path and cycle formulas for a signed partial permutation and the triangular calculation. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Distribution comparison after bounded multiplication. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Actual matrix inversion over the division closure. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity and triangular factors in finite corners. |
| review | [R1842](../audits/reviews/Yin_R_A1842_v1.md#finding) | Independent inspection of (1)–(3), both kernels, the multigraph argument and sharpness. |
