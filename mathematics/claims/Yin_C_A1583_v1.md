---
author: Yin
---

# All positive singular values and rational formulas from a finite list in the kernel

We give a computable logarithmic comparison on a neighborhood of a compact family of marked quotients built by tree actions.
Only certain positive rank differences in a finite list of kernel tests must stay away from zero.
There is no uniform bound required on the size of the quotient words in a different generating system.
We also convert given relative inverse expressions to rational formulas with all remaining relative inversions confined to the kernel.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the exact tables of C1582](Yin_C_A1582_v1.md#tables-retaining-exact-comparisons) with [the finite calculations of C1440](Yin_C_A1440_v1.md#a-finite-calculation-for-a-corner-unit).

## Statement

### Two logarithmic tails

Use all the conventions and inputs of [C1582](Yin_C_A1582_v1.md#finite-data).
In particular \(\mathcal K\) is a compact set of marked groups in [the class \(\mathcal H\)](Yin_C_A1580_v1.md#a-class-of-groups), \(Q\) is the marked subgroup of the quotient \(G/N\) and must be locally indicable, and \(X\) may use actual matrix relative inverses.
Take \(0<\delta\le1\) rational.
Use
\[
             L_\pm(Y)=\int_{(0,\infty)}\max(0,\pm\log t)\,d\mu_{|Y|}(t)
\]
with sums of group traces on matrix diagonals.
For bounded \(Y\) put \(\mathcal P(Y)=L_+(Y)-L_-(Y)\).

One can choose the neighborhood \(\mathcal V\), list \(\mathcal T\), pairs and rank rule of C1582 together with a positive integer \(C\) so that, under the same tests
\[
                  r(B)-r(D)\in\{0\}\cup[\delta,\infty)
                                   \quad\text{for used pairs},       \tag{1}
\]
one has
\[
 \boxed{\quad L_+(X)+L_-(X)
      \le C\left(1+\sum_{T\in\mathcal T\ {\rm used}} L_-(T)\right).
          \quad}                                                     \tag{2}
\]
Only word matrices with all their specified words in \(N\) are used.
Both sides permit infinite values.
All singular value integrals omit zero.
The bound covers every positive singular value even when the target rank is not prescribed.

### Removing relative inverses outside the kernel

Under the same tests the entries of \(X\) are given by one of a finite list of formulas using only group words, the parameters and their conjugates, integers, arithmetic, inversion of affiliated units and finitely many kernel expressions.
Here a kernel expression may use relative inverses on the kernel words and parameters.
The formula can be selected by finite word comparisons in \(Q\) and equality tests between used kernel ranks.
If \(\delta>1/2\) no kernel expressions are needed in these formulas.
In particular then \(r(X)\) is integral and all entries lie in the division closure of \(kG\) in \(U_G\) for any conjugation-stable subfield \(k\subseteq\mathbb C\) containing the parameters.
For arbitrary \(\delta\) the same membership conclusion holds if the kernel expressions used belong to that division closure.

All these data are computable given a computable enumeration of the forbidden patterns for \(\mathcal K\) and the promise on the class.
No complexity estimate for that computation is asserted.

### Fixed sizes and coefficient sums

Suppose such compact families and forbidden pattern enumerations are given uniformly in the number of letters.
Fix positive integers \(n,m,d\).
There are a computable \(F\ge1\) and a computable neighborhood on \(m\) letters as above with the following property.
Use an integral matrix of dimensions at most \(n\) and total absolute coefficient sum at most \(m\), marked by its signed summands with repetition and padding by identities to length \(m\).
Let \(Q\) be locally indicable and in this neighborhood.
Suppose the integral matrices over \(N\) of dimensions and total absolute coefficient sum at most \(F\), supported on kernel words of length at most \(F\) in the marked letters and their inverses, have ranks in \(d^{-1}\mathbb Z\) and \(\mathcal P\ge-D_0\), \(D_0\ge0\).
Then the original matrix has rank in \(d^{-1}\mathbb Z\) and
\[
                       \mathcal P\ge -F(1+D_0+F\log F).              \tag{3}
\]
This applies in particular within the torsion-free question of A0006.
The hypotheses on ranks and logarithms concern only the specified finite set in the kernel.

## Argument

### Rational formulas on the exact tables

Use \(A,B,W,V\), the rank \(\rho\) and the comparisons of [C1582](Yin_C_A1582_v1.md#division-in-the-two-rings).
On every allowed table \(W\) is the product of matrix rings over the embedded corner division rings.
It is generated as a ring by \(B\) and these division rings.
Every corner inversion on \(p\) can be taken as
\[
                             (y+1-p)^{-1}-(1-p)
\]
by [the reassembly of C1436](Yin_C_A1436_v1.md#reassembling-the-blocks).
Here \(p\) is a kernel expression.
Thus a rational formula of the asserted kind exists on that table.
Adjoints can be moved inside arithmetic and inversion to the initial data.
When \(\delta>1/2\), (4) of C1582 precludes a proper nonzero projection in \(A\), since it and its complement would have ranks summing to more than one.
Then \(A\) is a division ring, since its nonzero elements have both support projections equal to one.
There is just one simple block of size one, and \(W\) is itself a division ring.
It is generated as a division ring by the original ring of words and parameters.
Indeed matrix relative inverses in that division ring belong to the division subring generated there by the original entries and their adjoints, by matrix regularity with positive definite involution as used in C1582.
Thus the asserted formulas need only ordinary inverses, and the rank in the table is integral.

A proposed formula gives finite conditions on coordinates.
Use relative inverses in its syntax, requiring both inverse identities at each indicated unit and equality to the desired entry.
On all tables with the same marked relations and kernel equalities the same formula works, by [the identification of \(W\) in C1582](Yin_C_A1582_v1.md#finite-selection-using-the-kernel-alone).
For \(\delta>1/2\) include the corresponding integer rank as a condition, also constant on this set.
The finite cover and truth table search there give the selection rule by finitely many kernel equalities and quotient word comparisons.
Its finite validity conditions yield the neighborhood and additional tests (1) by the same graph conversion.
In an actual instance these inverse identities give units of the actual affiliated ring.
This proves the formula and membership assertions.

### Calculations for the logarithmic integral

We verify why [the search of C1440](Yin_C_A1440_v1.md#why-there-are-enough-calculations) works here without its original denominator assumption.
First consider a complete allowed table with the actual division rings in \(W\) just described.
We need the following properties in these ordinary expressions.

* Each orbit has matrix coordinates over a division ring generated by a crossed product \(F*L\) in the indicated corner.
* The chosen tuple degrees on each nontrivial finitely generated \(H\le L\) give left independence of distinct degrees over the division ring generated by the kernel of that degree map with coefficients in \(F\).
* Every equality, projection or unit identity used in the ordinary expressions and every finite comparison of degrees is a coordinate test.

These follow from C1582.
In the second property the independence was proved first in \(V_0\) there and persists in \(W\) by the section on the division ring.
These are the only table properties needed for the following existence argument.

For each nonzero corner element take a rational expression of least tree in homogeneous units of \(F*L\).
Shift it and restrict it to the subgroup generated by its formal label set containing the identity, as in [C1431](Yin_C_A1431_v1.md#trees-and-finite-sets-of-labels).
If this subgroup is trivial, one homogeneous term and its inverse suffice, each a kernel expression times a word.
Otherwise use its tuple degrees and [the finite fractions of C1439](Yin_C_A1439_v1.md#fractions-and-formal-identities-on-a-finite-list).
Indeed independence yields the crossed product over a finitely generated ordered free abelian group of degrees, and the box count gives its left fractions.
For each subexpression one records a left fraction and the finite polynomial identities calculating the sum, product or inverse at that node.
Each polynomial is listed by strictly increasing degrees with unit homogeneous terms and kernel-of-degree coefficients as in C1439.
The nonzero denominators, and the numerators for the output and all inverted operands, have first terms.
For each such fraction the inverse of the denominator's first term times the numerator's first term gives its whole leading term.

The finite strict degree comparisons can be preserved by a surjection of the ordered image to \(\mathbb Z\) as in C1439.
In that cyclic direction all the specified leading terms have strictly smaller trees available by [C1431](Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term).
For the output the shifted labels generate the subgroup, and for each inverse input its own tree was already smaller.
Thus applying the same calculation recursively to the whole leading terms terminates.
Use equality tests to identify their new presentations with the specified terms.
The induction proves existence and the search only enumerates finite calculations with these equations, without trying to verify minimal tree choices.

### Evaluating a finite calculation

Take any actual table passing the recorded tests of such a calculation, whether or not its group belongs to \(\mathcal K\).
Here use the tables filled with actual integer directions as in [C1582](Yin_C_A1582_v1.md#filling-a-table-from-a-group).
The support and inverse identities are exact and the chosen kernel words are valid.
The [specialization of C1439](Yin_C_A1439_v1.md#why-the-tests-work-on-actual-instances) therefore gives the whole leading terms for the actual circle action.
For this use of C1439, the extra coefficients in the polynomial equalities only have to be affiliated and the indicated terms units.
Indeed fixed-degree-zero expressions lie in the actual fixed algebra, homogeneous polynomial identities separate by the circle, and a unit first coefficient suffices for formal inversion.
There is no requirement that all the extra inverses have logarithmic bounds.

Use the unnormalized restricted trace on all corners.
Assume the right hand side of (2) finite with the kernel tests collected below.
Every kernel expression and every indicated homogeneous leaf or inverse consisting of such a coefficient times a word has both logarithmic costs bounded by a computable multiple of one plus a sum of kernel \(L_-\)'s by [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
Its graph equations produce word matrices of the required form.
Collect these tests for the elementary calculations, all original leaves at each node, the shift factors and the specified tuple lifts with their inverses.
A unit of actual degree one in the corner can be built from these lifts and inverses, and so is invertible in the logarithmic ring.
Its word length needs no bound.

At each node the child calculations bound both logarithmic costs for the whole leading terms.
Thus the [leading inequality of C1437](Yin_C_A1437_v1.md#a-test-on-a-formal-series) and [C1440 (3)](Yin_C_A1440_v1.md#a-finite-calculation-for-a-corner-unit) give for each inverse input or output \(y\)
\[
              L_+(y^{-1})\le L_+(y)+L_+(P_y)
                              +\sum_{a\in\mathcal I_y}L_+(z_a^{-1}).
\]
Here \(P_y\) is the original Schur pivot, \(\mathcal I_y\) the list consisting of the output of this subexpression and its inverted operands with repetitions, and \(z_a\) their whole leading terms.
Process subexpressions from the inside out.
The pivot uses only the original leaves and arithmetic.
The costs of the values themselves are bounded through sums and products by [C1440](Yin_C_A1440_v1.md#operations-with-bounded-logarithmic-cost).
This bounds both costs with computable constants and no term for a power of the unit of degree one.

### End of the search

On the allowed tables write each entry of \(X\) and of \(X^\dagger\) by sums and products of elementary data and the indicated corner elements with finite calculations.
Use these equalities as tests and allow the empty sum for zero.
The resulting bound on the two upper logarithmic integrals proves (2) since \(L_+(X^\dagger)=L_-(X)\) by polar decomposition.
There is no need to select the successful logarithmic calculation using kernel ranks alone, since the union of the tests and a common bound work for every calculation in a finite cover.

As in [C1582](Yin_C_A1582_v1.md#finite-selection-using-the-kernel-alone), enumerate the forbidden patterns and the finite calculations, stopping once their finite conditions cover every assignment.
Termination follows by compactness from the existence just proved.
The finite conditions from the marked family and (4) of C1582 give the required neighborhood and additional rank tests (1).
Every actual input satisfying these and the neighborhood restriction has the remaining table conditions automatically and therefore meets the tests of at least one calculation.
Include all the kernel matrices collected along these finite calculations, increasing the bound for repetitions.
Intersect the finitely many neighborhoods and take the union of the tests for all assertions, including the original rank formula.
This proves effectiveness and the joint scope.

Finally use the finitely many signed placements of at most \(m\) terms on \(m\) letters and the indicated sizes, with \(\delta=1/d\).
Take the common neighborhood and \(F\) at least all test sizes, total absolute coefficient sums, kernel word lengths and constants \(C\max(1,|\mathcal T|)\).
An integral test then has \(L_+\le F\log F\) by its norm, and hence \(L_-\le D_0+F\log F\) under the assumed lower bound.
This gives (3) and the exact rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-finite-full-integral)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:10 |
| status | open |
| reason | The new rank hypotheses in the logarithmic search and rational formulas await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both logarithmic tails, removal of relative inverses, finite selection and integral estimate (3). |
| argument | [Argument](#argument) | Rational formulas, finite logarithmic calculations and specialization, extraction of tests and the fixed size bounds. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-initial) | Allowed tables, exact division rings, identity over fixed kernel data, compact search and its group realization. |
| dependency | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Class of marked groups used for the compact family. |
| dependency | [C1436](Yin_C_A1436_v1.md#reassembling-the-blocks) | Inversion in a corner using an ordinary unit. |
| dependency | [C1431](Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) | Restricting expressions and finding smaller expressions for the leading terms in a cyclic direction. |
| dependency | [C1439](Yin_C_A1439_v1.md#fractions-and-formal-identities-on-a-finite-list) | Left fractions, whole leading terms, finite identities and actual specialization without the table denominator. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Enumeration of corner calculations, costs without the cyclic lift and the bounds through arithmetic. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Both costs of a kernel expression from ordinary kernel matrices. |
| dependency | [C1437](Yin_C_A1437_v1.md#a-test-on-a-formal-series) | Analytic logarithmic comparison in corners using whole leading terms. |

### Decision reviewed-finite-full-integral

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:15 |
| status | proved |
| reason | I accept the proof of the logarithmic estimates and relative inverse formulas. The exact sections in the tables allow the finite leading term calculations, with no numerical rank hypothesis at the output or global denominator on the kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both logarithmic tails, removal of relative inverses, finite selection and integral estimate (3). |
| argument | [Argument](#argument) | Rational formulas, finite logarithmic calculations and specialization, extraction of tests and the fixed size bounds. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Allowed tables, exact division rings, identity over fixed kernel data, compact search and its group realization. |
| dependency | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Class of marked groups used for the compact family. |
| dependency | [C1436](Yin_C_A1436_v1.md#reassembling-the-blocks) | Inversion in a corner using an ordinary unit. |
| dependency | [C1431](Yin_C_A1431_v1.md#complexity-of-a-homogeneous-term) | Restricting expressions and finding smaller expressions for the leading terms in a cyclic direction. |
| dependency | [C1439](Yin_C_A1439_v1.md#fractions-and-formal-identities-on-a-finite-list) | Left fractions, whole leading terms, finite identities and actual specialization without the table denominator. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Enumeration of corner calculations, costs without the cyclic lift and the bounds through arithmetic. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Both costs of a kernel expression from ordinary kernel matrices. |
| dependency | [C1437](Yin_C_A1437_v1.md#a-test-on-a-formal-series) | Analytic logarithmic comparison in corners using whole leading terms. |
| review | [R1543](../audits/reviews/Yin_R_A1543_v1.md#finding) | Independent inspection of both tails, formula selection, the integral estimates and the cited interfaces. |
