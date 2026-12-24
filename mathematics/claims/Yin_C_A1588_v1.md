---
author: Yin
---

# Fixed logarithmic tests at arbitrarily high rank accuracy on locally indicable extensions

For any locally indicable quotient we separate the tests controlling logarithmic integrals from those determining how much mass may have to be discarded.
One finite list and one constant suffice for the logarithmic comparison at every requested accuracy.
Only the list of kernel rank tests and their tolerance need to change.
There is also a single auxiliary rank increment on the whole group that bounds the residual error.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It strengthens [the partial integral estimate of C1475](Yin_C_A1475_v1.md#statement) using [the ordered error comparisons of C1587](Yin_C_A1587_v1.md#argument).
Here the quotient need not have the hierarchy in C1587.

## Statement

### Two lists

Fix \(X\) and a rational \(0<\delta\le1\) as in [C1587](Yin_C_A1587_v1.md#a-finite-list-for-all-errors-and-depths).
Use its conventions for actual instances, kernel tests, ranks \(r\), clipped integrals \(J^\pm_u\) omitting zero, and differences obtained by adjoining rows.
Require only local indicability of the marked subgroup \(Q\) of \(G/N\), with no neighborhood restriction.

There are computable finite lists of kernel word matrices \(\mathcal T\) for logarithmic integrals and \(\mathcal R\) for rank tests, an integer \(C\ge1\) and a finite rule.
Assume, for \(e\ge0\), that the designated used pairs from \(\mathcal R\) satisfy
\[
                        r(B)-r(D)\in[0,e]\cup[\delta,\infty).         \tag{1}
\]
As before, use a test if its displayed words belong to \(N\).
The rule uses only comparisons of such kernel rank differences to \(e\), word equalities in \(Q\) and comparison of \(e\) to a fixed positive rational.
It selects an integer linear combination \(f\) of the used kernel ranks and one, and **one** pair of word matrices \((D_*,B_*)\) on the whole group, with \(B_*\) obtained by adjoining one row to \(D_*\).
Put
\[
                            q=r(B_*)-r(D_*).
\]
No condition on this pair is imposed.
Then
\[
 \boxed{\begin{split}
      |r(X)-f|&\le C(e+q),\\
      J^+_u(X)+J^-_u(X)&\le
        C\left(1+\sum_{T\in\mathcal T\ {\rm used}}J^-_u(T)
                                                +u(e+q)\right)
                                     \qquad(0<u<\infty).
 \end{split}}                                                       \tag{2}
\]
The trimming conclusion [C1587 (4)](Yin_C_A1587_v1.md#trimming-and-a-rank-grid) holds with discarded mass at most \(C(e+q)\), using \(\mathcal T\) on the right.
When \(\delta>1/2\), \(f\) may be taken integer valued after the comparisons, and the same rule supplies [the scalar formulas of C1587 (3)](Yin_C_A1587_v1.md#a-finite-list-for-all-errors-and-depths) with error \(C(e+q)\).

For **each** rational \(\xi>0\) one can compute a finite enlargement of \(\mathcal R\) and a positive rational \(\varepsilon_\xi\) such that
\[
          e\le\varepsilon_\xi\quad\text{and (1) on the enlarged list}
                         \quad\Longrightarrow\quad q<\xi .          \tag{3}
\]
This keeps the rule, the possible whole-group pairs, \(\mathcal T\) and \(C\) fixed.
Thus one can use (2) with \(q\) replaced by \(\xi\) and no measurements on \(G\) in the hypotheses.
For example \(q=0\) when \(e=0\) and all the kernel rank alternatives hold for the successive finite lists at \(\xi=1/n\), \(n\ge1\).
This includes a common denominator \(d\) on the kernel word matrices when \(\delta=1/d\).
We do not deduce \(q=0\) from (1) with \(e=0\) on the initial finite list alone.

### A consequence for approximate grids

For a fixed positive integer \(d\), one can compute \(\mathcal T,C\) independent of any tolerance such that for every rational \(\eta>0\) there is a computable finite kernel list and positive rational accuracy \(\alpha\) giving the following implication.
If all used ranks on that list are within \(\alpha\) of \(d^{-1}\mathbb Z\), then
\[
 \begin{split}
       \operatorname{dist}(r(X),d^{-1}\mathbb Z)&<\eta,\\
       J^+_u(X)+J^-_u(X)&\le
                  C\left(1+\sum_{T\in\mathcal T\ {\rm used}}J^-_u(T)\right)
                                                       +u\eta .
 \end{split}                                                        \tag{4}
\]
In particular kernel tests in this assertion can be integral for integral word matrices without parameters.

## Argument

### Uniqueness from maximality

We will compare division rings on locally indicable label groups without using the tree hierarchy.
Let \(F*L\) be a crossed product over a division ring, embedded in a division ring \(D\) that it generates as a division ring.
Suppose the induced rank on \(F*H\) is maximal among normalized Sylvester ranks there for every subgroup \(H\le L\).
For \(H\) finitely generated and \(\chi:H\to\mathbb Z\) onto, map \(F*H\) into the division ring \(D((z))\) of central Laurent series by
\[
                        x_h\longmapsto x_h(1+z)^{\chi(h)}
\]
on homogeneous terms.
This is a ring map by additivity of \(\chi\) and centrality of the multiplier.
The resulting rank dominates the original rank.
Indeed each square submatrix invertible before substitution remains invertible by its constant term, and over a division ring a matrix has an invertible submatrix of its rank.
Maximality forces equality.
Equal ranks identify the generated division rings over \(F*H\) by [the bordered matrix argument of C1581](Yin_C_A1581_v1.md#uniqueness-without-leading-data).
Inside the Laurent series target the division subring generated at \(\ker\chi\) lies in the constant coefficients.
The distinct powers of the image of a degree-one lift are left independent over that subring, since distinct integral powers of \(1+z\) are independent over \(D\) by multiplying by a common power and comparing the highest exponents.
Thus \(D\) satisfies [Hughes freeness](../audits/literature/JZLA20/Yin_U001.md#hughes-free).
When \(L\) is locally indicable, [Hughes uniqueness as in JZLA20, Theorem 5.2](../audits/literature/JZLA20/Yin_U001.md#key-induction) gives uniqueness of \(D\) over \(F*L\).

### What the kernel already determines

Take the [tables of C1587](Yin_C_A1587_v1.md#ranks-and-upper-integrals-in-one-ordered-space), including (6) and (7) there.
In (8) omit \(Q\in\mathcal K\) and retain only \(ne<1\) for each positive integer \(n\) and the alternatives \(\rho(a)\le e\) or \(\rho(a)\ge\delta\) on scalar kernel expressions.
Call this the first space.
It is compact and described by enumerable forbidden patterns.
The tuple degrees make \(Q\) locally indicable, since a nontrivial finitely generated ordered abelian group maps onto \(\mathbb Z\).

Use \(s=\operatorname{st}\rho\) and the quotient \(V_0\) of the expression ring \(V\) by the elements of zero \(s\)-rank.
This is the same quotient as in [C1587](Yin_C_A1587_v1.md#division-rings-and-exact-ranks-after-removing-the-errors), since \(e\) is infinitesimal.
Up to and including the division ring in each corner of \(V_0\), that proof uses no restriction on the marked family.
In particular the image \(A_0\) of the kernel expressions is semisimple, each of its nonzero elements has rank at least \(\delta\), and each orbit of its simple blocks gives a matrix ring over a division ring generated by the corresponding corner crossed product.
The ranks on the latter crossed product are maximal on every subgroup.
The reassembled ring is all of \(V_0\).
Indeed it contains the generating letters and kernel coefficients and is closed under adjoints and all matrix relative inverses by [the argument of C1582](Yin_C_A1582_v1.md#division-in-the-two-rings).
Here the assembly is in \(V_0\) itself, so no section to a larger ring is needed.
It follows by elimination with minimal projection weights that
\[
                 s(a)=0\quad\text{or}\quad s(a)\ge\delta             \tag{5}
\]
for **every** scalar expression in the whole group.

Retain the word equalities of \(Q\) and the bits \(\rho(a)\le e\) on valid kernel expressions, with the invalid symbol as in C1587.
These determine the kernel ring \(A_0\) on the specified terms, since the comparisons detect precisely zero in \(A_0\).
They determine \(V_0\) as a ring with all operations by the crossed product identification in C1587, using the uniqueness proved above on the block stabilizers in place of hierarchy uniqueness.
In particular for each fixed ordinary scalar expression \(a\), the bit
\[
                              \rho(a)<\delta/2                       \tag{6}
\]
is determined by these retained coordinates, since in (5) it detects exactly the zero alternative.
Both possible values of (6) are closed conditions on the full table.
Their projections to retained coordinates are disjoint compact sets, hence separated by finitely many retained coordinates.
Thus (6) is given by a finite rule with those inputs.
For any rational \(\zeta>0\), whenever this bit is true one also has
\[
                                  \rho(a)<\zeta                      \tag{7}
\]
in the first space.

### Allowing an additional error

Take a second space by adjoining one number \(h\) in the ordered rational vector space, with
\[
          e\le h,\quad nh<1\quad(n=1,2,\ldots),\qquad
       \rho(a)\le h\quad\text{or}\quad\rho(a)\ge\delta/2             \tag{8}
\]
on **all** ordinary scalar expressions.
Again use signs of rational linear combinations.
Repeat the [quotient construction of C1587](Yin_C_A1587_v1.md#removing-linear-errors) with the convex subspace \(P_h\) generated by \(h\).
This time the quotient of \(V\) by elements of rank in \(P_h\) is exactly \(V_0\), by (5) and (8).
In particular all the indicated division rings and their matrix coordinates are already available with the ordered quotient rank.
That rank is faithful and the kernel images have the \(\delta\) gap.
Every inversion in an allowed calculation in a division ring has both defects zero in this quotient.
The center of a calculation to which we apply [C1586, consequence 1](Yin_C_A1586_v1.md#consequences) is nonzero as well.
Hence [the logarithmic argument of C1587](Yin_C_A1587_v1.md#the-logarithmic-estimate) works with \(P_h\), by the same circle inequalities, with no hierarchy needed.
In particular it gives a bound of the form
\[
       k(X)+k(X^\dagger)\le
                      M\left(t+\sum_T k(T^\dagger)+h\right).          \tag{9}
\]
Here \(t=1/u\) and \(k(Y)=J^+_u(Y)/u\) at actual instances.

In this quotient the ordered rank has the formula [C1587 (9)](Yin_C_A1587_v1.md#division-rings-and-exact-ranks-after-removing-the-errors).
The same retained coordinates as in the first space identify the rings \(V_0\), hence give the same projection expressions and integers in that formula on each fiber.
The identification does not depend on \(h\).
As in [the selection proof of C1587](Yin_C_A1587_v1.md#selection-and-uniform-constants), compactness gives finite rules for rank with error \(Mh\) and, when \(\delta>1/2\), the formulas for entries and inverse defects with that error.
The rank formula uses an integer in the latter case.
Take a common \(M\) and one finite list \(\mathcal T\) for (9).
All assertions follow from finitely many conditions by that same compactness argument, so a finite truth table search terminates.
Let \(\mathcal E\) be the finite list of ordinary scalar expressions needed in the last alternative of (8) for these conclusions.
Choose a rational \(b>0\) less than \(\delta/2\) and small enough that \(h\le b\) suffices for all finitely many bounds \(nh<1\) used.

### One row on the whole group

Return to the first space for the finitely many expressions in \(\mathcal E\).
The finite rules for (6) and their implications (7) for \(\zeta=b\) follow from a finite subsystem of its requirements.
Indeed any sequence of failures satisfying longer initial lists would give a failing complete table by diagonal compactness.
Find rules and a subsystem together by enumeration and finite truth tables.
Combine these requirements with those from the first space used in the search for (9) and the formulas.
As in C1587, all required conditions \(ne<1\) hold if \(e\le b_0\) for a computable positive rational \(b_0\le b\).
The other extra requirements on actual inputs and the retained rank bits translate by the graph construction there to the rank tests on \(\mathcal R\), using validity tests on kernel words.
At \(e>b_0\) use the zero formulas, including the zero row for the extra pair, increasing \(C\) for the trivial rank and mass bounds as in C1587.

Suppose \(e\le b_0\).
Use the finite rules to select the sublist \(\mathcal E_0\) on which (6) holds, and form the ordinary scalar expression
\[
                            Z=\sum_{a\in\mathcal E_0}a^*a .
\]
An empty sum is zero.
The kernel of \(Z\) is the common kernel of the entries by positive definiteness on affiliated columns, or by the equality of supports for a column and its Gram matrix.
Consequently
\[
             \max_{a\in\mathcal E_0}r(a)\ \le\ r(Z)\
                            \le\sum_{a\in\mathcal E_0} r(a),
\]
with maximum zero for the empty list.
Use [the graph equations of C1582](Yin_C_A1582_v1.md#replacing-the-terms-by-word-matrices) now on the whole group for \(Z\).
With a single output selector this gives the pair in the statement with \(q=r(Z)\).
No relative inverses are needed in its entries.

At an actual instance put \(h=\max(\{e\}\cup\{r(a):a\in\mathcal E_0\})\).
This gives \(h\le b\) by (7), and all the needed alternatives from (8) hold by the correct selection in (6).
Thus the finite conditions of the second space hold for every \(u>0\).
Its rules need no value of \(h\).
Since \(h\le e+q\), the rank and formula conclusions follow, and multiplication of (9) by \(u\) gives (2).
Trimming is the [rearrangement identity of C1587](Yin_C_A1587_v1.md#deducing-the-two-variants).

For (3) take \(\zeta=\xi/(1+|\mathcal E|)\) in (7).
Use the already determined selection for (6) and again extract finitely many requirements in the first space.
These add only kernel rank tests to \(\mathcal R\) and possibly lower the positive threshold on \(e\).
This is effective by the same search.
The sum bound for \(r(Z)\) proves (3).

Finally take \(\delta=1/(2d)\) and \(e=2\alpha\) for (4).
Choose rational \(\xi>0\) with \(C\xi<\eta/3\), obtain (3), and include all ranks in the rank formulas in the enlarged list.
Let \(B\) bound the sum of absolute coefficients of every rank formula.
Choose \(\alpha>0\) rational with \(2\alpha\le\varepsilon_\xi\) and \((2C+B)\alpha<\eta/3\).
A tested rank difference below \(1/(2d)\) is then at most \(2\alpha\), since it lies within \(2\alpha\) of the grid.
This gives (1).
The selected formula is within \(B\alpha\) of the grid, so (2) and (3) imply (4).
All lists use ordinary word matrices with integer polynomial coefficients in the parameters and their conjugates.

## Current assessment

[Selected decision](#decision-reviewed-fixed-logarithmic-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:40 |
| status | open |
| reason | The selection with a second error and the uniformity of the logarithmic list over all accuracies await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed logarithmic tests, a single additional rank increment, arbitrary precision using only kernel ranks and the grid version. |
| argument | [Argument](#argument) | Character substitution for uniqueness, two compact spaces, ordered quotients and effectiveness of the auxiliary row and rank refinements. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Tables, rank quotient, division at standard parts, logarithmic transfer after quotient, selection, graph tests and trimming. |
| dependency | [C1581](Yin_C_A1581_v1.md#uniqueness-without-leading-data) | Equal ranks identify generated division rings by bordered matrices. |
| dependency | [Hughes freeness](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Definition for a crossed product over a division ring. |
| dependency | [Hughes uniqueness](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 of JZLA20 on locally indicable groups. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Assembly by adjoint stable matrix coordinates and graph rank of a scalar expression. |
| dependency | [C1586](Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) | Subring implication from ordered degree calculations independent of a hierarchy of tree actions. |

### Decision reviewed-fixed-logarithmic-tests

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:44 |
| status | proved |
| reason | I accept the proof. The first table space determines which expressions have zero real rank from the kernel data and the second yields one finite estimate. Refining only the first comparisons makes the error arbitrarily small without changing the logarithmic tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed logarithmic tests, a single additional rank increment, arbitrary precision using only kernel ranks and the grid version. |
| argument | [Argument](#argument) | Character substitution for uniqueness, two compact spaces, ordered quotients and effectiveness of the auxiliary row and rank refinements. |
| dependency | [C1587](Yin_C_A1587_v1.md#decision-reviewed-linear-loss) | Tables, rank quotient, division at standard parts, logarithmic transfer after quotient, selection, graph tests and trimming. |
| dependency | [C1581](Yin_C_A1581_v1.md#uniqueness-without-leading-data) | Equal ranks identify generated division rings by bordered matrices. |
| dependency | [Hughes freeness](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Definition for a crossed product over a division ring. |
| dependency | [Hughes uniqueness](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 of JZLA20 on locally indicable groups. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Assembly by adjoint stable matrix coordinates and graph rank of a scalar expression. |
| dependency | [C1586](Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) | Subring implication from ordered degree calculations independent of a hierarchy of tree actions. |
| review | [R1548](../audits/reviews/Yin_R_A1548_v1.md#finding) | Independent inspection of both compact spaces, uniqueness, uniformity in accuracy, the single auxiliary pair and the grid assertion. |
