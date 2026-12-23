---
author: Yin
---
# Lower bounds for realizing sparse pencils on cosets

The [pencils of C1222](Yin_C_A1222_v1.md#statement) have a large negative logarithmic determinant per coordinate on torsion-free groups.
Could one obtain them from a fixed matrix by letting its group elements permute the left cosets of a subgroup?
Such a realization on all the cosets of a finite-index subgroup would give the ambient logarithmic determinant by dividing the pencil's logarithmic determinant by the index, since each coset contributes the same diagonal trace by right translation.
It would avoid the projections used to select addresses in [C1114](Yin_C_A1114_v1.md#an-injective-template).

For the choices below the original number of inputs of the circuit is small compared with its number of gates.
After the identity augmentation of C560, large individual coefficients detect the original inputs.
We recover this test even from the final pencil with coefficients of modulus one.
It rules out realizations of bounded size, including a square window keeping all incident outputs.
For injective specializations of a fixed template even extra output rows and errors in rank together must cost more than the dimension used for the small singular values, by a factor tending to infinity.

This project deduction was developed for Yin by a delegated researcher on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The main researcher independently suggested the matching weights and the argument of removing gates across a cut.

## Statement

### The choice of pencils

Use the parameter \(P\) of [C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights), sufficiently large, and a positive integer \(r\).
Take the system with \(r\) successive outputs of [C1222](Yin_C_A1222_v1.md#connecting-successive-outputs).
Write \(n\) for the outer size there and \(d\) for the total number of inputs \(x_0,\ldots,x_{r-1},y_1,\ldots,y_r\), counting all their coordinates.
Use the signed circuit and copies in that construction with these conventions.

* Each new variable has a defining row with coefficient \(+1\) on itself and one or two signed group elements on distinct earlier variables.
  Include copies among the new variables and order all of them after the original inputs.
  Use the bound of two uses after definition, with at most two uses also for an original input.
* Take two successive fresh copies for each final output and set the second to zero in its own row.
  Place these rows, called terminal rows, on the indices of the original inputs in any order.
  Call such an index a terminal, and the index of a new variable a gate.
  Thus the square block of terminal rows against original inputs is zero.

Denote the resulting matrix by \(A\), of size \(K\).
Take \(T=T(A,2)\) of [C560 (4)](Yin_C_A0560_v1.md#the-reducing-summands), of size \(2K\).
Use the embedding and balanced words of [C1222](Yin_C_A1222_v1.md#one-fixed-pair-of-generators).
For the final pencil \(B\) use the [sparse construction of C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) as follows.
Expand each collected nonzero integer coefficient of \(T\) into copies of its sign times the group label.
Use a full binary tree of copies at each input, with a separate leaf for each occurrence.
Carry out the individual word steps with the fresh variables of C781 and use a full binary tree of signed additions for each row.
Set the last sum to zero by a separate row.
In a full binary tree every non-leaf has two children.
There will be at least three leaves in every tree.
The row and column permutations putting letters on the diagonal are immaterial.

We also allow a nonempty finite direct sum of these systems at the same \(P\), with the same arithmetic data and possibly different \(r\)'s.
Use \(R\) for the sum of the \(r\)'s, taking \(R=r\) for a single system, and sum the sizes \(d,K\) as well.
Write \(M\) for the main inner width per table after repetitions, so \(M=u m_0\) with \(u\) the repetition count \(JT\) of [C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences).
The conventions preserve the estimates of C1222 for its individual blocks, and
\[
        K/d\ge c P^{0.9},\qquad d\asymp RM P^{0.1}
             \ge c'Rn\, P^{0.1-10^{-6}}.                            \tag{1}
\]
Here and below constants \(c>0\) can be decreased from line to line.

### The realizations

Use discrete groups, left convolution and the group trace summed on matrix diagonals.
Regular rank is the trace of the projection onto the closure of the range, and injectivity refers to the regular representation.
Let \(H\le G\) and let \(Y\) be a finite integral matrix over \(G\) with \(k\) columns.
Choose a finite set \(F_i\subseteq G/H\) of left cosets separately in each input coordinate.
At output \(j\) use the union \(E_j\) of all \(gF_i\) for the labels \(g\) with nonzero coefficient in \(Y_{ji}\).
The matrix \(Y_F\) over \(H\) uses the [coset formula of C134](Yin_C_A0134_v1.md#finite-coset-matrices).
For representatives \(u_c\) of the cosets, a signed term \(\epsilon g\) gives the term
\[
           \epsilon u_{gc}^{-1}g u_c
       \quad\text{from }(i,c)\text{ to }(j,gc),\qquad c\in F_i.    \tag{2}
\]
This follows by applying \(g\) to \(u_c h\) for \(h\in H\).
Call the window square if \(\sum_i|F_i|=\sum_j|E_j|\).
For the full restriction of a square \(Y\) to a subgroup of index \(N<\infty\), take all \(N\) cosets in every row and column, retaining even zero rows.

Let \(X=T\) or \(B\), of size \(m\).
Compare matrices in any common group into which both coefficient groups embed.
Allow independent permutations of rows and columns, left multiplication of individual rows by signed group elements and right multiplication of individual columns by signed group elements.
Call these operations changes of coordinates.

1. If \(X\) agrees up to changes of coordinates with a square \(Y_F\) for an injective \(Y\), then
   \[
                         k\ge c m/d\ge c' P^{0.9}.                  \tag{3}
   \]
   The same bound holds for a full restriction of a square \(Y\).
2. Let \(Z\) be a full restriction of a square \(Y\), of the same size as \(X\), after any changes of coordinates.
   There are absolute constants \(b,c>0\) for which
   \[
            \|X-Z\|_{\ell^1}\le b d
              \quad\Longrightarrow\quad k\ge c m/d .               \tag{4}
   \]
   The norm is the sum of the absolute values of all collected coefficients.
   In particular, if every row and column of \(Y\) has at most \(L\) nonzero position and label pairs, (3) follows under
   \[
                   \operatorname{rk}(X-Z)\le b' d/(1+L)^2           \tag{5}
   \]
   with an absolute \(b'>0\).
   No assumption of injectivity is needed for (4) or (5).
3. Fix a bound on \(k\) and suppose \(Y\) is injective.
   Allow a window \(Y_F\) with \(m\) input positions and \(m+q\) output positions.
   For all sufficiently large \(P\), after any changes of coordinates, with \(X_0\) denoting \(X\) padded by \(q\) zero rows,
   \[
                    \|X_0-Y_F\|_{\ell^1}\ge c_k d .
   \]
   If each row and column of \(Y\) has at most \(L\) nonzero position and label pairs, also
   \[
                 \operatorname{rk}(X_0-Y_F)
                          \ge c'_k d/(1+L)^2 .
   \]
   The positive constants \(c_k,c'_k\) and threshold on \(P\) can be taken to depend only on the bound on \(k\).
   In particular if \(Z\) is obtained by deleting any \(q\) rows of this window, then \(q+\operatorname{rk}(X-Z)\ge c'_k d/(1+L)^2\).

In parts 1 and 3 it suffices in place of injectivity that the nonzero entries of \(Y\) admit a choice of one per column in distinct rows.
Thus injective specializations of a fixed template cannot achieve both \(O(Rn)\) extra rows and rank error \(O(Rn)\) as \(P\) tends to infinity.
For a single block the small subspace retained in [C1222 (10)–(11)](Yin_C_A1222_v1.md#identity-augmentation-and-bounded-multiplicity-of-labels) has dimension at least \(n\).
The conclusion concerns the specified matrices and changes of coordinates.
It leaves open the use of more extra output rows, other changes of variables and the realization of just a small subspace.

## Argument

### The number of gates

In [the final assembly of C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) we have \(n=u n_0\).
The explicit sizes there give \(m_0/n_0\asymp P^{20\cdot10^{-9}-10^{-6}}\).
There are at most \(16P^{0.1}\) nonempty tables.
We show that there are at least \(c P^{0.1}\) and that \(\log Q_g\le C P^{0.9}\) for each table product.
Indeed by the digit split in C1108 each table covers an interval of \(H_0=P^{0.009+2\cdot0.4455}=P^{0.9}\) consecutive integers.
The primes used are in \((P,16P)\) and number \(\lfloor P/\log_2 P\rfloor\).
It suffices to bound the number in any such interval by \(O(H_0/\log H_0)\).

Here is an elementary upper sieve for this estimate.
Put \(z_*= \lfloor H_0^{1/6}\rfloor\) and in this paragraph let divisors \(a,b,j\) range over the positive squarefree integers at most \(z_*\).
Use the Möbius function \(\mu\) and Euler totient \(\varphi\), and set
\[
    W_*=\sum_j\frac1{\varphi(j)},\qquad
    y_j=\frac{\mu(j)}{W_*\varphi(j)},\qquad
    \frac{\lambda_a}{a}=\sum_{j:\,a\mid j}\mu(j/a)y_j .
\]
Then \(\lambda_1=1\), \(|\lambda_a|\le a\), and \(\sum_{a:\,j\mid a}\lambda_a/a=y_j\) by divisor inversion.
In fact in the latter sum the coefficient of \(y_b\) for \(j\mid b\) is \(\sum_{a:\,j\mid a\mid b}\mu(b/a)\), zero unless \(b=j\), when it is one.
Every chosen prime \(p\) has \(\sum_{a\mid p}\lambda_a=1\).
Summing the square of this divisor sum over the interval bounds the count above by
\[
    H_0\sum_{a,b}\frac{\lambda_a\lambda_b}{\operatorname{lcm}(a,b)}
           +O(z_*^4)
      = H_0\sum_j\varphi(j)y_j^2+O(z_*^4)
      = H_0/W_*+O(z_*^4).
\]
Indeed each multiple count has error at most one, and \(\gcd(a,b)=\sum_{j\mid a,\,j\mid b}\varphi(j)\) by grouping fractions with that common denominator by reduced denominator.
Finally \(W_*\ge\sum_j1/j\ge c\log z_*\), since writing each positive integer as a square times a squarefree number bounds the full harmonic sum to \(z_*\) by \((\sum_{s\ge1}1/s^2)\sum_j 1/j\).
This proves both table estimates.

Each table has \(m_0\) main pivot positions before repetitions.
The [extra positions](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) total \(O(SP^9)=o(m_0)\) before repetitions, using \(S\) there.
With the same inner widths \(m_g\) as in C1108, [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) therefore gives
\[
             c RM P^{0.1}
             \le d=R\left(n+2u\sum_g m_g\right)
             \le C RM P^{0.1}.                                     \tag{6}
\]

As in the [circuit cost test of C791](Yin_C_A0791_v1.md#the-cost-of-adding-a-row), we bound the growth obtainable from a gate.
Here an ordinary minor suffices.
Augment every label in the signed circuit to one.
Among the available coefficient rows on the original inputs, every square minor starts with absolute value at most one.
Adjoining a signed sum of up to two rows increases the largest absolute minor by a factor at most two by multilinearity, including the case of repeated rows.
Order the pivot inputs and pivot outputs in corresponding order, independently of their placement in \(A\).
The resulting minor of the final augmented map equals the determinant of \(R\) copies of the doubled positive diagonal matrix \(D_0 B_*\) of C1222 (7).
Its logarithm is at least \(2RM\sum_g\log Q_g=2RM\log Q\ge c RMP\).
Every circuit gate has a variable, so \(K\ge c RMP\), proving (1) by (6).

One can discard literal zero inputs to gates, propagating deletions of empty gates, since each terminal output of the invertible system is nonzero.
Separate repetitive uses by copies as in C1222.
The final copies cost \(O(d)\) more variables and the equations still give a triangular elimination with unit pivots.
Their two steps ensure that no two distinct indices have entries of \(A\) in both directions.
Indeed this holds among gates by their ordering, and the sole entry of a terminal row is at a copy gate depending only on another gate.
The original inputs remain coordinates in the lift of the small subspace.
These choices preserve the size bound \(O(RnP^{1-10^{-9}})\), the determinant and the small-space comparison there.
All rows and columns of \(A\) have at most three terms at distinct positions, and \(A\) is boundedly invertible.
Consequently [C560 (1)](Yin_C_A0560_v1.md#statement) and the word construction of C1222 apply without changing their estimates.

### Large coefficients after identity augmentation

Compute before the chosen embedding, which preserves the actual coefficients.
Use the group \(\Gamma\), letters \(a,b,z\) and matrix \(S=W^*W\) of [C560 (2)](Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) in a separate direct factor.
Here \(S\) denotes the matrix, distinct from the sheet count above.
For \(l=1,2\) put
\[
 \begin{split}
   s_l&=\tau(S_{ll}),\qquad t_l=\tau((S^2)_{ll}),\\
   k_l&=1-2s_l+t_l,\qquad c_l=s_l-t_l,\qquad
   v_l=\tau\big((S^2+S^2(1-S)^2)_{ll}\big).
 \end{split}
\]
Both \(s_l\) are at least two.
Indeed \(W_{11}=-10P_2(a)+3P_7(z)\) has coefficient at \(a\) of magnitude at least seven, and \(W_{12}=7P_3(b)-3P_7(z)z\) has identity coefficient seven, using the infinite orders in C560 and its \(P_j(g)=\sum_{h=0}^{j-1}g^h\).
The \(s_l\) are sums of squared coefficients of the corresponding columns.
Thus \(t_l\ge s_l^2\) by Cauchy–Schwarz, \(k_l>0\) and \(k_l+c_l=1-s_l\le-1\).

Write \(d_i=\tau((A^*A)_{ii})\) and \(e_i=2\operatorname{Re}\tau(A_{ii})\).
Then \(1\le d_i\le3\) by invertibility and the distinct positions in each column.
The two summands in C560 (4) give
\[
 \begin{split}
  T&=F^*F+I_K\otimes S^2(1-S)^2,\qquad
              F=A\otimes(1-S)+I_K\otimes S,\\
  D_{il}&=\tau(T_{il,il})=v_l+k_l d_i+c_l e_i .
 \end{split}                                                       \tag{7}
\]
In particular \(D_{il}\ge(t_l-s_l)^2\ge4\) by Cauchy–Schwarz on the added square.
Since the augmentation of \(T\) is the identity, even its diagonal entry at each position has more than two terms counted with multiplicity.
Its row and column sums of absolute coefficients are bounded by an absolute \(D\ge3\), by (7), the fixed \(S\) and the row and column bounds of three on \(A\).
Use the same \(D\) also for \(B\).

In fact the loss per coordinate from C1222 is large uniformly in the chosen repetition lengths \(r\).
Write \(\mathcal P\) for the integral of the logarithm over the positive singular values in the summed trace.
On the reducing summand in C560 the logarithmic integral of \(T\) is \(2\mathcal P(A)\).
The complement has trace \(K\) and contributes at most \(K\log D\), since the row and column bounds give operator norm at most \(D\) by Cauchy–Schwarz.
By C1222 (9), the signed unitary pivots in the pencil and its size bound (11),
\[
   \mathcal P(B)=\mathcal P(T)
       \le -2Rn\log Q+O(RnP^{1-10^{-9}}),\qquad
   -\mathcal P(X)/m\ge c P^{10^{-9}}/\log P .
\]

At a gate \(e_i=2\), giving \(D_{il}\le v_l+k_l-2\).
At a terminal \(e_i=0\), giving \(D_{il}\ge v_l+k_l\).
Put
\[
               w=\max_{l=1,2}(v_l+k_l)-1 .
\]
For any integral matrix \(U\), let \(h(U)\) count the triples of row, column and group label at which the collected coefficient has modulus greater than \(w\).
Changes of coordinates preserve this number.
Each terminal contributes at least one such diagonal coefficient.
Positivity bounds the modulus of any coefficient at \((il,jl')\) by \(\sqrt{D_{il}D_{jl'}}\), by the positive form on the two corresponding group basis vectors.
Every coefficient counted therefore touches one of the \(2d\) terminal positions.
We obtain
\[
                         d\le h(T)\le 4D d.                         \tag{8}
\]

### Every component contains a terminal

Use the bipartite graph of a matrix with one vertex per column and row and a separate edge per signed term, expanding integer multiplicities.
Call it the incidence graph.
The diagonal edges of \(T\) identify the row and column copies of each index within a component.
The two layers of each \(i\) are also in the same component.
Indeed, write \(T_{ij}\) here for a two-by-two block.
By C560 the column \(p=(a-1,b-1)^{\mathsf T}\) satisfies \(S p=0\), and its entries have dense range in the regular representation, since the adjoints have zero kernel on each infinite cyclic orbit.
By (7),
\[
             T_{ij}(1\otimes p)=(A^*A)_{ij}\otimes p .             \tag{9}
\]
If the block \(T_{ii}\) had no entry between layers, \(T_{ii}-(A^*A)_{ii}\otimes I_2\) would be diagonal, and (9) would force both diagonal entries to vanish.
This contradicts \(D_{il}\ge4>d_i\).

Whenever \(T_{ij}=0\), (9) gives \((A^*A)_{ij}=0\).
Expanding (7) then gives \((A+A^*)_{ij}=0\) because \(S(1-S)\ne0\) by \(t_l>s_l\).
By the absence of opposite entries between distinct indices, each wire of the circuit therefore gives a nonzero block between its indices in \(T\).
From each gate one can follow a predecessor until reaching an original input, since the ordering decreases strictly and there are no empty gates.
Every component therefore contains both layers of some terminal and a coefficient counted by (8).

### Transporting equations on cosets

We will keep term occurrences separate during eliminations.
Suppose a finite incidence graph is expanded by (2) with a finite nonempty set of cosets at each vertex and every edge carrying the set at its input bijectively to the set at its output.
On a connected component of the original graph these sets all have the same size \(N\).
At a lifted vertex the incident edges map bijectively to the incident edges at its original vertex.
We use this covering property also for a selection of edges with their endpoints.
After collecting terms, each nonzero coefficient of the original component appears \(N\) times in its expansion.
Indeed different group labels at the same row and column cannot give both the same output coset and the same \(H\)-label at a given input coset, by (2).
The count remains valid on embedding the labels in the comparison group and making changes of coordinates.

A row with just two signed terms \(g x_i+g' x_j\) on distinct columns allows substitution \(x_j=-(g')^{-1}g x_i\).
For a family of two-term rows form a graph on columns, joining the two endpoints of each row.
On a tree of such edges keep any root column and express the others from it along the tree, removing the defining rows.
Changing the root gives a right multiplication by a signed group element on the retained column.
The operation on two-term columns is the adjoint operation, retaining a row and changing it by left multiplication if the root changes.
Both operations respect changes of coordinates, since the intermediate multipliers cancel on substitution.

These tree operations commute up to changes of coordinates with the expansion just described when the selected trees lift from the original graph.
The lift of a tree consists of \(N\) trees, each determined by the choice over its root by following unique paths.
Conversely a lifted component over a connected finite graph containing a cycle must contain a cycle, since one can follow that cycle repeatedly and the transport around it permutes the finite fiber.
This applies also to loops and pairs of parallel edges.
In tree substitution the successive coset representatives in (2) cancel, also for traversal backwards using inverses, and the extra minus signs are identical on every sheet.
The retained terms are therefore expansions of the products computed downstairs.
This reasoning applies to contractions in either order on disjoint trees.

### Full restrictions and stability

For a finite matrix of signed term occurrences perform the following two operations.
First use **all** rows having two terms as edges on the columns, allowing two terms at the same column to give a loop.
Retain one root for each tree component, including isolated columns, substituting along that tree.
Discard all columns of components with a cycle and all terms at those columns.
Remove the two-term rows and keep the other rows, even if they have become empty.
Then use the adjoint operation with all two-term columns of the resulting occurrence matrix, still without collection.
Collect only at the end and call the result \(U^\circ\) for an input \(U\).
This is a way to count coefficients and makes no assertion about the rank effect of discarding components.
By the preceding transport argument, for a full restriction \(Z\) of index \(N\), even after changes of coordinates,
\[
                              N\mid h(Z^\circ).                      \tag{10}
\]
The operation starts by expanding the absolute values of collected coefficients, which agrees with expansion (2) by the distinct-label observation.

For \(B\) the first graph consists of the input trees with their term paths, together with isolated addition variables.
The only two-term rows are copies and letter steps.
The other rows have three terms at additions and one at final equations.
After the first contraction every original input has at least three occurrences by (7).
Each addition variable has two, one at its definition and one at its use, including the last sum.
Consequently the second graph consists of the summation trees, one for each output, including the equation on its last sum.
Their substitution forms the original rows up to signed left multipliers.
This proves \(B^\circ=T\) up to changes of coordinates.

We give details of the effect of changes in the occurrences.
For this purpose allow insertion and deletion of isolated vertices on either side at cost one each, as well as insertion and deletion of a single signed edge at cost one each.
To delete a vertex with incidences, charge its edges separately.
Consider one operation using two-term rows, when the old graph on columns is a forest.
Suppose each old tree has at most \(D_1\) incident terms in the rows that survive, and each old row has at most \(D_1\) terms.
If there are \(q\) edits before the operation, then after the operation there are \(O((1+D_1)q)\) edits up to changes of coordinates.

Indeed mark the old and new endpoints in the column graph of all old and new two-term rows that were edited, and all inserted or deleted columns.
There are \(O(q)\) marks, including marks at common columns first appearing as endpoints of a new edge.
At most \(O(q)\) old trees meet a mark.
Every other tree persists with unchanged substitutions when the same root is chosen.
On the affected columns there are only \(O(q)\) new components, because deleting \(O(q)\) edges or isolated vertices and adding \(O(q)\) edges or vertices to the affected trees can increase their component count by at most \(O(q)\).
All non-tree components are among these.
The old affected trees have at most \(O(D_1q)\) surviving incidences.
New surviving incidences there are bounded by this number plus the terms of edited rows, whose old and new total sizes are \(O((1+D_1)q)\).
Every changed incidence at a persistent tree is also accounted for by edited rows.
Deleting and inserting all affected roots and surviving incidences, and changing the \(O(q)\) rows entering or leaving the set of retained rows, proves the edit bound.
The same argument applies with sides interchanged.

For the first operation on \(B\) we may take \(D_1=D\), since every input tree supplies the occurrences of one column of \(T\).
For the second operation every old tree has the occurrences of a row of \(T\), and each old column has at most \(D\) terms.
Both old graphs are forests.
After collection each single edge edit changes the count \(h\) by at most one, and separating or relabelling roots by changes of coordinates alone preserves the count.
Thus
\[
                    |h(Z^\circ)-h(T)|\le C\|Z-B\|_{\ell^1}.          \tag{11}
\]
Indeed \(\|Z-B\|_{\ell^1}\) edits suffice on expanding the original matrices with multiplicity and keeping their common terms.
For \(X=T\) use \(h(Z)\) directly with \(|h(Z)-h(T)|\le\|Z-T\|_{\ell^1}\).

By (8), (10) and (11), when the error is at most \(bd\) with \(b\) sufficiently small, a positive multiple of \(N\) is at most \(C'd\).
Since \(m=kN\) this gives (4).
We pass from rank errors to coefficient errors for both (5) and part 3 at the end.

### A square window and its perfect matchings

Suppose \(Y\) is injective.
Its incidence graph has a matching covering the input types.
In fact a set of input types has at least as many neighboring output types by equality of the initial and final traces in the polar decomposition of the restriction to those columns.
Apply Hall's criterion by the [augmenting path argument of C607](Yin_C_A0607_v1.md#lines-and-distinct-marks), with input types in place of lines and output types in place of points.

Identify each matched output type with its input type.
On the matched edges \(|E_i|\ge|F_i|\), so equality of total sizes forces equality for each of them and emptiness of every unmatched output set.
The matched edges lift to a perfect matching of the window.
On any edge from type \(i\) to matched type \(j\), \(|F_i|\le |F_j|\).
Form the directed graph of these edges on the identified types.
Within each strongly connected component the sizes are equal and every internal edge acts by a bijection on the sets of cosets.

Keep in the window graph exactly those edges lying in some perfect matching.
These are precisely the expansions of the internal edges of the components of positive size.
Indeed a window matching, followed by the inverse of the fixed matching, permutes the lifted inputs.
Its cycles project to closed directed walks, proving necessity.
Conversely each internal edge lies on a directed cycle with no repeated vertices except the endpoints, allowing a loop.
Use its edges on all sheets at the corresponding types and use the fixed matching elsewhere.
The bijections give a perfect matching containing every lift of the chosen edge.
We have thus obtained complete expansions, with a common sheet count \(N\) on each component of the original directed graph.

For \(T\) every occurrence is in a perfect matching.
A diagonal choice can be used with the other diagonals, and an off-diagonal choice can be paired with a reverse edge by selfadjointness, using the remaining diagonals.
Every connected component has a coefficient counted by \(h\) by (9) and the terminal argument.
Consequently for any of the complete expansions that occurs here, its sheet count is at most \(h(T)\), since one counted coefficient forces at least \(N\) by (2).
Summing the sizes over the input types gives \(m\le k h(T)\) for \(X=T\).

### Recovering the terms of the pencil after selecting matching edges

In \(B\) each singleton final equation forces its own last sum variable in every perfect matching.
Delete these forced pairs and their incident edges, leaving the root addition row of each summation tree with two terms.
Denote the graph left after deletion by \(Q\).
We verify that every edge of \(Q\) occurs in a perfect matching and that its incidence data recover \(T\).

Each input tree, including its word paths, consists of column vertices connected through two-term rows.
Each output tree consists of row vertices connected through two-term columns for the partial sums.
The final output row vertex of this latter tree is the root addition row just described.
The terms at the input leaves in the additions join the two trees, one edge per occurrence of \(T\).
Given a perfect matching of occurrences of \(T\), select the corresponding joining edges.
In each input tree exactly one column is then used at a joining edge.
Root the tree at that column and match each two-term row to its child column.
Do the dual operation in each output tree rooted at the selected row.
This gives a perfect matching of \(Q\).
Across each internal tree edge both choices occur, since deleting that edge leaves a term on each side and either term can be selected in a perfect matching of \(T\).
For the input tree this follows from full binary copying with the word steps on individual leaf paths.
For the output tree each proper descendant subtree and its complement contain terms by full binary addition.
Thus after retaining all edges in perfect matchings of \(B\) the only additional components beyond \(Q\) are the isolated forced pairs.

The separation into input and output trees used to build \(Q\) need not be marked in a coset realization.
We describe how to recover the terms without such markings.
Every vertex of \(Q\) has degree two or three.
Call the vertices of degree three branching vertices.
In an input tree these are columns, and in an output tree they are rows.
Each tree has a branching vertex since it has at least three term occurrences.
In either tree any path between two distinct term occurrences, including the two incident term edges, meets a branching vertex.
For example, adjoin a pendant edge at each occurrence in the tree.
The resulting tree has no leaves except the pendant endpoints, and a path between two of them must branch somewhere if there is a third.

Consider the maximal paths with branching endpoints and internal vertices of degree two.
They partition the edges, since every component has a branching vertex.
Each path crosses at most one joining edge by the preceding observation.
Those with both endpoints on the column side lie wholly in an input tree, and those with both endpoints on the row side lie wholly in an output tree.
They connect the branching vertices within each respective tree.
Each remaining path has endpoints on opposite sides and contains exactly one joining edge.

First contract the trees of paths between like sides, retaining one branching vertex per tree, also when it is the only one.
For column endpoints use the two-term rows along those paths, and for row endpoints use the two-term columns.
Then eliminate along each path between unlike sides, which now joins a retained input to a retained output.
For clarity, if the successive signed terms from column to row are \(h_1,\ldots,h_{2j+1}\), eliminating the internal variables gives
\[
              (-1)^j h_{2j+1}h_{2j}^{-1}h_{2j-1}\cdots h_2^{-1}h_1
\]
with value \(h_1\) for \(j=0\).
Indeed a pair of steps from the column end substitutes \(-h_2^{-1}h_1\), and a pair from the row end multiplies by \(-h_{2j+1}h_{2j}^{-1}\) on the left.
Thus eliminating from the two ends up to the original joining edge gives the same answer.
These are precisely the substitutions in the original input and output trees with roots at the retained branching vertices.
Changing from their original roots only changes coordinates.
Summing the resulting terms gives \(T\).

All of this recovery respects each complete expansion obtained from the square window.
Degrees and sides are preserved by the bijections at incident edges.
The paths through degree-two vertices lift uniquely once their starting sheet is fixed, with their full lengths and endpoint sides preserved.
The trees between like sides project to trees, since a cycle downstairs would lift to a cycle as in the transport argument.
Choosing roots downstairs therefore gives the same contractions upstairs up to changes of coordinates.
Each path between unlike sides transports a bijection by its product of labels, with the representative changes cancelling as in (2).
Every recovered coefficient consequently repeats on all \(N\) sheets of that expansion.

Any expansion containing a component of \(Q\) gives at least one recovered component of \(T\), since neither tree contraction nor path elimination mixes components, and the actual terms of \(T\) were expanded without cancellation.
It therefore gives a counted coefficient and has \(N\le h(T)\) by (8)–(9).
The isolated pairs can be ignored in this bound.
There are \(2K\) of them, whereas \(Q\) retains at least the \(2K\) original input columns.
Hence \(m/2\le m-2K\le k h(T)\) for \(X=B\).
Together with (1) and (8) this proves (3).

### A window with extra output rows

We prove the coefficient bound of part 3 using only a matching covering the input types of \(Y\).
Suppose to the contrary that along a sequence with \(P\) tending to infinity and \(k\) bounded we have
\[
                e=\|X_0-Y_F\|_{\ell^1}=o(d)
\]
after changes of coordinates.
Thus \(e\) insertions and deletions of signed terms suffice to go from \(X_0\) to \(Y_F\).
The matching implies \(q\ge0\), and by (2) every output position of the window has at least one term, so \(q\le e=o(d)\).
Write \(N_i=|F_i|\), identifying matched output types with input types as before.
Then \(|E_i|=N_i+\epsilon_i\), and the nonnegative \(\epsilon_i\) together with the sizes of unmatched output types sum to \(q\).
Every edge from \(i\) to matched \(j\) satisfies \(N_i\le N_j+q\).

Sort the types by \(N_i\), separating consecutive classes wherever the gap exceeds \(q\).
The range in any class is at most \(kq\).
Call a class large when its minimum exceeds \(8D^2d\).
Group all remaining types, including unmatched output types, together as small.
There are at most \(k(8D^2d+kq)=O_k(d)\) small input positions.

Select the edges of \(X\) lying in perfect matchings as in the square case.
Give them positive weights summing to one at each vertex, each weight at least \(1/(2D)\).
For \(T\) first give every occurrence weight \(1/(2D)\), then make up the remainder on one diagonal occurrence per index, using selfadjointness for equality of row and column sums.
For \(B\) put these weights on the joining edges and weight one on the isolated forced pairs.
Within each tree use the average of the matching choices described above, choosing its rooting occurrence with probabilities given by these same weights.
The internal weights then give the required sums, since each root is matched externally at exactly the corresponding occurrence in that choice.
Every internal incidence can be selected by some rooting occurrence and hence has the required lower bound.

For a cut just below any large class, take the input positions \(I\) and matched output positions \(J\) of all types above the cut.
We have \(0\le |J|-|I|\le q\).
No window edge goes from \(I\) outside \(J\), by the gap inequality and the size bound \(q\) on unmatched types.
Thus the total selected weight of \(X\) crossing this way is at most \(e\).
The selected weight in the other direction is at most \(q+e\), since the columns in \(I\) have weight one and the rows in \(J\) have weight at most one with the padding.
Summing over at most \(k\) cuts gives
\[
           \#\{\text{selected edges between classes}\}=O_k(e).      \tag{12}
\]
Here we regard all the small types as one class.

### Recognizing a large coefficient within a large class

For \(X=T\), a column in a large class with a coefficient counted by \(h(T)\) must meet an edit.
Otherwise the window has that coefficient in modulus and at least \(N_i-e\) columns of \(T\) at the same type \(i\) carry such a coefficient by (2).
This contradicts (8).
There are therefore \(O_k(e)\) such columns in large classes.

For \(X=B\), assign each recovered input of \(T\) to any branching column of its input tree in \(Q\), and each recovered output to any branching row of its output tree.
We show that only \(O_k(e)\) inputs assigned to large classes have a coefficient counted by \(h(T)\).
We work within one large class at a time.
Keep only these types on the input and matched output sides of the incidence graph of \(Y\), with just the edges internal to this class.
Each retained occurrence at an input type appears at every column of that type in the window.
The input degree in this graph of types is at most \(D\), since \(N_i>e\) ensures that some column of the type is unchanged.
For each retained occurrence from \(i\) to \(j\), at most \(N_j+\epsilon_j-N_i\le(k+1)q\) of the output positions at \(j\) miss a preimage.
There are at most \(kD\) retained occurrences.
Mark all these missed output positions, all endpoints of edits, the endpoints of the selected edges crossing classes in (12), and the padded rows.
There are \(O_k(e)\) marks altogether.
The graph of \(X_0\) has degree at most \(D\), so for any fixed radius depending only on \(k,D\), at most \(O_k(e)\) positions are within that radius of marks.

At unmarked positions in this class the internal incidences of \(X_0\) map bijectively to the incidences in the graph of types.
Trim the graph of types by deleting the singleton rows and their neighboring columns, simultaneously as for \(Q\).
Away from marks this gives local incidence bijections also for \(Q\).
Indeed, all selected edges remain internal at an unmarked vertex.
The only edge of \(B\) that could have disappeared by restriction to the class is an edge from a last sum variable to its defining root addition row.
Such a loss can lower that row's degree from three to two and creates no singleton row.
The actual singleton rows and their paired columns stay together at unmarked positions.
Thus at a position more than three steps from marks the test for deletion and for retention of each incident edge agrees upstairs and downstairs, since it only needs the degrees of the rows adjacent to the columns under test.
The labels on the retained edges agree by (2) up to the changes of coordinates.

There are at most \(2k\) vertices in this trimmed graph of types.
A maximal path in \(Q\) from a branching vertex through degree-two vertices reaches the next branching vertex in at most \(2k+1\) steps wherever the local bijections hold for this many steps.
Otherwise its projection would enter a cycle consisting of degree-two vertices from a branching vertex without immediately reversing an edge.
This is impossible, since every edge at a vertex of such a cycle belongs to the cycle, including for a pair of parallel edges.
Each tree of \(Q\) has at most \(D\) branching vertices, by counting leaves after the pendant edges are adjoined.
Hence the route from the chosen input branch to the chosen output branch through any specified joining edge consists of at most \(2D+1\) maximal paths.
If the starting branch is farther than
\[
                        a_*=(2D+1)(2k+2)+5
\]
from marks, successive application of the path bound shows that the whole route stays in the class and has length at most \(a_*-5\).
Indeed any selected edge leaving the class would meet a mark.

Suppose this starting branch represents an input with a coefficient counted by \(h(T)\).
There are then more than \(w\) distinct routes from it to a common output branch with the same signed product in the odd path formula above.
This follows by rerooting the two trees at the chosen branches, which changes coordinates uniformly for the given pair of endpoints.
Project these routes to the trimmed graph of types.
They remain distinct by uniqueness of lifting at the start.
Their signed products downstairs agree, since the changes of coordinates and the representatives in (2) telescope to common endpoint factors, and the coefficient groups embed.

Now start at any other column of the same type farther than \(a_*\) from marks.
It is a branching column of \(Q\) by the trimming test.
All the projected paths lift from it by the local bijections.
They end at the same vertex since the downstairs products carry the new starting coset to the same coset at the same output type.
Their signed products again agree by telescoping.
The paths are distinct, without immediate reversal, with the same pattern of maximal paths between like sides, one between unlike sides and the rest between like sides.
Thus they use distinct joining edges, since within either tree the route without immediate reversal between given endpoints is unique.
There can be no cancellation with other occurrences at this label, since the terms of \(T\) were expanded after collection and rerooting changes only coordinates.
Consequently every such starting column represents an input with a counted coefficient.
There are at most \(D h(T)\le4D^2d\) such branching columns in all by (8).
This contradicts the lower bound \(N_i-O_k(e)>4D^2d\) for the number of these columns of the given type.
Hence all the assigned branching columns in question are within \(a_*\) of marks, proving the claimed \(O_k(e)\) bound.

### Deleting gates outside the small classes

Color the input and output positions of \(T\) small or large according to their classes, using their assigned vertices when \(X=B\).
Only \(O_k(d)\) input positions are small.
At most \(O_k(e)\) occurrences of \(T\) join different colors.
For \(T\) this is (12), and for \(B\) each such route uses a selected edge crossing classes, while each selected edge is used by at most \(D\) routes, one per occurrence at its tree.
For any index \(i\) of \(A\), the two input and two output positions above \(i\) are connected within their block by diagonals and an edge between the layers by (9).
Thus their colors agree except at \(O_k(e)\) indices.
Color \(i\) according to its first input layer.
Only \(O_k(e)\) terminals are large by (8) and the preceding estimate for columns with a counted coefficient.
Only \(O_k(e)\) occurrences of \(A\) join different colors, since each wire gives a nonzero block of \(T\), and the exceptional indices have bounded degree in \(A\).

Keep all original inputs and only the small gates in the signed circuit.
Replace every use of a deleted gate by zero, including any uses at terminal outputs.
After augmenting to scalars the new output map differs from the original by rank \(O_k(e)\).
Indeed a deleted gate feeding a retained gate or a small terminal gives an occurrence between colors, and there are only \(O_k(e)\) large terminals.
The difference factors through the vector of the original values on these lost wires, since supplying them as external inputs to the retained circuit would give exactly the original outputs.
There are only \(O_k(d)\) gates left.

Restrict both scalar maps to the pivot minor used for (6).
The original is positive diagonal, say \(\Lambda\) of size \(p\le d\), with
\[
         \log\det\Lambda\ge c RMP,\qquad
         \log\|\Lambda\|\le C P^{0.9} .
\]
The upper bound follows from the table product estimate preceding (6) and the polynomial bound on \(D_0\) in C1222.
Write \(L_0\) for the corresponding retained map.
Let the columns of \(V_0\) be a real basis of the kernel of \(L_0-\Lambda\), of dimension at least \(p-C_ke\).
Choose a row set \(I_0\) maximizing the absolute determinant \(b_0>0\) of a square submatrix of \(V_0\) using all its columns, with the empty determinant equal to one.
Start the retained circuit with the rows of \(V_0\) on the pivot inputs and zeros on all others.
The initial absolute minors of this order are at most \(b_0\).
As before each gate at most doubles their maximum.
But the output is \(L_0V_0=\Lambda V_0\), so
\[
          b_0\det\Lambda\,\|\Lambda\|^{-C_ke}
          \le b_0\prod_{i\in I_0}\Lambda_{ii}
          \le b_0\,2^{O_k(d)} .
\]
This is impossible by (6), since \(d=o(RMP)\) and \(eP^{0.9}=o(RMP)\).
This proves the coefficient bound of part 3.

### Rank errors with arbitrary integer coefficients

For (5) or part 3 let \(E\) denote the difference of the two matrices.
Each row and column has at most \(D+L\) nonzero position and label pairs.
Normalize each nonzero column to have sum of squared absolute coefficients one, giving \(E'\) of the same regular rank by invertible scalar column scaling.
The number \(b_1\) of nonzero columns equals the summed trace of \((E')^*E'\).
Also \(\|E'\|^2\le D+L\).
Indeed in each output row apply Cauchy–Schwarz to the sum of at most \(D+L\) translated input vectors times their coefficients, then sum the squared norm bounds over rows and use the normalization at each column.
Bounding the trace by the norm times the support trace gives
\[
                       b_1\le (D+L)\operatorname{rk}(E).
\]

In \(Y\) truncate each coefficient of modulus greater than \(D\) to modulus \(D\) with the same sign.
This keeps the support, the type matching when required, the window sets and the changes of coordinates.
By (2) it simply truncates the lifted coefficients, so every unchanged column still agrees.
The new coefficient error is at most
\[
                 (D+DL)b_1\le C(1+L)^2\operatorname{rk}(E).
\]
Thus (4) proves (5), and the coefficient bound of part 3 applies to the truncated window since only the type matching is needed.
Finally the \(q\) rows discarded from a window contribute rank at most \(q\) when compared to the padding, by subadditivity of regular rank.
This proves the remaining assertions.

## Current assessment

[Selected decision](#decision-reviewed-coset-realization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:38 |
| status | open |
| reason | The proposed obstruction requires checking the recovery of coefficients from the unmarked pencil, stability under edits, the matching arguments and the gate lower bound after removing wires across a cut. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Circuit choices and sizes, changes of coordinates, square windows, full restrictions and both error estimates including windows with extra rows under the stated matching condition. |
| argument | [Argument](#argument) | Prime count per table, minor, determinant and coefficient bounds, components, stability of both forest operations, matching edges, recovery after trimming, weighted cuts, local recovery, gate deletion and rank errors. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Table capacities, prime count and sizes, main and extra widths, repeated copies and the diagonal pivots used in (6) and the augmented minor bounds. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Equations (5)–(11), the doubled pivots, series system, signed gates, norm and spectral bounds, embedding and balanced words for the chosen pencils. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The triangle group, infinite orders, matrix and annihilated column, identity augmentation, positivity, reducing summand and formula (4) at size two used in (7)–(9). |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Occurrence leaves, fresh letter steps, binary additions and terminal equations in the sparse realization. |
| dependency | [C607](Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) | The proof of Hall's criterion in the paragraph on distinct grid marks, applied to the support of an injective matrix. |
| support | [C134](Yin_C_A0134_v1.md#finite-coset-matrices) | Coset-coordinate convention and term formula (2), checked here without any coamenability assumption. |
| support | [C1114](Yin_C_A1114_v1.md#an-injective-template) | The addressing construction motivating the search for a coset realization. |
| support | [C791](Yin_C_A0791_v1.md#the-cost-of-adding-a-row) | Earlier cost bound for computing a submatrix by adding rows. The minor estimate here is proved directly. |

### Decision reviewed-coset-realization

| Field | Value |
| --- | --- |
| date | 2026-12-23T13:53 |
| status | proved |
| reason | I accept the proof after R1373. The lower bounds concern the specified monomial changes and window hypotheses. Arbitrary changes of basis and representations on invariant subspaces remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Circuit choices and sizes, changes of coordinates, square windows, full restrictions and both error estimates including windows with extra rows under the stated matching condition. |
| argument | [Argument](#argument) | Prime count per table, minor, determinant and coefficient bounds, components, stability of both forest operations, matching edges, recovery after trimming, weighted cuts, local recovery, gate deletion and rank errors. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Table capacities, prime count and sizes, main and extra widths, repeated copies and the diagonal pivots used in (6) and the augmented minor bounds. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Equations (5)–(11), the doubled pivots, series system, signed gates, norm and spectral bounds, embedding and balanced words for the chosen pencils. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | The triangle group, infinite orders, matrix and annihilated column, identity augmentation, positivity, reducing summand and formula (4) at size two used in (7)–(9). |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Occurrence leaves, fresh letter steps, binary additions and terminal equations in the sparse realization. |
| dependency | [C607](Yin_C_A0607_v1.md#decision-reviewed-three-dimensional-lines) | The proof of Hall's criterion in the paragraph on distinct grid marks, applied to the support of an injective matrix. |
| support | [C134](Yin_C_A0134_v1.md#finite-coset-matrices) | Coset-coordinate convention and term formula (2), checked here without any coamenability assumption. |
| support | [C1114](Yin_C_A1114_v1.md#an-injective-template) | The addressing construction motivating the search for a coset realization. |
| support | [C791](Yin_C_A0791_v1.md#the-cost-of-adding-a-row) | Earlier cost bound for computing a submatrix by adding rows. The minor estimate here is proved directly. |
| support | [MV73](../literature/pdf/MV73.pdf#page=3) | Montgomery and Vaughan, Theorem 2, (1.12), p. 121, for the number of primes in an interval with positive left endpoint and length greater than one. The argument here includes its own weaker estimate. |
| support | [Lok08](../literature/pdf/Lok08--toronto.pdf#page=57) | Lokam, §3.3, Theorem 3.17(1), pp. 54–55, for the determinant method with two inputs per gate at full order and coefficient bound one. The minor estimate is proved locally. |
| support | [Lok08, p. 55](../literature/pdf/Lok08--toronto.pdf#page=58) | In the displayed expansion the second and third determinants are conjugates. The suggested factorization of the mixed determinant by \(u^*w\) need not hold. For \(P=(e_1,e_1+e_2)\) and \(Q=(e_2,e_1+e_2)\) the first columns are orthogonal but \(\det(P^*Q)=-1\). The required upper bound follows by Cauchy–Schwarz on the exterior powers. This observation concerns that passage only and the present argument does not use it. |
| support | [Jan06](../literature/pdf/Jan06--buffalo.pdf#page=20) | Jansen, §2.1.3, Theorem 2.1.1, p. 10, attributes the determinant bound to Morgenstern and counts wires. Each binary gate here has at most two incoming wires. |
| review | [R1373](../audits/reviews/Yin_R_A1373_v1.md#finding) | Independent inspection of the construction, prime and minor estimates, both kinds of coset restrictions and the two error bounds, including the matching hypothesis for extra rows. |
