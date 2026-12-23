---
author: Yin
---
# Lower bounds from ordered cosets and affiliated coefficients

A right action on ordered cosets can reduce a logarithmic lower bound to the stabilizer, even when the stabilizer is not normal.
For a matrix the retained part must have the same rank for the bound to pass to the logarithm with zero omitted.
For a nonzero scalar, full rank of one extreme coefficient suffices.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It extends the [comparison and matching of C1418](Yin_C_A1418_v1.md#statement).
For a normal subgroup the injectivity assertion for a finite sum with bounded coefficients is already within [Linnell's scalar result as inspected in C4 v3](Yin_C_A0004_v3.md#ordered-quotient-source), after reversing the order.
The proof here gives a logarithmic comparison and works directly with matrices.

## Statement

For a discrete group \(G\) use \(M_G=\mathcal N(G)\), \(U_G\) its affiliated algebra, and the sum \(\mathrm t\) of regular traces on matrix diagonals.
Use left convolution and the [logarithmic ring](Yin_C_A0513_v1.md#statement) \(\mathscr L_G=\{a\in U_G:\tau_G\log^+|a|<\infty\}\).
For a finite rectangular matrix over it put
\[
        \Phi_A(t)=\mathrm t\log(I+tA^*A),\qquad
        \mathcal P_G(A)=\int_{(0,\infty)}\log s\,d\mu_{|A|}(s).
\]
Here \(t>0\), the first quantity is finite and the second can be \(-\infty\).
For a square matrix \(\ell_G\) denotes the ordinary logarithm, counting any kernel of positive dimension as \(-\infty\).

### Keeping terms over a subgroup

Let \(K\le G\) and suppose that the right cosets \(K\backslash G\) have a total order preserved by the right action.
Give a finite bipartite graph of row and column types an element \(g_e\in G\) on each edge \(e=(i,j)\), allowing parallel edges.
Write
\[
                           A_{ij}=\sum_{e=(i,j)} a_e g_e .
\]
Use either of the following settings.

1. The \(a_e\) are complex numbers.
2. The subgroup \(K\) is normal and \(a_e\in U_K\).

Let \(r>0\) be the maximum matching size and choose any \(r\) rows and \(r\) columns with a perfect matching.
One can select a subset \(D\) of the edges there, still with a perfect matching, and elements \(p_i,h_j\in G\) with \(p_i g_e h_j\in K\) for \(e=(i,j)\in D\).
Write
\[
                 B_{ij}=\sum_{e=(i,j)\in D}p_i a_e g_e h_j
\]
on the chosen types.
Then \(B\) is over \(U_K\), and for all coefficients with these same choices
\[
                       \operatorname{rk}_K B\ \le\
                 \operatorname{rk}_G A\ \le\ r .                         \tag{1}
\]
For \(a_e\in\mathscr L_K\), including arbitrary complex coefficients,
\[
                     \Phi_A(t)\ \ge\ \Phi_B(t)\qquad(t>0).                \tag{2}
\]
In particular at equality of the two ranks,
\[
                          \mathcal P_G(A)\ge\mathcal P_K(B).             \tag{3}
\]
For integral group-ring matrices in the first setting the size and total absolute coefficient sum do not increase if one starts with collected terms.

For a **scalar** one can use any largest coset \(K g_0\) among the listed labels in the given order and take
\[
              B=\sum_{K g_e=K g_0} a_e g_e g_0^{-1}
\]
even with \(a_e\in U_K\) and **without normality**.
Thus a unit \(B\) of \(\mathscr L_K\) gives a unit \(A\) of \(\mathscr L_G\) with \(\ell_G(A)\ge\ell_K(B)\) when the coefficients belong to \(\mathscr L_K\).

More generally for \(A\) a scalar in \(L^2(M_G)\), identify it with its Fourier vector in \(\ell^2(G)\).
If its nonempty coset support has a largest member \(K g_0\), restrict to that coset and translate by \(g_0^{-1}\) on the right to obtain \(B\in L^2(M_K)\).
Then the rank comparison, (2) and the equal-rank consequence (3) still hold.

### Reduction to subgroups without ordered images

For complex coefficients on a group of any kind one can instead select \(D,p_i,h_j\) with the following property.
The connected components of the retained graph on the chosen square are square, each with a perfect matching.
After the translations, the labels in each component generate a finitely generated subgroup \(H\le G\) admitting no nontrivial homomorphism to a right-orderable group.
One obtains (1)–(3) with \(B\) the resulting block matrix and with ranks, regularized logarithms and omitted-zero logarithms on its side summed over the blocks using their own subgroups.
The selection again works for all scalar coefficients.

In particular, for a family closed under subgroups, consider nonzero integral **scalars**.
To prove full rank together with individual logarithmic finiteness, a lower bound at each coefficient sum bound, or a nonnegative logarithm, it suffices to do so on those finitely generated subgroups without nontrivial right-orderable images.
For a matrix a retained block can be singular even when the original matrix is injective.
This limits the reduction to (2) in the absence of rank equality.

## Argument

### Regularized logarithms of affiliated matrices

We use the [logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), including the matrix convention there.
Adjoints have the same \(\Phi\) by polar decomposition.
For positive \(X,Y\) over that ring with bounded inverses, \(X\le Y\) implies \(\ell(X)\le\ell(Y)\).
Indeed \(Y^{-1/2}XY^{-1/2}\le I\) in the affiliated algebra, so its logarithm integrates to a nonpositive number.
The square roots and inverse square roots here are in the logarithmic ring by functional calculus.
Positive inequalities used below hold in the affiliated algebra, where congruence preserves positivity by factoring a positive difference as a square.

For positive \(H,J\) over the logarithmic ring one has
\[
           \ell(I+H+J)\le \ell(I+H)+\ell(I+J).
\]
Factor out \((I+H)^{1/2}\) on both sides of the middle factor, and use polar decomposition to replace
\((I+H)^{-1/2}J(I+H)^{-1/2}\) there by \(J^{1/2}(I+H)^{-1}J^{1/2}\le J\) under the trace of \(\log(I+\cdot)\).
Consequently for \(X,Y\) in matrix \(L^2\) of the same size, with \(n\) columns, and \(\delta>0\),
\[
 \Phi_X(t)
 \le \Phi_Y\big((1+\delta)t\big)+\Phi_{X-Y}\big((1+1/\delta)t\big)
 \le \Phi_Y(t)+ n\log(1+\delta)+(1+1/\delta)t\|X-Y\|_2^2 .
\]
Indeed expand the square using \(X=Y+(X-Y)\), bounding the cross terms by \(\delta Y^*Y+\delta^{-1}(X-Y)^*(X-Y)\).
Interchanging \(X,Y\) shows continuity in \(L^2\), with no uniform operator norm requirement.

For \(0<E\le I\) a square unit of the logarithmic ring acting on the rows, monotonicity on the two Grams gives
\[
                  \Phi_X(t)+2\ell(E)
                   \ \le\ \Phi_{EX}(t)\ \le\ \Phi_X(t).                \tag{4}
\]
Indeed \(E(I+tXX^*)E\le I+tEXX^*E\), and the reverse comparison on the column side uses \(X^*E^2X\le X^*X\).
The matrix on the left in the row comparison may have unbounded inverse.
Monotonicity there still follows from the same contraction argument since only the larger matrix needs bounded inverse.
This proof works for arbitrary entries of \(X\) in the logarithmic ring.

Finally \(\Phi_X(t)/\log t\) converges to the rank as \(t\to\infty\), by domination for \(t\ge2\) by \(1+\log(1+s^2)/\log 2\) at singular value \(s\).
At equal ranks subtract that common rank times \(\log t\) in (2) and use decreasing convergence on the positive squared singular spectrum, with integrable upper bound at \(t=1\).
This gives (3) even when one side is \(-\infty\).

### Levels and ordered cosets

Use the [equal-level deletion rule of C1418, (3)](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
Its comparison holds also for rectangular group-ring matrices by its proof with the identity on the column types.
Any totally ordered set of levels suffices, provided comparisons of the row and column sites are invariant under simultaneous right translation and each nonzero displacement takes a column to a row of level at most its own.
Indeed for finite supports we can restrict to the countable subgroup generated by the displacements and embed the countably many levels there in the line by assigning rationals successively between the finitely many previous bounds.
The regular traces are unchanged by this restriction, as the right cosets give copies.
Retaining just equality in the comparison gives a matrix of no greater \(\Phi\).

For a matrix with \(L^2\) entries the same holds if the Fourier supports satisfy the comparisons.
Take finite partial sums and use the continuity just proved, since deleting the prescribed Fourier coordinates also gives convergence in \(L^2\).
In particular, for the scalar \(L^2\) assertion take level \(K u\) at row site \(u\) and \(K g_0 u\) at column site \(u\).
The retained part is \(B g_0\).
Right translation of the matrix by a group unit does not change \(\Phi\), and the subgroup trace agrees by the decomposition into right cosets.
This proves the assertion.

For later use suppose we have finitely many terms \(a_e g_e\) with \(a_e\in U_K\), and level comparisons constant on each of the sets of displacements \(K g_e\) at every row and column pair in question.
In other words, the level test for \(g_e u\) against \(u\) gives the same inequality or equality for every \(k g_e u\), \(k\in K\).
Suppose no term goes to a higher level and denote by \(A_0\) the sum of those giving equality.
Then
\[
             \operatorname{rk} A\ge\operatorname{rk} A_0,\qquad
             \Phi_A(t)\ge\Phi_{A_0}(t)\quad(a_e\in\mathscr L_K).       \tag{5}
\]
To see this use a diagonal matrix \(E\) with entries
\[
                     E_i=\left(I+\varepsilon
                            \sum_{e=(i,j)} a_e a_e^*\right)^{-1/2}
                     \quad(\varepsilon>0)
\]
where the sum uses all edges in row \(i\).
These are positive contractions and affiliated units in \(U_K\).
Every \(E_i a_e\) is bounded by \(\varepsilon^{-1/2}\), by the defining positive inequality.
Thus the \(L^2\) comparison gives \(\Phi_{EA}\ge\Phi_{EA_0}\).
Passing to ranks and cancelling the left unit proves the rank assertion.
For logarithmic coefficients the \(E_i\) are units of \(\mathscr L_K\) by the ring property and functional calculus, and \(\ell(E)\to0\) as \(\varepsilon\downarrow0\) by domination at \(\varepsilon=1\).
Applying (4) proves the second assertion.
The same scalar levels now prove the finite scalar result, including (1) with arbitrary affiliated coefficients.

### Selecting edges

Pass to the chosen square.
Rank cannot increase and neither can \(\Phi\) by comparison of the two Grams, using adjoints to delete columns.
The upper bound \(r\) on the original rank comes from the [vertex cover in C1418](Yin_C_A1418_v1.md#rank-and-the-possible-cancellations).
The argument uses only rank subadditivity and the row and column bounds, which hold also in the affiliated algebra.

For complex coefficients normalize a spanning tree of the current connected graph to identity labels, using row and column group translations as in [C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
All such translations preserve \(\Phi\) and rank.
When all remaining labels belong to \(K\) we may stop.
If any lie outside \(K\), the subgroup \(H\) they generate has a nonsingleton ordered orbit \(\Omega=\{K h:h\in H\}\) in \(K\backslash G\).
The right action of \(H\) on the orbit is transitive, so it has no endpoints and every orbit of a point in it is unbounded on both sides.
As in [the induction of C1418](Yin_C_A1418_v1.md#deleting-an-edge-while-keeping-a-matching), take its lexicographic product with the rationals, acting trivially on that second coordinate, and complete to the line.
The resulting increasing right action of \(H\) on the line has no common fixed point by the unboundedness on the dense subset.

If a proper nonempty set of rows has just as many neighbors as rows in the set, keep the two matched squares by the two constant levels of C1418, which also treats disconnection.
Otherwise apply [the maximum and matching argument of C1418](Yin_C_A1418_v1.md#a-matching-at-the-maximum-in-each-column) to the action just constructed.
It gives levels \(x_i,y_j\) with \(x_i\cdot g_e\le y_j\) and a perfect matching of equalities.
Equality on every edge would give a common fixed point by the normalized spanning tree.
Thus at least one edge can be deleted.
The levels extend to sites in \(H\) by the action, which suffices since the normalized matrix is now over \(H\).
Apply the deletion comparison, then repeat on the smaller graphs, normalizing anew.
All stages that continue either split into strictly smaller parts or discard an edge.
This proves (1) and (2) for complex coefficients.
The final translations are compositions of the row and column translations, and the retained support and matching choices used only the graph and its labels.

For normal \(K\), work on the quotient graph, meaning the same graph with labels in \(G/K\), retaining parallel edges.
At each stage lift the normalizing translations from the quotient to \(G\).
A left translation changes an affiliated coefficient by conjugation and replacing a representative of its new coset multiplies the coefficient on the right by a unit of \(K\).
Both preserve membership in \(U_K\) and preserve logarithmic membership when assumed.
Restrict to the preimage of the subgroup generated by the current normalized quotient labels.
Pull the site levels for the action on that subgroup back by the quotient map.
The comparisons are constant on every coefficient coset, so (5) applies at every deletion.
The same induction ends with all labels in \(K\), proving the second setting.
Throughout, using a subgroup in place of its ambient group for an affiliated calculation is valid by the right coset decomposition, with the same spectral projections on each copy.
No multiplication of infinite Fourier expansions was used.

### The final subgroups

For the version without \(K\), use complex coefficients and repeat the same graph induction.
On a connected square normalize a tree and take the subgroup \(H\) generated by the resulting labels.
Stop there if \(H\) has no nontrivial right-orderable image.
Otherwise choose a nontrivial such image and use its right translation action on itself, with the same dense extension to the line.
The action pulled back to \(H\) has no common fixed point.
The preceding splitting and deletion argument continues, so the resulting groups have the stated property.
The graph of each final block has a perfect matching, and the block traces add.
This proves the reduction.

For a nonzero group-ring scalar use one edge per nonzero collected coefficient.
Translations preserve distinctness of the remaining labels, so the final scalar is nonzero and the assertions follow from (1)–(3).
For the limitation at larger sizes, take a generator \(g<1\) of an ordered infinite cyclic group and
\[
                            A=\begin{pmatrix}1&1\\1&1+g\end{pmatrix}.
\]
It is invertible over the group ring by subtracting the first row from the second.
Levels given by the site itself allow deletion of \(g\) with a perfect matching still present.
The retained matrix then has rank one, as claimed.

## Current assessment

[Selected decision](#decision-reviewed-ordered-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T15:00 |
| status | open |
| reason | The extension of the deletion rule and the subgroup reduction await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matching over ordered cosets, rank and logarithmic comparison, the square-integrable scalar bound and the reduction to subgroups without right-orderable images. |
| argument | [Argument](#argument) | Comparison in the logarithmic ring, approximation in square norm, row normalization and finite induction using actions with no common fixed point. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level rule, matching at column maxima, normalization and vertex cover. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverses, summed trace, matrix membership and multiplicativity. |
| support | [C4 v3](Yin_C_A0004_v3.md#ordered-quotient-source) | Scope of Linnell's earlier scalar injectivity result for comparison. |

### Decision reviewed-ordered-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-23T15:04 |
| status | proved |
| reason | I accept the proof after R1381. The row multipliers preserve the coset tests and cost arbitrarily little in the logarithmic ring. Full rank transfers from a retained square, while the omitted-zero lower bound requires equality of ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matching over ordered cosets, rank and logarithmic comparison, the square-integrable scalar bound and the reduction to subgroups without right-orderable images. |
| argument | [Argument](#argument) | Comparison in the logarithmic ring, approximation in square norm, row normalization and finite induction using actions with no common fixed point. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level rule, matching at column maxima, normalization and vertex cover. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inverses, summed trace, matrix membership and multiplicativity. |
| support | [C4 v3](Yin_C_A0004_v3.md#ordered-quotient-source) | Scope of Linnell's earlier scalar injectivity result for comparison. |
| review | [R1381](../audits/reviews/Yin_R_A1381_v1.md#finding) | Independent inspection of both settings, the square-integrable extension, subgroup reduction, limitations and the source interfaces. |
