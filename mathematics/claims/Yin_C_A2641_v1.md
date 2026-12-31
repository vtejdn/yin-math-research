---
author: Yin
---

# Selecting a matching by one height in a matrix with a fixed part

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I want to allow cancellations among a group of terms fixed by a height.
Separating every edge on the graph as in the matching comparison of C512 may be impossible.
Here the fixed matrix can have singular minors.
One character suffices if the best feasible matching for that character is unique.
When several maximize, the remaining logarithmic estimate uses only the cycles of weight zero in an explicit calculation on the added occurrences.

## Statement

### Static minors and added terms

Use a discrete group \(G\), a homomorphism \(\chi:G\to\mathbb Z\), and \(N=\ker\chi\).
Take a rectangular bounded matrix \(D\) over the group von Neumann algebra of \(N\).
Assume every coordinate submatrix has integer rank and every injective square coordinate submatrix has finite logarithm.
Use the regular trace summed on matrix diagonals, trace dimension of the range closure for rank, \(\ell\) for the full logarithm on square matrices counting a kernel as negative infinity, and \(\mathcal P\) for the integral on positive singular values omitting zero.
Use the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) for affiliated inverses with integrable positive logarithm.
The empty square is injective of logarithm zero.

For a finite set \(E\) of occurrences at row \(i_e\), column \(j_e\), take
\[
           T=D+\sum_{e\in E} E_{i_e j_e}u_e,\qquad
           u_e=a_e g_e,\qquad a_e\in\mathbb C^\times,\quad g_e\in G .
\]
Here \(E_{ij}\) denotes a rectangular matrix unit.
Repeated positions and repeated labels are allowed.
For a matching \(M\subseteq E\), i.e. a choice without repeated rows or columns, let \(I_M,J_M\) be its sets of rows and columns.

Put
\[
              r=\max_{M}\Big(|M|+
                   \operatorname{rk}D_{\overline{I_M},\overline{J_M}}\Big).
\]
Then \(\operatorname{rk}T\le r\).

Choose row and column sets \(I,J\) of size \(r\) on which there is a feasible matching.
Here feasibility means that the edges are inside \(I\times J\) and
\[
                     D_M=D_{I\setminus I_M,J\setminus J_M}
\]
is an injective square matrix.
Such sets always exist.
On the chosen square discard all occurrences outside it, using \(E\) below for the restricted list.
For any feasible matching \(M\) maximizing \(\sum_{e\in M}\chi(g_e)\), the following comparison holds if it is the **unique** maximizer:
\[
           \operatorname{rk}T=r,\qquad
           \boxed{\quad\mathcal P(T)\ge \ell(T_{I,J})\ge
             \ell(D_M)+\sum_{e\in M}\log|a_e|.\quad}                  \tag{1}
\]
This holds for each such choice of square and height.
In particular, if arbitrary integer heights on the added occurrences can be prescribed by characters trivial on the fixed coefficient subgroup, the comparison works for **every** feasible matching on each such square.
One can assign \(1\) to its members and \(-1\) to the others.
When \(D\) is a numerical integral matrix and the \(a_e\) are nonzero integers, the bound is nonnegative.

### When the maximum is attained more than once

Write \(D'\) for the restriction of \(D\) to the chosen square.
Let \(P\) consist of the coordinate columns at the row positions \(i_e\), in the order of the restricted occurrences.
Use the top block \((D',-P)\) and extra columns indexed by \(E\).
Define two coordinate rows on this combined column list for each \(e\),
\[
             q_e=(e_{j_e}^*,0),\qquad p_e=(0,e_e^*).
\]
Here the vectors on the right are unit coordinate vectors in the appropriate list.

Below the top block take \(q_e\) at members of \(M\), \(p_e\) elsewhere, obtaining a square \(L_M\).
Let \(R\) consist of the other row in each pair and let \(\iota\) include the extra row coordinates.
Use
\[
           C=R L_M^{-1}\iota,\qquad
           v_e=\begin{cases}u_e^{-1}&e\in M,\\u_e&e\notin M,\end{cases}
           \qquad
           w_e=\begin{cases}-\chi(g_e)&e\in M,\\\chi(g_e)&e\notin M.\end{cases}
\]
The inverse belongs to the logarithmic ring over \(N\).
On \(E\) put arrows \(e\to f\) for \(C_{ef}\ne0\), including loops, and give each arrow weight \(w_e\).
Every directed cycle has nonpositive total weight.
Write \(C_0\) for \(C\) retaining just the arrows belonging to directed cycles of weight zero, with the other entries set to zero.
With just maximality of \(M\),
\[
            \ell(T_{I,J})\ \ge\ \ell(D_M)
                  +\sum_{e\in M}\log|a_e|
                  +\ell(I+\operatorname{diag}(v_e)C_0).              \tag{2}
\]
If the last term is finite, the rank equality and first inequality of (1) hold too.
For a unique maximizer \(C_0=0\).
No general logarithmic estimate for the last term of (2) is assumed.

## Argument

### Selecting independent coordinate rows

First use the full rectangular data.
Extend \(D\) to the top rows \((D,-P)\) as above, now with every occurrence.
For \(e\in E\) the actual bottom row in the linearization is \(q_e+u_e^{-1}p_e\).
Eliminating the diagonal of the extra columns at the bottom gives \(T\).
In particular the total rank is \(|E|+\operatorname{rk}T\).

Let \(a\) be the rank of the top rows.
For any sublist \(S\) of the \(2|E|\) possible coordinate rows let \(r_0(S)\) be the increment over \(a\) from including these rows.
First, all ranks in this definition are integers.
Indeed, pivot on one copy of each included coordinate, discarding duplicates, and delete those coordinate columns from the top block.
Every surviving extra column is a signed coordinate column.
Their rank is the number of distinct rows they meet.
Projecting off their joint range leaves a coordinate submatrix of \(D\) on the original columns that were not deleted.
This argument also gives integer \(a\) with no bottom rows.
All static ranks are unchanged from \(N\) to \(G\) by the coset decomposition.

The function \(r_0\) is nondecreasing and submodular with \(r_0(\varnothing)=0\), and every single increment is at most one.
To see submodularity, take the projections onto the closures of the ranges of the adjoint rows together with the fixed top adjoint range.
The two projections for two lists have join the projection for the union and meet containing the projection for the intersection.
Trace dimension of a sum plus that of the intersection equals the sum of dimensions, by polar decomposition of the projection of one space onto the complement of the other.
This proves the claim.

Let \(A(S)\) be the list of both choices for every index in \(S\subseteq E\).
The rank of the actual bottom rows together with the top rows is at most
\[
           a+\min_{S\subseteq E}\bigl(|E\setminus S|+r_0(A(S))\bigr).
                                                                    \tag{3}
\]
Indeed each combined row has adjoint range inside the joint coordinate ranges of the pair, and every remaining row adds at most one.

We show this upper bound is attained by choosing one of the two coordinate rows at each index.
This is the independent representatives argument of C2054 with the numerical dimension there replaced by an integer rank function.
Here are details for general lists of choices, with the occurrences kept distinct even when their rows coincide.
Suppose first \(r_0(A(S))\ge |S|\) for all \(S\).
Induct on the number of lists, the empty case being immediate.
If a proper nonempty set is tight, select independent representatives on it by induction.
The selected set \(U\) has the rank of the whole tight list, so adding the other choices in that list to \(U\) has zero cost even after adjoining further rows, by submodularity.
Contract \(U\), meaning use \(r_0(U\cup X)-r_0(U)\) on the remaining choices.
This function has the same rank properties and satisfies the required inequalities by adjoining the tight list to each test set.
Induction finishes this case.
If there is no such tight set, choose any rank-one member of the first list, which exists by the rank bound and submodularity.
Contracting it costs at most one, and each nonempty remaining collection had at least one unit of slack by integrality.
Induction applies again.

In general put \(d=\max_S(|S|-r_0(A(S)))\).
Allow every list an additional choice of any of \(d\) independent formal rows, the same \(d\) available to all lists.
Extend the rank by adding the number of distinct formal rows present.
This preserves the rank properties and gives the preceding inequalities.
Independent representatives use at most \(d\) of the formal rows.
Replacing these by arbitrary original choices leaves rank at least \(|E|-d\), as desired in (3).

If \(M\subseteq E\) denotes the indices selecting \(q_e\), using \(I_M,J_M\) also for the distinct endpoints of a nonmatching, the coordinate pivots show that the total rank is
\[
             |E|-|M|+|J_M|+|I_M|+
                   \operatorname{rk}D_{\overline{I_M},\overline{J_M}} .
\]
Remove from \(M\) any edge with a repeated endpoint.
The two endpoint counts together fall by at most one, the term \(-|M|\) increases by one and the residual rank does not decrease.
We therefore attain the maximum on a matching.
Subtracting \(|E|\) proves \(\operatorname{rk}T\le r\).

Every residual matrix of rank \(t\) has an injective \(t\)-square coordinate minor.
Indeed adjoin columns successively, retaining those increasing rank.
An increase has size one by integrality, and if there is no increase the previous range closure already contains that column range by faithfulness.
Thus \(t\) columns suffice, and the same argument on the adjoint of the restriction selects \(t\) rows.
This proves existence of \(I,J\) and a feasible matching by starting with a matching attaining \(r\).

### The square and its row replacements

Restrict to the chosen square for the rest of the proof.
For any feasible \(M\), the coordinate pivot calculation shows that \(L_M\) is invertible over the logarithmic ring, with \(\ell(L_M)=\ell(D_M)\).
Indeed after permutation and bounded shear operations the extra pivots are scalar units of modulus one and the final square is \(D_M\).
The inverse follows from C513 and the finite logarithm assumption.
Conversely a full rank static choice is necessarily a feasible matching since both endpoint counts must equal \(|M|\), by the rank formula and the bound of the residual rank by the smaller dimension.

The actual linearization has full logarithm \(\ell(T_{I,J})-\sum_{e\in E}\log|a_e|\) by elimination of the invertible diagonal.
Multiplying bottom row \(e\) by \(u_e\) when \(e\notin M\) gives
\[
                        L_M+\iota\operatorname{diag}(v_e)R.
\]
Right multiplication by \(L_M^{-1}\) and block elimination now yield the exact identity
\[
             \ell(T_{I,J})=\ell(D_M)+\sum_{e\in M}\log|a_e|
                              +\ell(I+\operatorname{diag}(v_e)C).    \tag{4}
\]
The product after right multiplication has top rows equal to the corresponding rows of the identity, with the displayed last factor in the bottom right corner.
Multiplicativity and elementary shears in the logarithmic ring justify (4), also for a singular last factor.

For each \(e,f\), replace just bottom row \(f\) of \(L_M\) by \(R_e\).
The resulting square still has only coordinate rows at the bottom, so its rank is an integer and, at full rank, it has finite logarithm by the same coordinate elimination.
In fact duplicate coordinate rows or duplicate surviving signed coordinate columns prevent full rank, and otherwise only a square coordinate minor of \(D\) remains after the pivots.
Multiplying by \(L_M^{-1}\) reduces the relative change to replacing just row \(f\) of the identity.
Eliminating all other identity rows leaves the scalar \(C_{ef}\).
These operations preserve affiliated rank.
Indeed for an affiliated matrix \(X\) the range as a map on columns over the affiliated ring is exactly the module cut out by its range projection, by the partial inverse from polar decomposition.
Right multiplication by a unit preserves this range, and left multiplication by a unit sends it isomorphically to a new one.
Restrict that unit to the old projection by multiplying it on the right by the projection.
The partial isometry in the polar decomposition then has the old and new range projections as its initial and final projections, giving equal trace.
Consequently \(C_{ef}\) has rank zero or one and at rank one has finite logarithm.
In particular **every nonzero entry of \(C\) is invertible over the logarithmic ring**.

Likewise replacing the rows at a set \(S\) of indices by their own other choices leaves \(C_{S,S}\) after the same operations.
If the latter is invertible over the logarithmic ring, the resulting static choice is full rank.
It is therefore a feasible matching \(M\mathbin{\triangle} S\).
Its change in total height is \(\sum_{e\in S}w_e\).

### Cycles in the replacement matrix

If the directed graph has a cycle, take a simple directed cycle of maximal mean weight \(\mu\), choosing one of shortest length at this mean.
Subtract \(\mu\) from each arrow weight.
All cycles now have nonpositive weight, since every closed walk decomposes into simple cycles.
Let \(d_e\) be the largest resulting weight of a walk starting at \(e\), allowing length zero.
These maxima are finite and attained, since dropping a repeated part cannot lower the weight.
Thus
\[
                        w_e-\mu+d_f-d_e\le0
                                  \qquad(C_{ef}\ne0).
\]
On the selected cycle all these inequalities are equalities.

Let \(S\) be its vertex set.
Any supported permutation on \(S\) has sum zero for these adjusted weights, as it uses each vertex once as source and once as target.
Every arrow of that permutation therefore attains equality.
If the permutation were different, it would include an arrow other than the chosen successor within \(S\).
Following this arrow and returning along the chosen cycle would yield a shorter simple cycle of equalities, hence of the same mean.
This includes the possibility of a loop.
It contradicts shortest length.
Thus \(C_{S,S}\) has a unique supported permutation.
After permuting to place it on the diagonal, the off-diagonal graph is acyclic, since a cycle would change the permutation.
Triangular elimination and invertibility of each nonzero entry give an inverse over the logarithmic ring.

The replacement on \(S\) now gives a feasible matching of height change \(|S|\mu\).
By maximality this is nonpositive.
Under uniqueness it is strictly negative.
This proves both cycle assertions, including the case of no cycles.

### The terms of weight zero

For a maximizing matching, put \(b=|E|+1\).
Give each arrow the temporary integer weight \(bw_e\) plus one if the arrow is in no zero-weight cycle, using the original weights for this test.
All cycles still have nonpositive weight, since each negative simple cycle had integer weight at most \(-1\) and length less than \(b\).
Use longest walk weights \(d_e\) for the temporary weights as above.
Then
\[
           k_{ef}=d_e-bw_e-d_f\ \ge 0
\]
on the arrows, with equality exactly on the arrows retained in \(C_0\).
Indeed the extra one forces strict inequality elsewhere, and the original sum zero on a zero cycle forces equality throughout it.

Write \(Z_{ef}=v_e C_{ef}\).
Let \(F(z)=I+(z^{k_{ef}}Z_{ef})_{e,f}\), taking missing entries of the second summand zero.
To obtain a bounded polynomial, multiply on the left by the diagonal \(B\) with entries
\[
                   B_e=\left(I+\sum_f Z_{ef}Z_{ef}^*\right)^{-1/2}.
\]
Each belongs to the algebra over \(N\), since conjugation by \(g_e^{\pm1}\) preserves \(N\).
Its inverse belongs to the logarithmic ring by C513, and \(B_e Z_{ef}\) is bounded by the positive form inequality.
For instance one may use the polar decomposition of the row \((I,(Z_{ef})_f)\) to obtain the bounded normalized row.
Thus \(\ell(B)>-\infty\).

On \(|z|=1\) the matrix \(BF(z)\) is obtained from \(BF(1)\) by the character \(g\mapsto z^{-b\chi(g)}\) and diagonal unitary conjugation by the entries \(z^{d_e}\).
The character acts by diagonal conjugation on the regular Hilbert space, preserves the trace and fixes the algebra over \(N\).
The diagonal \(B\) is fixed under both operations.

Apply the regularized subharmonic trace inequality of C512 to \(BF(z)\), then decrease the regularizer to zero as in C513 (2).
It gives
\[
                        \ell(BF(1))\ge \ell(BF(0)).
\]
By multiplicativity cancel the finite term \(\ell(B)\).
Now (4) gives (2).
The empty list gives the same conclusion directly.

When the resulting lower bound is finite, the chosen square is injective.
It has rank \(r\), so the upper rank bound is attained by \(T\).
Compression decreases the singular counts above each positive threshold by the dimension argument of C2423 (5).
The two positive singular measures now have the same mass.
Integration of the increasing truncated logarithm and passage to the limit give \(\mathcal P(T)\ge\ell(T_{I,J})\).
This proves all the claims.

The comparison treats static coefficients beyond the numerical independent row selection in C2054.
It needs the stated integer ranks even for some mixed coordinate replacements, and it does not assert such integrality for an arbitrary torsion-free coefficient group.
Without control of the last term of (2) in the tied case it gives no general lower bound.

## Current assessment

[Selected decision](#decision-reviewed-static-matching)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper rank via a static matching, logarithm at any uniquely exposed feasible matching, and the precise reduced comparison on zero cycles for arbitrary ties. |
| argument | [Argument](#argument) | Coordinate row selection, the row replacements over the logarithmic ring, maximal mean cycle and bounded normalization of the analytic deformation. |
| support | [C2054](Yin_C_A2054_v1.md#one-marked-letter-in-each-row) | Numerical precursor of the independent row argument, proved here with a relative integer rank function and arbitrary deficiency. |
| support | [Gur04 U001](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Attribution for the numerical rank-one selection input to C2054. The present selection is proved directly. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | The affiliated logarithmic ring, multiplicativity, shears and bounded normalization argument in (2). |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonicity for a bounded analytic matrix with positive regularization. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Compression comparison for upper singular counts. |

### Decision reviewed-static-matching

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:56 |
| status | proved |
| reason | The static selections realize the rank upper bound. An improving cycle would have a shortest maximal-mean cycle whose principal matrix has a unique permutation of units, contradicting maximality. The independent review confirmed the rank and both estimates. The attribution check below covers the integer representative criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper rank via a static matching, logarithm at any uniquely exposed feasible matching, and the precise reduced comparison on zero cycles for arbitrary ties. |
| argument | [Argument](#argument) | Coordinate row selection, the row replacements over the logarithmic ring, maximal mean cycle and bounded normalization of the analytic deformation. |
| support | [C2054](Yin_C_A2054_v1.md#one-marked-letter-in-each-row) | Numerical precursor of the independent row argument, proved here with a relative integer rank function and arbitrary deficiency. |
| support | [Gur04 U001](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Attribution for the numerical rank-one selection input to C2054. The present selection is proved directly. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | The affiliated logarithmic ring, multiplicativity, shears and bounded normalization argument in (2). |
| dependency | [C512](Yin_C_A0512_v1.md#removing-edges-by-a-phase-comparison) | Subharmonicity for a bounded analytic matrix with positive regularization. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Compression comparison for upper singular counts. |
| support | [ABHJ21, arXiv v3, Theorem 2.5](../literature/pdf/ABHJ21--arxiv-v3.pdf#page=4) | Rado's theorem on independent representatives for a matroid. Attribution for the criterion proved here. |
| review | [R2623](../audits/reviews/Yin_R_A2623_v1.md#finding) | Full proof through the residual logarithm, the height adjustment, the case of ties and application to integral coefficients. |

On 31 December 2026 UTC I checked the [edition notes](../audits/literature/ABHJ21/readme.md#yin), the definition of a rainbow set on p. 1 of arXiv v3 and Theorem 2.5 on p. 4, with reference [11] on p. 14.
This resolves the attribution question in R2623 for the integer rank form, beyond the numerical instance in C2054.
The ground set here is the list of distinct occurrences of possible bottom rows, and the sets to be represented are the pairs belonging to each index.
The nondecreasing submodular integer function \(r_0\) vanishes on the empty set and has single increments at most one.
These are the finite matroid rank conditions.
In particular the sets of rank equal to size are hereditary by the increment bound and satisfy exchange by submodularity, since adding a larger independent set cannot leave the rank unchanged.
Greedily retaining increments of one recovers the rank of every set.
Thus the criterion of Theorem 2.5 requires exactly \(r_0(A(S))\ge |S|\) for all index sets.
The deficiency argument applies the same criterion after adding the formal choices.
The proof of (3) remains local and does not rely on an external proof of that theorem.
