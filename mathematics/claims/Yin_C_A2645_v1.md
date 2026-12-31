---
author: Yin
---

# Compressing group labels to the dimension of a principal minor polynomial

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I want to bound the size of the matrix left by a height comparison.
The dimension of the scalar exponent span can be far smaller than the number of labelled rows.
To use it we must account for cancellations in the principal determinants.
I use the cycle product method of [Lin and Sturmfels, Section 2](../literature/pdf/LS09--arxiv-v3.pdf#page=3).

## Statement

### Removing labelled rows

Let \(C\) be a numerical complex matrix of order \(n\), and set
\[
           p(x)=\det(I+\operatorname{diag}(x_i)C)
                         =\sum_{S\subseteq[n]}\det C_{S,S}\, x^S ,
         \qquad x^S=\prod_{i\in S}x_i .
\]
Let \(V\subseteq\mathbb R^n\) be the span of the exponent vectors with nonzero coefficients, and put \(d=\dim V\).
Use the constant coefficient one also when \(n=0\).
For a discrete group \(\Gamma\), choose arbitrary \(g_i\in\Gamma\) and take
\[
                          Z=I+\operatorname{diag}(g_i)C
\]
in left convolution.
Write \(\ell(Z)\) for the integral of the logarithm on the full singular law with the regular trace summed on the diagonal, counting a kernel as negative infinity.
If injective, this is the omitted logarithm \(\mathcal P\) of the Task.

There are a set \(R\subseteq[n]\) of \(d\) indices, a numerical matrix \(B\) of order \(d\), and group words \(w_i\) for \(i\in R\) such that, writing \(W_i=w_i(g_1,\ldots,g_n)\),
\[
             \boxed{\quad\ell(Z)=
                     \ell\big(I+\operatorname{diag}(W_i)B\big).\quad}  \tag{1}
\]
The two matrices are also simultaneously injective.

If the matrix on the right loses at least one unit of rank on one of its diagonal components specified below, the original loses at least one unit of rank.
We do not claim preservation of the omitted logarithm when there are nonzero kernels.

The data \(R,B,w_i\) can be chosen from \(C\) alone.
Restriction of coordinates gives an isomorphism \(V\to\mathbb R^R\).
Moreover
\[
           \det(I+\operatorname{diag}(x_i)_{i\in R}B)
                              =p(x)\big|_{x_i=1,\ i\notin R}.         \tag{2}
\]
In particular distinct supported exponents never coalesce, and no coefficient is changed.
For any homomorphism \(\phi:\Gamma\to\mathbb R^k\),
\[
                \sum_{i=1}^n v_i\phi(g_i)=\sum_{i\in R}v_i\phi(W_i)
                                       \qquad(v\in V).               \tag{3}
\]
Thus the rank of this map on the original exponent span is exactly the dimension of the span of the resulting word images.

### Effective coefficient bound

Suppose \(D\) is a positive integer such that \(D\) times each minor of \(C\), of every order and with arbitrary row and column sets, is an integer.
Assume every principal minor has modulus at most \(A\ge1\).
Set
\[
                K_0=1,\qquad K_j=A+j!\,K_{j-1}^{\,2j}\quad(j\ge1).
\]
Then for \(d>0\) the resulting matrix can be chosen to satisfy
\[
                D B_{ij}\in\mathbb Z,\qquad |B_{ij}|\le K_d D^{d-1}.  \tag{4}
\]
In fact all its minors have the same denominator bound in the sense that \(D\) times any of them is integral.

In the terminology of the Task, a lower bound \(-F(k,N)\) for injective integral matrices of order at most \(k\) and absolute coefficient sum at most \(N\) over the given group therefore yields
\[
           \ell(Z)\ \ge\
              -F\!\left(d,\left\lceil dD+d^2 K_d D^d\right\rceil\right)
              -d\log D                                              \tag{5}
\]
whenever \(Z\) is injective and \(d>0\).
For \(d=0\) the matrix is always invertible and has logarithm zero.
The result uses no torsion restriction.

## Argument

### Recovering all directed cycles

Draw an arrow \(i\to j\) if \(C_{ij}\ne0\), allowing loops.
The space \(V\) equals the span of the vertex indicators of all directed simple cycles.
Indeed a nonzero principal determinant has a supported permutation, which decomposes into such cycles.
For the reverse inclusion induct on the cycle length \(k\), with loops immediate.
For a cycle on \(S\) of length \(k\) it suffices to treat the case \(\det C_{S,S}=0\).
There is a different supported permutation since one nonzero term by itself could not cancel.
If it splits into shorter cycles, the desired vector is their sum.
Otherwise we have two different directed Hamilton cycles on \(S\).

Use the chord construction in the proof of [Lin and Sturmfels, Lemma 6, pp. 4–5](../literature/pdf/LS09--arxiv-v3.pdf#page=4).
We need only the following weaker splitting, proved here.
Take an arrow of the second cycle having a different successor from the first and follow the first cycle back from its head to its tail.
This is a shorter simple cycle.
After removing those arrows from the union with multiplicity, the in- and out-degrees still agree at each vertex.
Follow remaining arrows until a vertex repeats, remove the resulting simple cycle, and continue until no arrows remain.
The total length of all cycles including the first short one is \(2k\), so at most one has length \(k\).

Twice the indicator of \(S\) is the sum of all the resulting vertex indicators by counting outgoing edges.
Subtract the possible one full copy of the indicator.
The claim follows from induction over \(\mathbb R\).

### The graph for the change of basis

Order the strongly connected components so that \(Z\) is block upper triangular, possible since the graph on components is acyclic.
We may discard all strictly off-diagonal blocks for (1)–(3).
They enter no principal determinant, by triangularity on every coordinate restriction.
For the full logarithm, triangular blocks \(X,Y\) give the identity
\[
             \begin{pmatrix}X&L\\0&Y\end{pmatrix}
              =\begin{pmatrix}I&0\\0&Y\end{pmatrix}
               \begin{pmatrix}I&L\\0&I\end{pmatrix}
               \begin{pmatrix}X&0\\0&I\end{pmatrix}.
\]
Full logarithms thus add by C513, including negative infinity.
Injective diagonal blocks give injectivity by back substitution.
If one diagonal block has nullity \(\delta>0\), the input on the prefix up to and including it maps into the earlier coordinates plus the range closure of that block.
Therefore the nullity of the whole matrix is at least \(\delta\) by trace dimension.
These facts will also apply on discarding new off-diagonal blocks after elimination.
The space \(V\) splits as a direct sum over the components by the cycle description.

A singleton without a loop gives just an identity block and contributes dimension zero.
Work within a remaining component \(U\), so every vertex has an outgoing arrow.
On its vertices use the equivalence relation generated by identifying any two heads of arrows with the same tail.
Write \([i]\) for the class of \(i\) and \(t(i)\) for the common class of all successors of \(i\).
Make an auxiliary directed multigraph \(Q\) with these classes as vertices and **one edge indexed by each \(i\in U\)**, from \([i]\) to \(t(i)\).
It is strongly connected because original directed paths project to walks.

The summand \(V_U\) is exactly the real space of circulations of \(Q\).
Each directed cycle of the original graph gives a closed walk of \(Q\), with its vertex indicator now the edge count.
Conversely take a vector \(a\) orthogonal to \(V_U\).
Assign weight \(a_i\) to each original arrow \(i\to j\).
All closed directed walks then have weight zero.
Fix a root and define \(p_j\) to be the weight of a directed path to \(j\) from the root.
Two such paths agree in weight by appending one return path and using strong connectivity.
Thus \(p_j-p_i=a_i\) on every arrow.
The values \(p_j\) coincide on all heads of arrows sharing a tail, hence define numbers \(p_{[j]}\) on classes.
We get \(a_i=p_{t(i)}-p_{[i]}\), which pairs to zero with every circulation on \(Q\).
This gives the reverse inclusion by orthogonality.

Choose a spanning tree of the underlying multigraph of \(Q\) and let \(F\) be its edge indices.
Take \(R_U=U\setminus F\).
Any assignment on \(R_U\) extends uniquely to a circulation, using the fundamental cycles for existence and removing leaves for uniqueness.
Hence \(|R_U|=\dim V_U\) and restriction is an isomorphism.
Use the union of the \(R_U\) as \(R\).
The original graph restricted to the vertices \(F\) has no directed cycle, since its indicator would give a nonzero circulation supported on the tree.

### Gauge and elimination

For each class \(A\) choose a group word \(D_A\), starting with the identity at a root and requiring
\[
                               D_{[i]}^{-1}g_i D_{t(i)}=1
                                        \qquad(i\in F).
\]
There is a unique recursive solution on the tree, as the equation determines the unknown word at either end of a new edge from the known one.
Conjugate \(Z_{U,U}\) by the diagonal with entries \(D_{[i]}\), with inverses on the left.
Each row \(i\) of the nonidentity summand now has the single label \(D_{[i]}^{-1}g_i D_{t(i)}\).

Denote these labels on \(R_U\) by \(W_i\).
The difference of the corresponding \(\phi\)-images from the original ones is a difference of vertex potentials on \(Q\).
Pairing with a circulation gives zero.
Since the labels on \(F\) have become the identity, this proves (3).

Order \(F\) so \(C_{F,F}\) is strictly upper triangular, possible by acyclicity.
The invertible matrix \(I+C_{F,F}\) has logarithm zero by its unit triangular form.
Eliminating it leaves \(I+\operatorname{diag}(W_i)_{i\in R_U}B_U\), where
\[
           B_U=C_{R_U,R_U}-
                 C_{R_U,F}(I+C_{F,F})^{-1} C_{F,R_U} .
\]
This follows by factoring the group labels on the left out of the corresponding rows of both terms in the complement.
Elimination uses bounded invertible shears of logarithm zero, so both full logarithm and nullity are preserved.
The same elimination with scalar variables at \(R_U\) and ones at \(F\) proves (2).
No two nonzero coefficients coalesce by injectivity of restriction on \(V_U\), and the claim for \(V\) follows by direct sum.

For each \(B_U\) retain only its diagonal blocks in its own strongly connected component order.
Take \(B\) to be the direct sum of all these retained blocks, keeping \(R\) as index set.
These are the diagonal components in the statement.
Removing the off-diagonal blocks preserves all principal determinants, the full logarithm and simultaneous injectivity by the earlier triangular argument.
A loss of at least one unit of rank in any final block therefore gives at least that much loss in the original matrix.
If \(d=0\) the directed graph has no cycles, so \(Z\) itself is unipotent triangular after reordering.

### Denominators and cycle products

Deleting the off-diagonal blocks of a block upper triangular matrix preserves a common denominator for all minors in the sense used in the statement.
Indeed a minor of the resulting block diagonal matrix is zero unless the row and column counts agree block by block.
In the latter case the determinant agrees up to order sign with the old minor by block triangularity.

After the first such deletion combine the tree sets \(F\) of all components, using also any singleton without a loop as an eliminated index with identity pivot.
Use \(C\) here for the block diagonal matrix after deletion.
The pivot \(I+C_{F,F}\) has determinant one.
For any row and column sets \(I',J'\) of equal size in \(R\), the corresponding minor after elimination and before the last deletion is
\[
           \det\begin{pmatrix}
              I+C_{F,F}&C_{F,J'}\\ C_{I',F}&C_{I',J'}
           \end{pmatrix}.
\]
It is a sum of signed minors of \(C\) by expansion in the identity entries.
Thus multiplying by \(D\) makes it integral.
This proves the common denominator assertion after the last deletion as well.
All principal minors of \(B\) have modulus at most \(A\) by (2).

To bound entries, first bound the absolute product along every simple cycle of \(B\) of length at most \(j\) by \(K_j\).
This replaces the compactness argument for bounded cycle means in [C960](Yin_C_A0960_v1.md#scaling-the-error) by a recurrence.
Loops are covered by the principal minors.
Inductively consider a vertex set of size \(j\ge2\) carrying a Hamilton cycle, and choose one with largest absolute product \(M\).
We need only treat \(M>1\).
Every other supported Hamilton cycle with product of modulus \(m\) satisfies
\[
                               M m\le M K_{j-1}^{2j}.
\]
Indeed the splitting above gives at least one shorter cycle and at most one full cycle, whose product is bounded by \(M\).
There are at most \(2j\) shorter cycles, each covered by induction.

Any permutation splitting into several cycles costs at most \(K_{j-1}^j\).
Bound the selected term by the modulus of the principal determinant plus all other terms to get
\(M\le A+(j!-1)K_{j-1}^{2j}\).
This proves the increasing recurrence bound.
Every nonzero entry of \(B\) lies on some simple cycle, by the final decomposition into strongly connected blocks.
All other factors on that cycle have modulus at least \(1/D\).
This gives (4).

Finally multiply \(I+\operatorname{diag}(W_i)B\) by \(D\).
The integral matrix obtained has order \(d\) and absolute coefficient sum at most \(dD+d^2K_d D^d\), by the triangle inequality.
Multiplication by \(D\) adds \(d\log D\) in the injective case.
Using (1) gives (5).
This is a transfer of an assumed bound at controlled size, without asserting finiteness of arbitrary group ring determinants.

For the cycle argument I inspected [LS09, arXiv v3](../audits/literature/LS09/readme.md#yin), pp. 3–5, on 31 December 2026 UTC.
Lemma 6 there treats distinct cycles of length at least three with common support and expresses their product in shorter cycles.
The case of two cycles provides the chord used here.
I have given the weaker splitting needed for both inductions directly and do not rely on the general product assertion.

## Current assessment

[Selected decision](#decision-reviewed-cycle-dimension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:15 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compression of the full logarithm, simultaneous injectivity and one-sided rank transfer, exact coefficient and height identities, common denominator and effective complexity. |
| argument | [Argument](#argument) | Directed cycle indicators, potential differences on a graph of equivalence classes, spanning tree gauge, scalar elimination and quantitative cycle product estimates. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Full logarithm, multiplicativity and elementary shears, including kernel cases. |
| support | [C960](Yin_C_A0960_v1.md#scaling-the-error) | Qualitative cycle product comparison with principal minors. |
| support | [LS09, arXiv v3, Lemma 6](../literature/pdf/LS09--arxiv-v3.pdf#page=4) | The chord construction for products of different cycles on the same vertex set. The weaker splitting required here is proved directly. |

### Decision reviewed-cycle-dimension

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:19 |
| status | proved |
| reason | Even when a principal determinant vanishes, a second supported permutation recovers the cycle indicator in the span. The isolated review confirmed the tree coordinates, injectivity and full logarithm through both triangular deletions, and the explicit coefficient bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compression of the full logarithm, simultaneous injectivity and one-sided rank transfer, exact coefficient and height identities, common denominator and effective complexity. |
| argument | [Argument](#argument) | Directed cycle indicators, potential differences on a graph of equivalence classes, spanning tree gauge, scalar elimination and quantitative cycle product estimates. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Full logarithm, multiplicativity and elementary shears, including kernel cases. |
| support | [C960](Yin_C_A0960_v1.md#scaling-the-error) | Qualitative cycle product comparison with principal minors. |
| support | [LS09, arXiv v3, Lemma 6](../literature/pdf/LS09--arxiv-v3.pdf#page=4) | The chord construction for products of different cycles on the same vertex set. The weaker splitting required here is proved directly. |
| review | [R2627](../audits/reviews/Yin_R_A2627_v1.md#finding) | All statements including the span, projection under group characters, simultaneous injectivity, the common denominator and the effective estimate. |
