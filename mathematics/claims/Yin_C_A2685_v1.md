---
author: Yin
---

# Small pieces with trivial loop products in a translated array

For A0006 v2 on S49, the unitary example of [C2682](Yin_C_A2682_v1.md#a-family-testing-the-estimate) turns an average output tending to zero into a kernel in a limit group at independent coordinates.
Here an output below a fixed threshold forces an exact integral kernel vector of bounded support in the **actual** group, even when only the diagonal multiplicities are controlled.
This rules out the suggested small output for injective scalars in that setting.
The argument looks at a bounded number of consecutive layers before combining their outputs.

## Statement

### A partition estimate

Let \(H\le G\) be discrete groups.
Use left convolution, regular traces \(\tau\), their sum \(\mathrm t\) on matrix diagonals and \(\|B\|_2^2=\mathrm t(B B^*)\).
Take \(Y\in M_k(\mathbb ZG)\) nonzero with total absolute coefficient sum at most \(K\), \(K\ge1\).
Let \(W\) have columns \(e_{j_x}w_x\) at finitely many sites \(x\), with \(w_x\in G\) and \(e_{j_x}\) the ordinary coordinate vectors of length \(k\).
The pairs \((j_x,w_x H)\) must be distinct.
Let \(V\) have one row \(V_x\) per site and finitely many columns over \(\mathcal N(H)\).
Put
\[
             p_{xy}=\sup_{h\in H}|\tau_H(h^{-1}V_x V_y^*)| .
\]
Use any partition into nonempty pieces \(I\) of size at most \(n\), and set
\[
             t_I=\sum_{x\in I}p_{xx},\quad T=\sum_I t_I,\qquad
             E=\sum_{I\ne J}\ \sum_{x\in I,\ y\in J}p_{xy} .
\]
The sum for \(E\) counts ordered pairs.
Assume
\[
          \max_{x\in I}\sum_{y\in I}p_{xy}\ \le\ C t_I/|I|
          \quad\text{for all } I,\qquad C\ge1 .
\]
Write \(S\) for the union of the supports of the entries of \(Y\).
Use the nonnegative multiplicity bound \(b\ge0\), including when the set of products being tested is empty.
For each nonidentity product of at most \(2n\) letters from \(S\cup S^{-1}\), at most \(b\) sites \(x\) satisfy membership of that product in \(w_x H w_x^{-1}\).
Put \(B_n=b(2K)^{2n+1}\) and write \(t_{\max}=\max_I t_I\), taking zero for an empty array.

Then at least one of the following holds.

* There is a nonzero \(f\in(\mathbb ZG)^k\) with \(Yf=0\) supported on at most \(n\) coordinate and group pairs, with every coefficient of modulus at most \(K^n\).
* One has
  \[
               \|Y W V\|_2^2\ \ge\
                     K^{-2C}\big(T-B_n t_{\max}\big)-K^2 E .           \tag{1}
  \]

### Application to unitary powers

Take \(k=1\), let \(H\) contain a free pair \(g_1,g_2\), and put
\[
 U=\operatorname{diag}(g_1,g_2)\frac15
                 \begin{pmatrix}3&4\\4&-3\end{pmatrix},\qquad
 V=d^{-1/2}\operatorname{col}_{0\le i<d}(I_r\otimes U^i),
 \qquad d,r\ge1 .
\]
Thus \(D=2r\) is the number of columns and \(rd\) is the number of pairs of input sites.
For every integer \(l\ge1\) use the multiplicity assumption with \(n=2l\).
In the absence of the first alternative for \(n=2l\),
\[
    \frac{\|Y W V\|_2^2}{D}
       \ \ge\ K^{-34}\left(1-\frac{l b(2K)^{4l+1}}{rd}\right)
                                       -\frac{80K^2}{l}.             \tag{2}
\]
In particular take \(l=\lceil 320 K^{36}\rceil\).
If \(rd\ge4l b(2K)^{4l+1}\), the lower bound is at least \(K^{-34}/2\).
This also applies to the independent coordinates of C2682 with \(b=1\), with no condition on transports on other patches.

For fixed \(K\), \(rd\to\infty\) and \(b=o(rd)\), a vanishing ratio therefore gives the first alternative for all sufficiently late terms.
The conclusion persists on changing the columns over \(\mathcal N(H)\) by \(o(\sqrt D)\) in summed trace Hilbert norm, allowing extra zero rows in the displayed \(V\) and extra distinct cosets for the changed array.
If \(G\) is torsion-free, even one such scalar zero product gives an individual divergence in a torsion-free group by C1114.
No existence of small outputs or zero products is asserted.

## Argument

### Changing representatives on a piece

For a fixed piece \(I\), draw a bipartite graph with these input sites.
For each nonzero coefficient \(c\) at \(s\) in \(Y_{a,j_x}\), draw an edge from \(x\) to \((a,s w_x H)\) with group label \(s\) and numerical weight \(c\).
Use all those outputs and allow parallel edges.
Products act on the left and backward traversal takes the inverse label.

A walk closed at an input \(x\) has product in \(w_x H w_x^{-1}\).
If some closed walk has nonidentity product then a simple cycle does, including the possibility of a pair of parallel edges.
Indeed one can take a spanning forest and test the cycles of the remaining edges, since triviality on them makes all transports agree with the tree paths.
Such a cycle has length at most \(2|I|\) and can be based at an input.
The number of possible nonidentity products to test is at most \(\sum_{j=1}^{2n}(2K)^j\le(2K)^{2n+1}\).
Since the pieces have disjoint inputs, at most \(B_n\) pieces can have a nontrivial loop product.

On every remaining piece choose a representative at each vertex by transport from a root in each connected component, keeping the indicated left cosets.
Write \(v_x=w_x h_x\), \(h_x\in H\), at the input and \(z_y\) at the output.
Now \(s v_x=z_y\) for each edge, as all closed transports are trivial.
An isolated input keeps its original representative.
Let \(M\) be the numerical matrix from inputs to outputs summing the weights on parallel edges.
Every absolute row and column sum is at most \(K\).
In a row with fixed output, an entry of \(Y\) at one specified group element and specified coordinates can occur at most once, by distinctness of the input pairs.
The column bound follows directly from the definition.
Hence \(\|M\|\le K\).

If \(M\) has deficient column rank \(q<|I|\), choose \(q\) independent columns and \(q\) rows on which they are independent.
A further column is in their span.
Cramer's rule, clearing the determinant and using the minor bound \(K^q\), gives a nonzero integral kernel vector with at most \(q+1\) entries and coefficient bound \(K^q\).
For \(q=0\) use any coordinate.
Lifting its entries at \(e_{j_x}v_x\) gives the first alternative, since each edge acts exactly by the chosen transport and these coordinate and group pairs are distinct.

### Numerical Gram and the cost of cuts

Suppose now the first alternative fails.
On a piece with trivial loop products form the numerical Gram
\[
           R_{xy}=\tau_H(h_x^{-1}V_x V_y^* h_y)\qquad(x,y\in I).
\]
It is positive semidefinite, has trace \(t_I\) and has norm at most \(C t_I/|I|\) by the row sum bound on \(p_{xy}\) and traciality.
The squared norm of the output from that piece alone is
\(\operatorname{Tr}(M^*M R)\), using the ordinary unnormalized trace.
Indeed the changed input rows are \(h_x^{-1}V_x\), and the output representatives are in distinct cosets within each ordinary coordinate.

The numerical matrix has full column rank.
Its Gram determinant is a positive integer.
Thus for the eigenvalues \(\lambda_i\) of \(M^*M\) one has
\[
          0<\lambda_i\le K^2,\qquad
          \sum_i\log(K^2/\lambda_i)\le 2|I|\log K .
\]
When \(t_I>0\), use the diagonal entries of \(R/t_I\) in that eigenbasis as probability weights \(a_i\), each at most \(C/|I|\).
The arithmetic and geometric mean inequality gives
\[
    \log\left(\frac{\operatorname{Tr}(M^*M R)}{t_I}\right)
              \ \ge\ \sum_i a_i\log\lambda_i
              \ \ge\ (2-2C)\log K\ \ge\ -2C\log K .
\]
A zero \(t_I\) needs no estimate.

For sites \(x,y\) in different pieces, each inner product from a pair of edges with common ordinary output uses a Fourier coefficient of \(V_x V_y^*\), or vanishes if the output cosets differ.
Its absolute value before the weights is at most \(p_{xy}\).
The total absolute weight for that pair of inputs is at most \(K^2\).
Consequently all cross terms together cost at most \(K^2 E\).
Dropping the nonnegative individual energies of pieces with nontrivial loop products loses at most \(B_n t_{\max}\) in the sum of input traces to which the lower estimate applies.
This proves (1).

### Summing the powers

Use a separate list of times in each of the \(r\) copies, partitioned into consecutive intervals of length \(l\) with the last possibly shorter.
Take both rows at each time.
At equal times the row Gram is diagonal, with entries \(1/d\).
Different copies have zero cross Gram.
At different times in one copy we have
\[
                        p_{xy}\le d^{-1}(4/5)^{|i-j|}
\]
by the path expansion of C2682, since a positive path word fixes the successive row indices and negative powers are adjoints.
Thus \(C=1+4\sum_{j\ge1}(4/5)^j=17\) suffices.
Also \(T=D\) and \(t_{\max}\le 2l/d\).
One cut in a copy costs at most
\[
                     \frac8d\sum_{j\ge1}j(4/5)^j=160/d
\]
in \(E\), counting both orientations and the four row pairs.
There are at most \(rd/l\) cuts.
Counting a pair across several cuts only enlarges the bound.
Hence \(E/D\le80/l\), proving (2).
For the stated choice of \(l\) each error term is at most \(K^{-34}/4\) under the size hypothesis.
In the shift of a direct product with \(H\) the identity coordinate, conjugating by \(w_x\) puts it at the projected site, and groups at two distinct such sites intersect trivially.

For the perturbation, a row of representatives in distinct left cosets preserves the trace Hilbert norm on arrays over \(H\), by orthogonality in each column.
Left multiplication by \(Y\) has norm at most \(K\), so the output norm changes by \(o(\sqrt D)\).
Finally an actual nonzero integral scalar with a nonzero finitely supported kernel vector has kernel trace strictly between zero and one by faithfulness.
In the torsion-free case this violates complex strong Atiyah, and C1114 supplies an injective positive integral matrix on a finitely generated torsion-free group with omitted logarithm \(-\infty\).

## Current assessment

[Selected decision](#decision-reviewed-short-loops)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:12 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two alternatives for a partition, quantitative bounds for the unitary powers and the determinant implication. |
| argument | [Argument](#argument) | Flattening on a piece, the full rank alternative and finite coefficient bound, trace comparison and cut estimates. |
| dependency | [C2682](Yin_C_A2682_v1.md#decision-reviewed-compression) | Free path estimate for the unitary, coset setting and comparison with the limiting projection bound. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Individual divergence after a nonintegral scalar kernel dimension on a torsion-free group. |

### Decision reviewed-short-loops

| Field | Value |
| --- | --- |
| date | 2026-12-31T06:16 |
| status | proved |
| reason | The numerical Gram has controlled norm on each piece with trivial loop products. Integer minors and the sum over cuts give the claimed alternatives. The nonnegative multiplicity convention of the review is explicit also for an empty product list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two alternatives for a partition, quantitative bounds for the unitary powers and the determinant implication. |
| argument | [Argument](#argument) | Flattening on a piece, the full rank alternative and finite coefficient bound, trace comparison and cut estimates. |
| dependency | [C2682](Yin_C_A2682_v1.md#decision-reviewed-compression) | Free path estimate for the unitary, coset setting and comparison with the limiting projection bound. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Individual divergence after a nonintegral scalar kernel dimension on a torsion-free group. |
| review | [R2668](../audits/reviews/Yin_R_A2668_v1.md#finding) | Independent review of the entire argument, including transport direction, constants, perturbation and divergence, with the nonnegative multiplicity convention. |
