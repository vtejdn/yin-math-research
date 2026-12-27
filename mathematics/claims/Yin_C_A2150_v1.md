---
author: Yin
---

# Squares of three-step nilpotent matrices with at most four edges per component

Every finite integral group-ring matrix can be encoded in the **square** of a matrix \(N\) with \(N^3=0\).
The entries of \(N\) are zero or single group elements with positive unit coefficient.
Every component of its finite bipartite graph is a path of at most four edges, allowing isolated vertices.
The only possible positive singular values of \(N\) are \(1,\sqrt2,\sqrt3\).
Its own relative inverse always has group-ring entries.
Yet \(\mathcal P(N^2)\) can equal \(-\infty\), and the torsion-free questions about integrality, deletion and lower bounds survive with the qualifications below.

I obtained the construction for Yin on 27 December 2026 UTC on [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For comparison see the [nilpotent part left by C2038](Yin_C_A2038_v1.md#the-stable-image) and the [encoding by cubic covers in C1483](Yin_C_A1483_v1.md#statement).
This construction keeps the original group and the exact logarithm on injective inputs.

## Statement

### The two maps

Use any discrete group \(G\), left convolution, regular traces summed on matrix diagonals, rank of the closed image, and \(\mathcal P\) for the integral of the logarithm on positive singular values only.
Let \(D_G\) be the actual division closure of \(\mathbb CG\) in the affiliated algebra.
Take a \(k\)-square matrix \(T\) over \(\mathbb ZG\), \(k\ge1\).
Use the signed circuit convention of [C482](Yin_C_A0482_v1.md#statement), allowing a zero value, arbitrary reuse of any value and repetition in the final outputs.
Write \(s\) for the gate count of any such circuit for \(T\).

There is a matrix of size \(O(k+s)\) over the same group,
\[
              N=\begin{pmatrix}0&V&0\\0&0&U\\0&0&0\end{pmatrix},
               \qquad U:m\to h,\qquad V:h\to m,\qquad m\ge k .       \tag{1}
\]
Every nonzero entry is a single group element.
The finite bipartite graph has one vertex per row and per column and one edge per nonzero entry.
Its components are paths of at most four edges, including isolated vertices.
Up to independent row and column permutations and multiplication of individual rows and columns by group elements, \(U\) is a direct sum of
\[
               [1],\qquad \binom{1}{1},\qquad
                   \begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}.        \tag{2}
\]
For \(V\) use the transposes of these blocks and allow additional zero columns.
In particular \(U\) is bounded below, \(V\) is onto, and \(N^*N\) has spectrum in \(\{0,1,2,3\}\).

Let \(W\) be the polar partial isometry of \(N\), so \(N=W|N|\).
Both \(W\) and \(N^\dagger\) have complex group-ring entries, \(W^3=N^3=0\), and
\[
 \begin{split}
      N^2_{13}&=V U=L(T\oplus I_{m-k}) R,\\
      (W^2)_{13}&=(VV^*)^{-1/2}\,V U\,(U^*U)^{-1/2} .                \tag{3}
 \end{split}
\]
All other blocks of the squares vanish.
Here \(L,R\) are products of elementary shears, permutations and signs over \(\mathbb ZG\).
Their norms and inverse norms are bounded in terms of \(k+s\) alone.

In particular
\[
                  \operatorname{rk} N^2=\operatorname{rk} W^2
                                    =m-k+\operatorname{rk} T .
\]
The three kernel projections for \(T,N^2,W^2\) have entries in \(D_G\) together or fail this together.
The three logarithms are finite together.
When finite their pairwise differences are bounded in terms of \(k+s\) alone.
When \(T\) is injective we have exactly
\[
          \mathcal P(N^2)=\mathcal P(T),\qquad
          \mathcal P(W^2)=\mathcal P(T)-\mathcal P(U)-\mathcal P(V) .
                                                                    \tag{4}
\]
Here \(\mathcal P(U),\mathcal P(V)\) are nonnegative and at most \(m\log\sqrt3\).
The equalities hold also at \(-\infty\).

For complex group-ring inputs allow the labels of \(N\) to be unit complex numbers times group elements.
The assertions about the graph, block shapes up to these unitary changes, ranks, rationality and individual finiteness hold unchanged.
In the first formula of (3) allow an overall positive rescaling of \(T\), and use complex group-ring operations.
The quantitative circuit assertions and (4) above concern the integral case.

### Consequences

* On each group the complex integer-rank assertion for all matrices is equivalent to integrality of \(\operatorname{rk}N^2\) just on the constructed family with unitary labels.
  On each finitely generated torsion-free group complete deletion in A0003 is equivalent to rationality of the kernel projection just for these squares, with the same unitary labels.
  One may use \(W^2\) in either test.
* Across the entire torsion-free class, integral ranks of \(N^2\) even with **only positive unit group terms** in \(N\) are equivalent to both universal assertions.
* The individual and complexity-controlled lower-bound questions in A0006 reduce separately to \(N^2\) with positive unit group terms in \(N\).
  This works on every fixed group and uniformly over any class of groups.
  Bounds in terms of the size of \(N\) alone suffice, and one can also test the polar squares with this budget.
* Over some finitely generated group one such \(N\) has \(\mathcal P(N^2)=\mathcal P(W^2)=-\infty\).
  Over finitely presented torsion-free groups one can make both logarithms finite and negative with absolute value growing faster than the size of \(N\) times any fixed power of its logarithm.
  Under failure of A0001 the first example with divergent logarithms can also be taken on a finitely generated torsion-free group.
  The unconditional growing examples leave the bounded-size and individual torsion-free questions open.

## Argument

### Making every use local

Treat each occurrence in a gate or final output as a separate use.
First ensure every gate has one or two terms by replacing a zero gate by the difference of the first input with itself.
We include zero outputs this way as well.
Next arrange that each input or gate value has at most two uses.
For \(l>2\) uses insert a binary tree of copying gates with \(l\) leaves and route each use to a distinct leaf.
Copying uses just the identity term.
This costs \(O(k+s)\) gates overall, since the total original uses are at most \(2s+k\) after the replacement with two terms.
All replacements preserve an acyclic order.
If separate zero outputs required new gates, use the same estimate with \(s+k\) in place of \(s\).

Give each quantity one variable for its first use, keeping this variable even if it is unused.
When there are two uses give the quantity one more variable constrained to be **minus** the first.
Only one of the two uses is assigned to each variable.
We want each defining equation in the form
\[
                       z+\sum_{j=1}^l g_j x_j=0
                      \qquad(l=1,2),                               \tag{5}
\]
where \(z\) is a first variable and \(g_j\in G\).
For a final test omit \(z\) and require the sum to vanish.
This tests that the designated output is zero.
If the sign of a variable assigned to a use is wrong in writing (5), introduce a fresh quantity \(w\) for that use with equation \(w+x=0\).
Use \(w\) in place of the assigned variable \(x\).
These new quantities have only one use.
The available group label is unchanged.
There are still only \(O(k+s)\) variables and every summand to the right of \(z\) in (5), or in a terminal test, now consumes a separate variable slot.
Constraints defining second variables are kept separately.

### The middle coordinates

Use all \(m\) variables as input coordinates of \(U\).
Include one output of \(U\) per variable equal to that variable.
Include one more output per equation (5) or terminal test, equal just to its sum of one or two terms.
Every variable is used in at most one such sum, with distinct slots for repeated uses of one original quantity.
Consequently these are exactly the blocks in (2), after removing labels at the variable columns and their identity rows.

Use \(V\) for the remaining additions.
For each defined first variable add its identity row to its defining sum.
For each second variable add its identity row to that of the corresponding first variable.
For each terminal sum take that row alone.
Thus a defined quantity with two uses gives the two adjacent sums on a three-element list consisting of its defining sum, first variable and second variable.
A defined quantity with at most one use gives just the first adjacent sum.
An original input with two uses gives a sum on its pair of variables.
Remaining input rows unused by \(V\) give zero columns, and the terminal rows give the singleton identities.
This proves the asserted shapes of \(V\).
There are \(m-k\) defining or second variable equations and \(k\) terminal tests, giving the square product \(VU\).
As row and column coordinates of \(N\) are disjoint in its bipartite graph, the two block graphs remain separate.

Every auxiliary equation has an identity pivot on its variable and involves just earlier quantities.
Order the extra variables in this order, placing the defining equations first.
The auxiliary square block is unit triangular.
Eliminating these entries leaves \(T\) on the original variables because substitution evaluates the circuit, with terminal tests giving its outputs.
This proves the first equality of (3) by elementary block operations, including the recovery of arbitrary right sides.
The row and column changes and their inverses are uniformly bounded at fixed \(m\).
For instance the blocks before elimination have operator norms at most four by (2), and the inverse of the unit triangular part is bounded by the sum of its finite nilpotent series with at most \(m\) terms and base norm at most five.
The construction applies also to a one-by-one zero input.

For complex entries, first multiply \(T\) by a positive constant so that every scalar coefficient has modulus at most two.
Each nonzero coefficient is a sum of two unit phases, by taking opposite angular displacements from its direction.
Use a circuit adding such translated inputs, allowing these phases in each term.
In (5) phases are part of the group labels.
All identities through the elimination remain valid, with the rescaled matrix recovered at the end.

### Singular values and projections

The Gram matrices for the blocks in (2) are \(1\), \(2\) and a two-by-two matrix with diagonal two and off-diagonal one.
This gives the spectrum assertion, and the analogous output Gram assertion for \(V\).
Functions of these Gram matrices are polynomials on the indicated finite spectra.
This gives the claimed relative inverse and polar entries over the group ring and the second formula of (3).
The polar factors have the same positions of the two rectangular blocks, so their product is as stated.
Each of \(N,W\) has cube zero.

The only active block of either square has the same rank as \(T\oplus I_{m-k}\).
Rationality of the kernel projection is preserved in both directions by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), since the extra zero blocks add identity projections and all changes are invertible rational matrices.
For singular laws, multiplication on either side by a bounded invertible changes each positive singular quantile by factors between the reciprocal inverse norm and the norm of the multiplier.
Indeed compare the Gram forms on the unchanged side and use polar decomposition to exchange the sides.
The dimensions of low subspaces are ordered by injectively projecting the smaller into the larger one for the two ordered forms, and the zero masses agree.
This proves the comparison used also in [C1483](Yin_C_A1483_v1.md#matrix-comparison).
The extra identity singular values cost zero logarithm and the added zero coordinates are omitted.
Thus finiteness transfers in both directions, with total error in any finite logarithm bounded by \(m\) times the sum of the logarithms of the maximum of one, norm and inverse norm for each change of coordinates.
In the integral case this is bounded at fixed \(k+s\).

For an injective \(T\), use [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) on the active square blocks.
The triangular shears have logarithm zero, as do the permutations and signs.
The extra factors in the polar product subtract exactly the two stated logarithms by spectral calculus.
This proves (4).

### Returning to the original questions

Rectangular tests can first be padded to square shape, changing no positive singular law, and adding only identity blocks to the kernel projection when there are extra columns.
Thus (3) proves the fixed-group rank equivalence.
For deletion use the [criterion of C131](Yin_C_A0131_v1.md#which-rationality-is-detected).
If the division closure is star-regular, add columns successively to compute image projections.
Given the current projection \(P\) and new column \(v\), put \(u=(I-P)v\).
The new projection is \(P+u(u^*u)^\dagger u^*\) since the two ranges are orthogonal and their closed sum is the enlarged closed image.
This uses only scalar relative inverses.
Take the complement for the image of the adjoint to obtain the original kernel projection.
Conversely rational kernel projections of all group-ring matrices give the scalar criterion in \(D_G\) by taking a group-ring Schur realization with an invertible auxiliary pivot and applying C1985 to the elimination.
For the universal assertions use [C96, part 2](Yin_C_A0096_v1.md#statement) for passage to integral coefficients across direct powers and [C2090 (1)](Yin_C_A2090_v1.md#statement) for universal deletion.

At size \(k\) and absolute coefficient sum \(r\), an integral circuit of size at most \(2r+k\) suffices by adding the individual signed terms and allowing zero gates.
Conversely each \(N\) as in (1) at size \(n\) gives \(N^2\) of absolute coefficient sum at most \(4n\), since each row has at most four paths of length two.
Thus the uniform lower-bound assertions transfer using the finite comparison following (3), taking maxima of bounds over all smaller integer budgets when necessary.
For the polar squares the changes in the active blocks have singular values between \(1/\sqrt3\) and one.
Thus their logarithmic costs at size \(n\) are at most \(n\log 3\) in all cases of finite logarithms, and divergence transfers.
The reduction for individual finiteness uses no size comparison.

Finally take the [injective integral example in C1108](Yin_C_A1108_v1.md#statement) and use (4), including its conditional torsion-free case.
For the finite examples in C1108 (1), with parameter \(P\) and its polynomially bounded \(n\), the size in (1) here is \(O(n P^{1-10^{-9}})\), whereas each negative logarithm has size at least \(c nP\).
The ratio to the new size is at least a constant times \(P^{10^{-9}}\), which dominates every fixed power of the logarithm of the new size.
One can also arrange that the new sizes tend to infinity.
If needed, take direct sums with copies of a fixed example of (1) having \(U=V=[1]\), adding at least \(\lceil P^{1-10^{-9}}\rceil\) total coordinates and at most that number plus three.
These copies cost zero logarithm for both squares and preserve the stated bounds.

## Current assessment

[Selected decision](#decision-reviewed-nilpotent-squares)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:09 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three-level nilpotent with paths of at most four edges and uniformly gapped singular spectrum, its polar part, exact representation after stabilization, individual and uniform reductions and negative examples with all conditions. |
| argument | [Argument](#argument) | Construction from signed additions, two copies per variable, the two middle operators, elementary equivalence, polar multiplication, comparison on the positive spectrum and transfer of all three questions. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The signed circuit convention with fan-out and repeated or zero outputs. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of the ordinary determinant and vanishing for elementary triangular operations. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rationality of the kernel projection under invertible rational changes of coordinates. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with regular closure and closure under kernel projections for rational scalar inputs. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Universal equivalence of the integral and complex versions of strong Atiyah, allowing a direct power. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence with complete deletion. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Injective integral Gram matrix of divergent logarithm in a finitely generated group and the sequence with power losses over torsion-free groups. |
| support | [C1483](Yin_C_A1483_v1.md#statement) | Earlier encoding by cubic covers. |
| support | [C2038](Yin_C_A2038_v1.md#the-stable-image) | The nilpotent part left by the sparse power decomposition. |

### Decision reviewed-nilpotent-squares

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:15 |
| status | proved |
| reason | I accept the encoding by squares of matrices with cube zero and at most four edges per component. Together with C2149 this gives the change between three and four edges, including the unconditional divergence on the unrestricted class and the distinction from the torsion-free question. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three-level nilpotent with paths of at most four edges and uniformly gapped singular spectrum, its polar part, exact representation after stabilization, individual and uniform reductions and negative examples with all conditions. |
| argument | [Argument](#argument) | Construction from signed additions, two copies per variable, the two middle operators, elementary equivalence, polar multiplication, comparison on the positive spectrum and transfer of all three questions. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The signed circuit convention with fan-out and repeated or zero outputs. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity of the ordinary determinant and vanishing for elementary triangular operations. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rationality of the kernel projection under invertible rational changes of coordinates. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with regular closure and closure under kernel projections for rational scalar inputs. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Universal equivalence of the integral and complex versions of strong Atiyah, allowing a direct power. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal equivalence with complete deletion. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Injective integral Gram matrix of divergent logarithm in a finitely generated group and the sequence with power losses over torsion-free groups. |
| support | [C1483](Yin_C_A1483_v1.md#statement) | Earlier encoding by cubic covers. |
| support | [C2038](Yin_C_A2038_v1.md#the-stable-image) | The nilpotent part left by the sparse power decomposition. |
| review | [R2119](../audits/reviews/Yin_R_A2119_v1.md#finding) | Independent check of both layers, the circuit count, polar and rational operations, all scope transfers and the examples. |
