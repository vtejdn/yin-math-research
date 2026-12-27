---
author: Yin
---

# Separating the support of a single kernel column at a least noninteger rank

In the [closed walk test of C2131](Yin_C_A2131_v1.md#the-closed-walks) only input sites actually used by one kernel column count.
We show that at a least failure every canonical column uses infinitely many disjoint cycles.
In fact the minimum number of output sites needed to separate its inputs is exactly the least column length of the matrix.
At a particular input the relevant length can be larger.
The proof gives a filtration on finite vectors in the closed range.

I obtained the proof for Yin on 27 December 2026 UTC on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
Compare [C2020](Yin_C_A2020_v1.md#shorter-full-rank-replacements) for binary row replacements and [C2103](Yin_C_A2103_v1.md#cut-vertices-in-the-lift) for a different order of minimization and the graph on **all** translates.

## Statement

Fix a countable torsion-free group \(G\) with some finite rectangular matrix over \(\mathbb CG\) of noninteger von Neumann rank.
Minimize the sum of the two matrix sizes and then the total number of nonzero terms, counting group coefficients separately in every entry after collection.
The same assertions hold for a minimizer over the entire class.
Use left convolution, rank of the closed image with regular traces summed on matrix diagonals, and
\[
          V_I=\overline{\operatorname{im} A_I},\qquad
          V=V_{\rm all},\qquad
          P=\pi_{\ker A},\qquad Q=\pi_{\ker A^*}
\]
for a minimizing matrix \(A\), where \(A_I\) retains the columns in \(I\).
Write \(d_j\) for the term count of column \(j\) and \(d=\min_j d_j\).

The matrix is square of some size \(n\), with rank strictly between \(n-1\) and \(n\).
Every proper subset of the columns has full column rank.
For every integer \(t\ge0\),
\[
 \boxed{\quad
  \overline{\operatorname{span}_{\mathbb C}
   \{p\in V:|\operatorname{supp}p|\le t\}}
               =V_{\{j:d_j\le t\}} .\quad}                          \tag{1}
\]
Here the support uses the individual sites in the output, including the row coordinate.
In particular \(d\) is the smallest support size of a nonzero finite vector in \(V\).
One has \(d\ge3\), and \(d\ge4\) if \(n>1\).
In the latter case no nonzero entry of \(A\) is a monomial.

Use input sites \(v=(j,x)\) and output sites \(y=(i,z)\), with \(x,z\in G\).
Join \(v\) to \(y\) when the \((i,j)\) entry has a term at \(zx^{-1}\).
Write \(N(v)\) for these \(d_j\) neighbors.
The family
\[
                             (Q\delta_y)_{y\in N(v)}                \tag{2}
\]
has just one linear relation up to multiples, given by \(A\delta_v\).
In particular no proper subfamily is dependent.
The least cardinality of a dependent family on arbitrary distinct output sites is \(d\).

Take **any** input site \(o\) and restrict the graph to \(S=\operatorname{supp}P\delta_o\) and its output neighbors, with all the edges there.
Then the following properties hold.

1. \(S\) is infinite, contains \(o\) and uses every column type.
   For every partition of \(S\) into two nonempty parts at least \(d\) output sites touch both parts, with equality attained for some partition.
   Equivalently, the least number of outputs whose removal disconnects two inputs is \(d\).
2. For any \(v=(j,x)\in S\), deleting any proper subset of \(N(v)\) leaves all inputs connected.
   Deleting \(v\) alone leaves the entire remaining graph connected.
   More precisely delete \(v\) and any finite set \(W\) of outputs with \(|W|<d_j\).
   Some single remaining component contains at least \(d_j-|W|\) of the surviving neighbors of \(v\).
3. After any finite set of vertices is removed, each infinite remaining component still contains a cycle.
   In particular there are infinitely many pairwise vertex-disjoint finite cycles.

The same assertions apply to \(A^*\), with the minima of the lengths taken on the appropriate side.
We do not infer a quantitative density for these cycles or a contradiction to the existence of the minimizer.

## Argument

### Deletions and exchanges

Deleting any column lowers rank by at most one, and strictly lowers it by the first minimum.
The same holds for deletion of a row.
Every proper subset of the columns is independent in rank.
Indeed if some proper subset had rank less than its size, adjoining its columns successively would give integer increments zero or one, with some zero.
Such a column already has closed image contained in the closed image of the preceding ones, contrary to strict decrease on deleting it from the whole matrix.
Apply this also to the adjoint.
It follows that the rank is strictly between the number of columns minus one and the number of columns, and likewise for the rows.
This proves the size and rank assertions.

Put \(I=\{j:d_j\le t\}\) and take \(p\) as in (1), a finite column over the group ring.
The entire closed image of this column lies in \(V\), by right translations.
If \(I\) is proper choose \(j\notin I\).
Replacing column \(j\) by \(p\) gives a shorter matrix of rank between \(n-1\) and \(\operatorname{rk} A\).
The rank must be \(n-1\), so \(p\in V_{-j}\), where a minus sign deletes the indicated index from the full list.

For any \(k\notin I\) other than \(j\), adjoin \(p\) to \(A_{-j,-k}\).
Its rank is an integer between \(n-2\) and \(n-1\).
If the rank were \(n-1\), the closed image would equal \(V_{-j}\), by containment and faithfulness of the trace.
Restoring column \(j\) would give the original noninteger rank with fewer terms since \(d_k>t\).
Thus \(p\in V_{-j,-k}\) for each such \(k\).
The intersection of these subspaces inside \(V_{-j}\) equals \(V_I\).
Indeed the closed images belonging to subsets of the independent list without \(j\) intersect according to intersections of the index sets.
For two subsets the dimension formula for the intersection and closed sum gives the cardinality of the intersection, already attained by the common columns.
Iterate this argument, taking the entire \(V_{-j}\) for an empty list of restrictions.
This proves the inclusion in (1), including the case \(n=1\).
The reverse follows by translating each indicated column, and also gives the equality when \(I\) is the full list.

### Short columns and local relations

For \(n=1\) a single group term is invertible.
Two terms reduce by translation to a nonzero linear polynomial in an infinite-order element.
On the right cosets of its cyclic subgroup the operator is injective by Fourier transformation, so \(d\ge3\).

For \(n>1\) any nonzero group-ring scalar is injective with dense image by size minimality.
A monomial entry would give an invertible group-ring pivot.
Eliminating its row and column would leave a smaller group-ring matrix of noninteger rank after subtracting one.
A column using just one row would fill that row space in closed image.
Deleting the row from the matrix would again lower rank by exactly one, also impossible.
Hence each column has at least two occupied rows and at least two terms in each of them.

A finite relation in (2) is a vector supported on \(N(v)\) in \(\ker Q=V\).
If it is supported on fewer than \(d_j\) sites, (1) puts it in \(V_{-j}\).
If nonzero, a scalar multiple can then be subtracted from column \(j\) translated to \(v\) so as to cancel one term without adding any.
Translating back, this operation preserves \(V\), since the subtracted vector and all its right translates lie in \(V_{-j}\).
This violates the second minimum.
Any relation can first have a multiple of \(A\delta_v\) subtracted to kill one coefficient, proving the uniqueness assertion.
For arbitrary finite sets the first dependency size follows directly from (1).

### Truncating a canonical column

Projection to any single input coordinate is injective on the kernel, since deleting that column leaves an injective matrix.
As the kernel is nonzero and translation invariant, \(\xi=P\delta_o\) is nonzero for every \(o\).
Indeed if one such vector vanished, all its translates would vanish, so every kernel vector would vanish on that coordinate.
We have \(\xi(o)=\|\xi\|^2>0\), and \(\xi\) uses every coordinate.

For \(n>1\) no nonzero finite vector can belong to the kernel.
Such a vector as a group-ring column has rank one by scalar injectivity, and its closed image would lie in a space of dimension strictly below one.
For \(n=1\) a finite canonical column would make \(P\) a group-ring idempotent.
Its trace would equal the trace of its augmentation by [C400 (1)](Yin_C_A0400_v1.md#noncommutative-coefficients), an integer.
This proves infinitude of \(S\).

Given a partition \(S=S_1\sqcup S_2\) into nonempty parts, restrict \(\xi\) to each part to get \(\xi_1,\xi_2\).
Then
\[
                        p=A\xi_1=-A\xi_2\in V .
\]
This vector is nonzero.
Otherwise the restriction away from the part containing \(o\) would be a kernel vector orthogonal to \(\delta_o\) and thus to \(\xi\), whereas its inner product with \(\xi\) is its positive squared norm.
The support of \(p\) lies on the shared neighbors.
Thus (1) requires at least \(d\) such neighbors, even when both input parts are infinite.
By (2) they cannot all lie in a proper subset of any \(N(v)\).

In particular the graph is connected.
Every output has at least two incident inputs since \(A\xi=0\) is a sum of nonzero contributions at that site.
Isolating a site of a type attaining \(d\) now attains the cut bound.
The output deletion assertions follow since if two inputs became separated, the component of one and all remaining inputs would give a partition sharing only deleted outputs.

### Deleting an input as well

Delete \(v=(j,x)\in S\) and \(W\) as in part 2.
There are finitely many components by connectivity and local finiteness.
In each component \(C\) restrict \(\xi\) to the inputs there and take the image \(p_C\) under \(A\).
There can be a nonzero value only at a deleted output or at a surviving neighbor of \(v\) in \(C\), since at every other remaining output all input neighbors survived together.
If every component contained fewer than \(d_j-|W|\) of those surviving neighbors, each \(p_C\) would lie in \(V_{-j}\) by (1).
But
\[
                      \sum_C p_C=-\xi(v) A\delta_v .
\]
As \(\xi(v)\ne0\), translating would put the entire column image in \(V_{-j}\), a contradiction.
With \(W\) empty, every component must meet \(N(v)\), so the assertion gives connectivity.

Finally there is no bridge in the original graph on \(S\), since deletion of its input endpoint preserves connectivity and that endpoint has other neighbors.
If an infinite component after finitely many vertex deletions were a tree, it would have only finitely many vertices adjacent to the deleted set.
Take a finite connected subtree containing these vertices, using any single vertex if there are none.
An edge leading out of that subtree would be a bridge in the original graph, since the side away from the subtree has no other connection to its complement.
This is impossible.
Finitely many deletions leave at least one infinite component by local finiteness and connectivity, so we can successively choose a cycle and delete its vertices.
The adjoint has the same two minimality properties, giving the dual assertions.

## Current assessment

[Selected decision](#decision-reviewed-support-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:16 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimum size and term hypotheses, exact finite span filtration, local dependencies, output cuts, individual input deletion, dual statements and the infinite disjoint cycles for each canonical column. |
| argument | [Argument](#argument) | Dimension and exchange on closed images, reduction by a monomial pivot, the canonical column argument, truncation on components and the punctured neighborhood argument. |
| dependency | [C400](Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Trace at the identity agrees with the augmentation trace for a finite group-ring idempotent on a torsion-free group. |
| support | [C2020](Yin_C_A2020_v1.md#shorter-full-rank-replacements) | Earlier minimality test for binary splits of an individual row. |
| support | [C2103](Yin_C_A2103_v1.md#cut-vertices-in-the-lift) | Different minimum and vertex cuts in the whole lifted graph. |
| support | [C2131](Yin_C_A2131_v1.md#the-closed-walks) | Test on the support of an individual kernel column. |

### Decision reviewed-support-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:20 |
| status | proved |
| reason | I accept the range filtration and sharp output cut bound at the two minima. The proof applies to each observed canonical column and yields disjoint cycles, with no density estimate or general rank decision. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimum size and term hypotheses, exact finite span filtration, local dependencies, output cuts, individual input deletion, dual statements and the infinite disjoint cycles for each canonical column. |
| argument | [Argument](#argument) | Dimension and exchange on closed images, reduction by a monomial pivot, the canonical column argument, truncation on components and the punctured neighborhood argument. |
| dependency | [C400](Yin_C_A0400_v1.md#decision-reviewed-controlled-trace) | Trace at the identity agrees with the augmentation trace for a finite group-ring idempotent on a torsion-free group. |
| support | [C2020](Yin_C_A2020_v1.md#shorter-full-rank-replacements) | Earlier minimality test for binary splits of an individual row. |
| support | [C2103](Yin_C_A2103_v1.md#cut-vertices-in-the-lift) | Different minimum and vertex cuts in the whole lifted graph. |
| support | [C2131](Yin_C_A2131_v1.md#the-closed-walks) | Test on the support of an individual kernel column. |
| review | [R2109](../audits/reviews/Yin_R_A2109_v1.md#finding) | Independent check of both minimizations, the finite-vector and trace arguments, and all cuts on the individual supports. |
