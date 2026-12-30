---
author: Yin
---

# Reduction by the second moment and the mass without atoms

A strategy delegate for Yin developed the graph reduction and the moment comparison on 30 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I checked the singular case and obtained the description by finite forests under a bounded second moment.

## Statement

Use the left regular representation of a torsion-free discrete group \(G\), its trace summed on matrix diagonals \(\mathrm t\) and the integral \(\mathcal P\) of the logarithm on the strictly positive singular spectrum.
Write \(m(B)\) for the total mass of the nonatomic part of the law of \(|B|\).
For any rectangular \(B\) over \(\mathbb ZG\) put
\[
                 d(B)=\mathrm t(B^*B)-2m(B).
\]
Then \(d(B)\ge0\).
There is a square integral group matrix \(Z\) on the same group, allowing the empty matrix, with
\[
 \operatorname{size}(Z)\le\lfloor d(B)\rfloor,\qquad
 \|Z\|_{\ell^1}\le3\lfloor d(B)\rfloor,\qquad
                         \mathcal P(B)\ge\mathcal P(Z).                 \tag{1}
\]
The two logarithms are finite simultaneously.
In particular \(d(B)<1\) forces \(\mathcal P(B)\ge0\), and for \(d(B)<2\) only signed scalar trinomials can obstruct the sign.
This last implication makes no assertion about the atoms of a general trinomial.
Consequently the uniform question on any family of torsion-free groups is equivalent to a common finite lower bound on each class \(d(B)\le D\).
The reduction through the integer edge count \(q\) below does not require the spectral law.

For any selfadjoint integral matrix \(X\) on such a group let \(m\) be the mass without atoms in its summed law.
If for some real \(a\)
\[
                     \mathrm t((X-aI)^2)<2m+2,                     \tag{2}
\]
then \(\mathcal P(f(X))\ge0\) for all \(f\in\mathbb Z[t]\).

Let the probability laws of selfadjoint integral group matrices \(X_n\) over torsion-free groups, of orders \(k_n\) allowed to vary, converge weakly to an atomless probability \(\nu\).
Use the trace divided by the matrix order here.
If the second moments are bounded along some infinite subsequence, for every \(a\in\mathbb R\)
\[
       \int (x-a)^2\,d\nu(x)\ge2.
\]
At equality \(a\) is an integer and \(\nu\) is the translate by \(a\) of a weak limit of adjacency laws of ordinary finite unweighted forests.
In particular
\[
                        \int\log|f(x)|\,d\nu(x)\ge0
                        \qquad(0\ne f\in\mathbb Z[t]).               \tag{3}
\]
Conversely every atomless weak limit of those forest laws translated by a fixed integer \(a\) occurs with equality.

For atomless limits of **singular** probability laws of square integral group matrices under the same boundedness condition, the second moment about zero is at least two.
The equality cases are the images of atomless weak limits of the forest laws under \(x\mapsto|x|\).
They satisfy (3) for \(f(x)=x\) and for nonzero integral polynomials in \(x^2\).

## Argument

### Counting signed occurrences

To see this, split the collected coefficient \(c\) of each group element in each entry into \(|c|\) occurrences of its sign times that element.
Use the bipartite graph on row and column types with one edge for each occurrence.
Let
\[
           q=\sum_C(e_C-v_C)_+ ,
\]
where \(e_C,v_C\) are the numbers of edges and vertices in a connected component \(C\).
The exact expansion in the group basis gives \(\mathrm t(B^*B)=\sum c^2\), which dominates the edge count on each component.
On a tree, translation at the vertices makes the matrix constant by the [tree change in C1762](Yin_C_A1762_v1.md#passage-to-one-connected-cover), so the nonatomic mass vanishes.
In any other component that mass is at most the smaller of the two vertex counts by color, by polar decomposition.
Thus \(0\le q\le d(B)\), including components consisting of isolated vertices.

The quantity \(q\) cannot increase on deletion of edges and vertices.
Indeed deleting a nonbridge reduces the cycle rank \(e_C-v_C+1\) by one, and deleting a bridge splits it additively between the two pieces.
The positive part after subtracting one from each rank therefore has nonincreasing sum.
Remove isolated vertices and recollect cancellations whenever necessary.
Consider a vertex of degree at most two, taken on the row side by passing to the adjoint if needed.

* If it has just one neighbor, put that row and column first, giving
  \[
                          \begin{pmatrix}u&0\\v&D\end{pmatrix}.
  \]
  Here \(u\) is a nonzero sum of one or two signed group elements.
  Up to multiplication by a unitary group element this is an integral constant or a nonzero Laurent polynomial on an infinite cyclic subgroup, so it is injective with nonnegative logarithm by [C1762](Yin_C_A1762_v1.md#logarithm-of-a-symbol).
  One can delete the two vertices and retain \(\mathcal P(D)\) as a lower bound for the logarithm.
  For invertible \(u\), factor off the lower shear with entry \(vu^{-1}\).
  The [metric calculation of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) gives a nonnegative correction since the inverse adjoint of the shear sends \((0,y)\) in the adjoint kernel of the diagonal factor to \((-(vu^{-1})^*y,y)\).
  Pad by zero rows or columns and identity on the shear if necessary.
  For general \(u=U|u|\), \(U\) is unitary by the equal support traces.
  Replace \(u\) by \(U(|u|+\epsilon)\), then let \(\epsilon\downarrow0\).
  The full matrix always has kernel \(0\oplus\ker D\), including at zero.
  On its fixed orthogonal complement the logarithm is upper semicontinuous by decreasing continuous truncations.
  This proves the lower bound.
  If \(\mathcal P(D)=-\infty\), the logarithm before deletion is also \(-\infty\).
  Indeed the positive spectral subspace of \(|D|\) through \(t\), embedded in the second coordinate, is orthogonal to the full kernel and the full matrix has norm at most \(t\) there.
  Its dimension is therefore at most the positive singular mass through \(t\) of the full matrix, by projection onto that spectral space.
  Integrate these counts against \(dt/t\) on \((0,1]\).

* If the neighbors are distinct, use either occurrence \(u\) as a unitary pivot.
  The matrix and its Schur complement are
  \[
            \begin{pmatrix}u&w\\v&D\end{pmatrix},\qquad S=D-vu^{-1}w ,
  \]
  where \(w\) has just one signed occurrence.
  The occurrence graph for \(S\) before collection contracts the two-edge path through the pivot row, merging its two column neighbors.
  This preserves the cycle rank of the component and hence \(q\).
  The factorization by a lower shear with entry \(vu^{-1}\), the diagonal \(\operatorname{diag}(u,S)\) and an upper shear with entry \(u^{-1}w\) adds only finite nonnegative corrections to \(\mathcal P(S)\).
  For the right shear use the preceding metric argument on the adjoint.
  The range closure of the diagonal factor is unchanged by the invertible right shear, so the left shear still has the same nonnegative correction.

At termination each remaining vertex has degree at least three.
With \(e,v\) the remaining totals, \(3v\le2e\) and \(e-v\le q\) for the original \(q\).
Thus \(e\le3q\) and each color has at most \(e/3\le q\) vertices.
Padding by zeros proves (1), even with \(q\) in place of \(\lfloor d(B)\rfloor\).
This uses the leaf and chain eliminations of [C1769](Yin_C_A1769_v1.md#leaves-and-cycles) with degree two allowed next to arbitrarily high degrees and with both signs throughout.
The estimate here counts the total number of occurrences left over after one cycle per component.

Consequently the uniform question over any family of torsion-free groups is equivalent to a finite lower bound depending on \(d(B)\) alone, in the sense of a common bound for each \(d(B)\le D\).
In the forward direction apply the original bound through size \(\lfloor D\rfloor\) and coefficient sum \(3\lfloor D\rfloor\).
In reverse use \(d(B)\le\|B\|_{\ell^1}^2\).
The graph bound with \(q\) can be used without knowing the nonatomic mass.
The individual question reduces to the remaining rectangular matrices of minimum occurrence degree at least three, with zero padding to obtain square tests.

### Centering a selfadjoint input

The mass \(m\) is unchanged by taking absolute value, since that map has finite fibers.
Use the undirected graph on the actual matrix types, excluding the diagonal identity entries.
One coefficient between distinct types and its adjoint make a single edge.
On a diagonal the pair \(g,g^{-1}\) likewise makes one loop since the group is torsion-free.
Keep one edge per pair of nonzero coefficients before splitting multiplicities.
Each edge costs at least two in the trace square, and the remaining diagonal contribution is nonnegative.
On each component conjugate by diagonal group elements to remove the labels on a spanning tree.
Tree components have zero nonatomic mass.
Every other component costs at least twice its number of vertices, which dominates twice its nonatomic mass.
An extra edge beyond one cycle would cost another two, so (2) forces each component to be constant or over a single cyclic subgroup.
Apply the [Laurent calculation](Yin_C_A1762_v1.md#logarithm-of-a-symbol) there to \(f(X)\), including singular evaluations.
For instance this applies to \(X=B^*B\), where \(\mathcal P(X)=2\mathcal P(B)\).
Only the elementary gauge and cyclic calculation from C1762 are used, with no operator norm hypothesis.

### Trimming the rows before passing to the limit

For selfadjoint matrices of the same size differing by rank \(q\), their summed counts up to any real threshold differ by at most \(q\).
Intersect the lower spectral space of one with the kernel of the difference.
Its vectors have form at most the threshold for the other matrix, so projection onto the lower spectral space for that matrix is injective there.
Reverse the roles to get the estimate.
All ranks in the following argument are regular trace dimensions.

To see this use a subsequence with a common second moment bound.
On each matrix type put the integer row energy \(b_i=\sum_{j,g}|c_{ij,g}|^2\), using the uncentered selfadjoint matrix, or the selfadjoint dilation in the singular case.
The empirical laws of the energies have bounded first moments.
Pass to a further subsequence with pointwise convergent frequencies at every integer, giving a probability law by tightness.
Choose cutoffs \(M_n\to\infty\) so slowly that the sum of the absolute errors of these frequencies weighted by the energy through \(M_n\) tends to zero.
Zero the rows and columns with \(b_i>M_n\).
This loses only a vanishing fraction in rank.
The retained row energies are uniformly integrable.
Indeed they are bounded by the truncated original energies, and the limiting law has finite first moment.

The resulting operators also have uniformly integrable squared spectral values.
For a fixed \(s\) further zero rows and columns with retained energy above \(s\).
The remaining operator has norm at most \(s\), since integrality bounds both absolute row and column sums by \(s\).
The squared trace Hilbert error per type is bounded by twice the average energy above \(s\).
On the projection where the original retained modulus exceeds \(2s\), subtracting this new operator leaves at least half the trace Hilbert norm there.
Thus the squared spectral tail is bounded by eight times the average row energy above \(s\).
Consequently the retained laws converge with second moments to the same limit as the original ones.

We can therefore work with the retained matrices, still denoted by \(X_n\), having the same weak limit and convergence of the second moments.
For fixed \(a\) the centered second moments converge as well.

### The equality case

The number \(s_n\) of tree components in the undirected graph is \(o(k_n)\).
Indeed, trees with more than \(M\) vertices number at most \(k_n/M\).
Those with a coefficient of absolute value above \(P>2|a|+1\) number at most \(O(k_n/P^2)\) by the trace square.
Every other tree has all eigenvalues in a fixed finite set by the tree change and integrality.
The fraction of the mass in this closed set tends to zero by atomlessness.
Let \(M,P\) increase.
Indeed each tree counts at least one matrix coordinate, and all its mass lies in that finite set in the last case.
Writing \(e_n\) for the number of edges including loops, we have
\(e_n\ge k_n-s_n\) and \(2e_n\le\mathrm t((X_n-aI)^2)\).
This proves the lower bound on the centered moment of \(\nu\).

At equality \(e_n=k_n+o(k_n)\).
The diagonal identity coefficients then have mean squared deviation from \(a\) tending to zero.
Thus \(a\) is an integer and all but \(o(k_n)\) of those coefficients equal \(a\).
Only \(o(k_n)\) edges have coefficient of magnitude above one by the same remaining trace budget.
Set the diagonal identity terms to \(a\), drop those heavier edges, and keep at most a tree and one extra edge in each original component.
Indeed the original number of excess edges was
\(\sum_C(e_C-v_C)_+=e_n-k_n+s_n=o(k_n)\), and discarding edges does not increase that sum.
These changes have rank \(o(k_n)\), counting at most two per edge.
Subtract \(aI\) for the forest comparison.

Each tree component becomes an ordinary unsigned tree by a change of labels and signs at its vertices.
For a component with exactly one cycle, make the same change along a spanning tree.
If the last label is trivial, the component is an ordinary signed matrix.
Such components of bounded order have spectra in a fixed finite set, since there is just one additional edge, possibly parallel to a tree edge or a loop.
The current limit law is still atomless, so each fixed range of bounded orders covers a vanishing fraction of the coordinates.
The number of these components is therefore \(o(k_n)\) by the same count as above.
Drop the last edge of each of them, again at vanishing rank cost.

In the other components the last label has infinite order.
Replace it by the cyclic shift of order \(j\), using \(j\) copies also on all the already ordinary components.
For the fixed finite matrix this approximates its probability law as \(j\to\infty\), by the discrete circle averages of each continuous test on the matrix symbol.
Each shift joins successive copies of the spanning tree.
Cutting just one wraparound edge leaves a tree and costs rank fraction at most \(2/j\) in the enlarged matrix.
This also works for a loop, and for a cycle of length two with parallel edges.
Every remaining sign can now be removed by vertex signs along the tree.
Choose \(j\to\infty\) sufficiently large for each finite list, for example to approximate the first \(n\) functions of a countable convergence-determining family of bounded continuous tests within \(1/n\).
This gives a sequence of ordinary forests whose laws translated by \(a\) converge to \(\nu\).

Conversely the adjacency matrices of finite forests are integral symmetric with normalized second moment at most two, by counting edges.
If their laws converge to an atomless probability, the lower bound already proved and lower semicontinuity of the second moment give equality at center zero.
Translating by an integer gives the stated converse.

For (3) apply \(f\) to the shifted forest matrices.
Every resulting matrix has nonnegative omitted logarithm by the constant matrix case of C1762.
The mass at the finite root set tends to zero.
Thus integrating \(\max(-T,\log|f|)\) against the probability laws gives at least \(-o(1)T\) for each fixed \(T>0\).
The positive parts are uniformly integrable by the common second moment bound and logarithmic growth.
Pass to the weak limit and then increase \(T\) to obtain (3).

Finally the selfadjoint dilation with off-diagonal entries \(B,B^*\) of a square matrix has probability law the symmetrization of its singular probability law, by polar decomposition and equality of the two kernel traces.
This preserves the second moment about zero and atomlessness of the limit.
Use the selfadjoint result at \(a=0\) and push forward by absolute value.
The instance of (3) with \(f(x)=x\) uses \(\log|x|\) on the symmetric law, and the even polynomial cases are unchanged.
Conversely take the adjacency matrices of the forests themselves as square matrices in the singular test.

This reduction gives no estimate in general at a fixed positive excess beyond the stated cases.
The signed scalar trinomial problem already occurs with three edges on two types.
The two original torsion-free questions remain open.

## Current assessment

[Selected decision](#decision-reviewed-forests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:19 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction on the same torsion-free group with simultaneous finiteness, the exact centered condition, and the second moment and forest characterization of atomless weak limits including the singular cases. |
| argument | [Argument](#argument) | Counting independent cycles, triangular eliminations, fixed kernel limits, trimming row energies, cyclic approximation by forests and the polynomial logarithmic comparison. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Changing the vertex labels along a tree and the constant and cyclic Laurent matrix calculations. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | The change in the omitted logarithm under multiplication by a bounded invertible shear on either side. |
| support | [C1769](Yin_C_A1769_v1.md#decision-reviewed-short-shapes) | Leaf deletion and degree two elimination as earlier methods, here with arbitrary neighboring degrees. |

### Decision reviewed-forests

| Field | Value |
| --- | --- |
| date | 2026-12-30T15:28 |
| status | proved |
| reason | R2542 checked both reductions, the two directions of finiteness through singular pivots, escape of second moments and both characterizations by forests. The bounded subsequence hypothesis and atomlessness apply in the indicated limit arguments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction on the same torsion-free group with simultaneous finiteness, the exact centered condition, and the second moment and forest characterization of atomless weak limits including the singular cases. |
| argument | [Argument](#argument) | Counting independent cycles, triangular eliminations, fixed kernel limits, trimming row energies, cyclic approximation by forests and the polynomial logarithmic comparison. |
| dependency | [C1762](Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Changing the vertex labels along a tree and the constant and cyclic Laurent matrix calculations. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | The change in the omitted logarithm under multiplication by a bounded invertible shear on either side. |
| support | [C1769](Yin_C_A1769_v1.md#decision-reviewed-short-shapes) | Leaf deletion and degree two elimination as earlier methods, here with arbitrary neighboring degrees. |
| review | [R2542](../audits/reviews/Yin_R_A2542_v1.md#finding) | The whole proof, including both limit assertions and the changes of trace. |
