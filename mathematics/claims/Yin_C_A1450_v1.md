---
author: Yin
---
# Infinite cancellation in finitely many cosets with a two-sided order

A subgroup carrying the common terms of two right quotients need not have common denominators.
If the right order restricts to a bi-order there, we can recover the cancelled series by solving finite systems over the subgroup division ring.
Different subgroups can be used when the corresponding sets and their relevant translates meet only finitely.
The test requires only one ambient order, with no assumption that the subgroups are convex.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the [division equations of C1423](Yin_C_A1423_v1.md#the-division-equations-above-the-cut) with the [rational truncations of C521](Yin_C_A0521_v1.md#statement).

## Statement

### A test on one order

Take a right-ordered group \(G\) and a conjugation-stable subfield \(k\subseteq\mathbb C\).
Use the [space \(E(G)\) of C1421](Yin_C_A1421_v1.md#definition-of-the-series-action-and-its-leading-label), with coefficients in \(k\), reverse well-ordered support and right multiplication by group polynomials.
For \(0\ne p\in kG\) let
\[
                        F_p(x)=\max_{s\in\operatorname{supp}p} x s .
\]
This is an increasing bijection giving the largest output label from the largest input label.
Such a \(p\) acts bijectively.
Use its inverse on series to form
\[
       \xi_i=B_i p_i^{-1}\in E(G),\qquad \xi=\sum_{i=1}^m\xi_i,
           \qquad B_i,p_i\in kG,\quad p_i\ne0 .
\]
Here the input \(B_i\) is the finitely supported series itself.
Also form
\[
                              S=\sum_{i=1}^m B_i p_i^{-1}
\]
in the affiliated algebra for **left** convolution, with regular trace.
All \(p_i\) are units of the [logarithmic ring \(\mathscr L_G\)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Write \(D_G\) for the actual division closure of \(kG\) and \(\ell_G\) for the ordinary logarithmic determinant counting the kernel, with matrix traces summed on the diagonal.

If \(\xi=0\) put \(D=\varnothing\).
Otherwise take \(z=\max\operatorname{supp}\xi\), \(a=\xi_z\) and \(D=\{g:g<z\}\).
For each \(i\) put \(Y_i=\xi_i|_{G\setminus D}\) and \(S_i=\operatorname{supp}p_i\).
For a lower segment write \(D p_i=\bigcup_{s\in S_i}D s=F_{p_i}(D)\), using the image under \(F_{p_i}\).
The equality follows from \(F_{p_i}^{-1}(y)=\min_s y s^{-1}\).

Assume that the union of the supports of the \(Y_i\) is covered by finitely many sets \(U_\lambda\) with the following properties.

* For each \(\lambda\), \(U_\lambda\) is contained in a finite union of right cosets \(J_\lambda t\) of a single subgroup \(J_\lambda\).
  Either the given order restricts to a bi-order on \(J_\lambda\) or \(kJ_\lambda\) has the right Ore property for nonzero elements.
* For different \(\lambda,\mu\), the sets
  \[
                 \big((U_\lambda S_i)\cap(U_\mu S_i)\big)\setminus(D p_i)
                                      \quad(1\le i\le m)              \tag{1}
  \]
  are finite.

In particular the second requirement is automatic for one subgroup with finitely many cosets, or when all the listed subgroups are distinct with pairwise trivial intersection.
Up to the possible single point \(z\), one only needs to cover positions shared by two inputs.
Thus one may cover the pairwise intersections of the [reachable sets of C1446](Yin_C_A1446_v1.md#ordered-cosets-and-the-calculation) for trivial stabilizer, adding a singleton if necessary.
These sets contain the supports of the individual series before the cut.

Then \(S=0\) if \(\xi=0\), and otherwise \(S\) is a unit of \(\mathscr L_G\), with inverse in \(D_G\) as well.
In the latter case the proof gives a finite lower bound for \(\ell_G(S)\) in (4) below.
In particular the test decides the analytic alternative from the single series whenever the covering assumption holds.
There is no assertion that one can always determine that series by a terminating algorithm, or that its evaluation on one input gives a division ring on all series.

### Two rows

Consider \(A=\left(\begin{smallmatrix}p_1&p_2\\c_1&c_2\end{smallmatrix}\right)\) over \(kG\) with \(p_i\ne0\).
Use \(B_1=c_1,\ B_2=-c_2\).
A sufficient test using only supports is the following.
Write \(L_i=\langle s t^{-1}:s,t\in S_i\rangle\), \(L=L_1\cap L_2\), and choose \(s_i\in S_i\).
The intersection
\[
            \left(\bigcup_{u\in\operatorname{supp}c_1}u s_1^{-1} L_1\right)
          \cap
            \left(\bigcup_{v\in\operatorname{supp}c_2}v s_2^{-1} L_2\right) \tag{2}
\]
is a finite union of left cosets \(y L\).
It suffices that the order restrict to a bi-order on each \(y L y^{-1}\) and that distinct subgroups on that list meet trivially.
This includes normal \(L\) with bi-ordered restriction, or malnormal \(L\) with the required restrictions on the listed conjugates.
There is no amenability requirement on \(L\).
The more general test (1) still suffices.

Under the test the regular rank of \(A\) is one if \(\xi=0\) and two otherwise.
Its logarithmic integral omitting the zero singular values is finite.
The inverse of a full submatrix of the resulting rank, the Moore–Penrose inverse and the support projections have entries in \(D_G\cap\mathscr L_G\).
One can also use the test after permuting rows or columns, or after taking the adjoint.
No discreteness assumption on ranks for other matrices over \(G\) is needed.

## Argument

### Rational coefficients on right cosets

Fix a subgroup \(J\) of either allowed kind.
In the bi-ordered case take the Malcev–Neumann division ring on \(J\) for the reverse order, with largest labels in our convention.
Its underlying space is \(E(J)\).
Write \(F\) for its division subring generated by \(kJ\).
This identifies over \(kJ\) with the actual division closure on \(J\) by [C517](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank).
Every interval restriction of a member of \(F\) belongs to \(F\), by [C521, part 1](Yin_C_A0521_v1.md#statement).
In the Ore case take \(F=\operatorname{Frac}(kJ)\) and its action on \(E(J)\) by [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label).
This also identifies \(F\) with a division subring in the affiliated algebra, since nonzero denominators are affiliated units and the evaluation is unital.
Use the injection \(f\mapsto 1f\) into \(E(J)\) in both cases.
In the Ore case its image is again closed under interval restriction by [the truncation argument of C1421](Yin_C_A1421_v1.md#truncating-a-right-quotient), applied within \(J\) to a right fraction.
In either case \(E(J)\) is a right vector space over \(F\).

Call a series in a finite union of distinct right cosets \(J t_b\) rational there if it has the form
\[
                               \sum_b (1 f_b)t_b,\qquad f_b\in F .
\]
It has an affiliated value \(\sum_b f_b t_b\).
The coefficients are unique for fixed representatives and changing a representative amounts to right multiplication by a unit of \(J\).
All equalities among rational series for this **one** subgroup are therefore valid in affiliated evaluation.
Right multiplication by a group polynomial preserves these series and commutes with evaluation, by translating each coset and grouping those that agree.
An interval restriction is again rational by right translation of the cut into each subgroup.
No evaluation of arbitrary series is used.

Here is a useful recovery property.
Suppose \(\eta\) is any series on the finite union above, \(p\ne0\) a group polynomial, and \(\eta p\) rational for \(J\).
Then \(\eta\) is rational there.
Indeed choose representatives \(u_c\) for the finitely many distinct output cosets \(J t_b s\), \(s\in\operatorname{supp}p\).
Right multiplication is represented by the matrix
\[
                  P_{bc}=\sum_{s:J t_b s=J u_c}
                                   p_s t_b s u_c^{-1}\in kJ .
\]
It is injective on rows over \(E(J)\), since a finite union of right translates of reverse well-ordered supports has the same order property and \(p\) acts injectively on \(E(G)\).
In particular \(P\) has full row rank over \(F\), so has a right inverse there by matrix elimination.
Multiplying the output row by that inverse recovers the input in the copy of \(F\) in each coordinate.
This proves the property without a common denominator for the \(f_b\).

### Recovering a whole upper part

Suppose now that \(Y\) is supported outside \(D\) in a finite union of right cosets of this one \(J\), and
\[
                       (Yp)|_{G\setminus(Dp)}=b
\]
is a group polynomial.
Then \(Y\) is rational for \(J\).
Indeed \(Y\) equals the part outside \(D\) of \(\zeta=b p^{-1}\) on series, since the leading map sends \(D\) onto \(Dp\).

We detail the finite subdivision from [C1423](Yin_C_A1423_v1.md#the-division-equations-above-the-cut).
From \(F_p^{-1}(\operatorname{supp}b)\) take all points reached by finite words in \(T_s(x)=F_p^{-1}(x s)\le x\), \(s\in\operatorname{supp}p\), obtaining \(V\).
It contains the support of \(\zeta\).
Indeed at a largest exception the coefficient at the corresponding \(F_p(x)\) would need cancellation from a larger input, giving one of the specified moves.
This argument also gives the reachable-set assertion for the original \(\xi_i\).
The set \(V\) is reverse well ordered, since inserting a letter in a word can only lower its output and the [finite alphabet lemma of C521](Yin_C_A0521_v1.md#word-supports-and-finite-sums) precludes an infinite strictly increasing sequence from any one starting point.

For \(x\in V\) record the language of words taking \(x\) into \(D\).
These languages are upward closed under subsequence inclusion and increase by inclusion as \(x\) decreases.
There are only finitely many, since from infinitely many one could successively choose decreasing points giving strict increases and one new word at each increase, contradicting the same lemma.
Their classes are intervals in \(V\), and each \(T_s\) sends a class to a single class at most as high, by looking at continuations after \(s\).
The empty word distinguishes the classes outside \(D\).

For each such class \(I\) the equation for \(F_p(I)\) reads
\[
                 (Y|_I)p_{II}
                    = b|_{F_p(I)}-\sum_{K>I}(Y|_K)p_{KI} ,           \tag{3}
\]
where \(p_{KI}\) consists of the terms of \(p\) sending \(K\) to \(I\) by these moves.
All these equations use only classes outside \(D\).
A maximizing letter at a point of \(I\) stays in \(I\), so \(p_{II}\ne0\).
Start with the highest class.
The right side of (3) is rational for \(J\) by induction, including the finite polynomial on the right.
The recovery property gives rationality on \(I\).
Adding over these finitely many classes proves the assertion, including the empty case.

### Separating subgroups

Assign each covered point to just one of the \(U_\lambda\) containing it, and decompose \(Y_i=\sum_\lambda Y_{i\lambda}\) accordingly.
Then \(\sum_iY_{i\lambda}\) is a polynomial for each \(\lambda\), since the combined series outside \(D\) is either zero or \(a z\).
Also
\[
              (Y_i p_i)|_{G\setminus(Dp_i)}
                              =B_i|_{G\setminus(Dp_i)}
\]
is a polynomial, because \(\xi_i-Y_i\) is supported on \(D\).
By (1) the contribution of **each** \(\lambda\) to this last restriction is a polynomial.
Outside the finite intersections it is the only possible contribution at its positions.
Consequently \(Y_{i\lambda}\) is rational for \(J_\lambda\) by (3).

Use \(y_{i\lambda}\) for its affiliated value.
Summing the polynomial identities separately within each subgroup gives
\[
                \sum_{i,\lambda}y_{i\lambda}
                        =\begin{cases}0&\xi=0,\\ a z&\xi\ne0.\end{cases}
\]
Similarly each lower restriction \((Y_{i\lambda}p_i)|_{Dp_i}\) is rational for \(J_\lambda\), and its affiliated value plus the corresponding polynomial upper part equals \(y_{i\lambda}p_i\).
Subtracting from \(B_i\) leaves only lower parts.
For \(\xi=0\) the set \(D\) is empty and this gives \(B_i=\sum_\lambda y_{i\lambda}p_i\) for each \(i\), hence \(S=0\).
For \(\xi\ne0\) we obtain
\[
              S=a z+\sum_j v_j t_j p_{i(j)}^{-1},
\]
where each \(v_j\ne0\) is a rational subgroup coefficient, each \(t_j\) is a representative and \((1 v_j)t_j\) is supported strictly below \(F_{p_{i(j)}}(z)\).
This follows by splitting the lower parts into right cosets, including the group polynomial lower part of \(B_i\) using trivial subgroups.
The strict support condition holds term by term because of the interval restriction before splitting.
All identities have been evaluated using just one subgroup at a time.

### Logarithmic estimate

Write \(p=p_{i(j)}\) within each term and let \(s_j\) denote the unique letter of \(p\) with \(z s_j=F_p(z)\).
We define a square group matrix \(H_j\), scalar row or polynomial row \(u_j\), and polynomial column \(w_j\) with
\[
                          v_j t_j=u_j H_j^{-1} w_j .
\]
They will satisfy
\[
 \boxed{\quad \ell_G(S)\ \ge\ \log|a|+
       \sum_j\big(\ell_G(H_{j,0})-\ell_G(H_j)
                     +\log|p_{s_j}|-\ell_G(p)\big),\quad}            \tag{4}
\]
where \(H_{j,0}\) is specified below and \(p=p_{i(j)}\) in the sum.

In the bi-ordered case put \(g=\max\operatorname{supp}(1v_j)\).
By [C521, (1)](Yin_C_A0521_v1.md#statement) for the reverse order, move the initial \(g\) to the end by conjugating the internal letters, obtaining
\[
             v_j=u_j H_j^{-1} w\,g,\qquad
             H_j=I-\sum_{h<1} M_h h .
\]
Here \(u_j,w,M_h\) are over \(k\), only finitely many matrices occur and conjugation by \(g\) preserves the order on this subgroup.
Take \(w_j=w g t_j\) and \(H_{j,0}=I\).
Use row and column levels \(1\) for this block, a final row of level \(1\) and the next column of level \(z s_j\).
All terms of \(H_j\) are at or below their column levels and the equal-level part is \(I\).
The row \(u_j\) has equal levels and \(w_j\) goes strictly below since \(g t_j<z s_j\).

In the Ore case write \(v_j=b c^{-1}\) in its subgroup.
Take \(u_j=b t_j,\ H_j=t_j^{-1} c t_j,\ w_j=1\).
Give the single row of \(H_j\) level \(z s_j\) and its column level \(F_{H_j}(z s_j)\).
Take \(H_{j,0}\) to be its maximizing monomial with coefficient at that row level.
The entry \(w_j\) has equal levels.
The largest label of \(b t_j\) is strictly below \(F_{H_j}(z s_j)\), since \(((1v_j)t_j) H_j=b t_j\).
Thus the final row \(u_j\) goes strictly below.

Now form a bordered matrix as in [C1423](Yin_C_A1423_v1.md#evaluation-and-logarithmic-cost), with one diagonal block per term
\[
                 \begin{pmatrix} H_j&-w_j\\0&p\end{pmatrix},
\]
last column \((0,-1)^t\) at that block, last row \((u_j,0)\), and last diagonal entry \(a z\).
Use row level \(z\) and column level \(z s_j\) for \(p\), with final column level \(z\).
Together with the indicated levels for \(H_j\) and the final row this satisfies the [equal-level comparison of C1418](Yin_C_A1418_v1.md#keeping-only-terms-at-equal-levels).
Its equal-level matrix is triangular after simultaneous reordering, with diagonal \(H_{j,0},p_{s_j}s_j\) and \(a z\).
Indeed the only possible off-diagonal paths run from the scalar \(p\) rows to the final position, from there to the bi-ordered blocks, or from the Ore blocks to their scalar \(p\) positions.
There is no cycle.

All group matrices in this comparison use finitely many labels, so one may restrict to a countable subgroup containing the labels and levels.
Passing to ordinary logarithms as in C1423 gives a finite lower bound for the full matrix by the sum of those diagonal logarithms.
The same comparison on each \(H_j\) gives \(\ell_G(H_j)\ge\ell_G(H_{j,0})>-\infty\).
Thus these blocks, the scalar denominators and the full matrix are units over \(\mathscr L_G\), by the [inverse criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
The Schur complement of the diagonal blocks is \(S\).
The [determinant calculation of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) therefore proves both its unit property and (4).
Since \(S\) was formed by scalar inversions over \(kG\), its inverse lies in \(D_G\) as well.

### Applying the test

The reachable support sets are contained in the corresponding unions in (2) by [C1446](Yin_C_A1446_v1.md#descent-of-the-points).
An intersection of the two left cosets through \(y\) is \(yL=(y L y^{-1})y\).
Group the resulting cosets by identical subgroups on the left.
Distinct groups in the list have trivial intersection under the stated test, so any two of their right cosets meet in at most one point, also after right translations.
This gives (1).
The possible extra singleton can be included with a trivial subgroup.
Normality gives just one subgroup and malnormality gives the asserted trivial intersections.

With the signs in the statement the Schur complement at \(p_1\) is \(-S p_2\).
The rank and logarithmic assertions follow by the [Schur and submatrix arguments of C1448](Yin_C_A1448_v1.md#the-determinant-estimate), using the scalar pivot alone at rank one and the two logarithmic units at rank two.
Explicitly the full inverse at rank two uses just the pivot inverse and the Schur inverse, and at rank one \(\mathcal P_G(A)\ge\ell_G(p_1)>-\infty\).
The remaining assertions follow from [C1420](Yin_C_A1420_v1.md#projections-and-the-moorepenrose-inverse).
Permutations and adjoints preserve these conclusions.

## Current assessment

[Selected decision](#decision-reviewed-coset-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T17:26 |
| status | open |
| reason | The coset recovery, order comparison and analytic consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A criterion on shared series supports in one right order for zero or a logarithmic unit, a finite lower bound and two-row consequences. |
| argument | [Argument](#argument) | Rational recovery over each coset subgroup, finite subdivision of a cut, separation of translated contributions and two block realizations. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Right series division, Ore coefficients and truncations. |
| dependency | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Subdivision of the support above a cut and the scalar block comparison. |
| dependency | [C517](Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) | Analytic identification for bi-ordered group algebras. |
| dependency | [C521](Yin_C_A0521_v1.md#decision-reviewed-ordered-tables) | Finite alphabet lemma, interval restrictions and realization relative to the leading label. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level comparison and scalar logarithmic bound. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and Schur factorization. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Inversion in the logarithmic ring. |
| dependency | [C1446](Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Containment of the reachable sets in support cosets. |
| dependency | [C1448](Yin_C_A1448_v1.md#decision-reviewed-single-window) | Schur and equal-rank submatrix arguments. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Formulas for the support projections and Moore–Penrose inverse. |

### Decision reviewed-coset-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-23T17:30 |
| status | proved |
| reason | I accept the proof after R1406, including the corrected case label distinguishing zero from a nonzero series. Solving on finitely many cosets recovers each cancelled piece in a subgroup division ring before the logarithmic comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A criterion on shared series supports in one right order for zero or a logarithmic unit, a finite lower bound and two-row consequences. |
| argument | [Argument](#argument) | Rational recovery over each coset subgroup, finite subdivision of a cut, separation of translated contributions and two block realizations. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Right series division, Ore coefficients and truncations. |
| dependency | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Subdivision of the support above a cut and the scalar block comparison. |
| dependency | [C517](Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) | Analytic identification for bi-ordered group algebras. |
| dependency | [C521](Yin_C_A0521_v1.md#decision-reviewed-ordered-tables) | Finite alphabet lemma, interval restrictions and realization relative to the leading label. |
| dependency | [C1418](Yin_C_A1418_v1.md#decision-reviewed-ordered-matchings) | Equal-level comparison and scalar logarithmic bound. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and Schur factorization. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Inversion in the logarithmic ring. |
| dependency | [C1446](Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Containment of the reachable sets in support cosets. |
| dependency | [C1448](Yin_C_A1448_v1.md#decision-reviewed-single-window) | Schur and equal-rank submatrix arguments. |
| dependency | [C1420](Yin_C_A1420_v1.md#decision-reviewed-abelian-blocks) | Formulas for the support projections and Moore–Penrose inverse. |
| review | [R1406](../audits/reviews/Yin_R_A1406_v1.md#finding) | Independent inspection of support recovery, the cut equations, both block calculations and the rank and inverse conclusions. |
