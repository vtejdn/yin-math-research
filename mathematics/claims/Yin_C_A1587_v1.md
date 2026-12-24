---
author: Yin
---

# Linear loss for small rank errors and estimates at every logarithmic depth

A small rank difference on a kernel test can be treated as zero at a linear cost in the conclusion.
This gives a quantitative rank formula and bounds for both logarithmic tails on the remaining mass.
In the exact case the comparison uses only integrals truncated at the same depth, with a single constant for all depths.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the circle estimate of C1585](Yin_C_A1585_v1.md#statement) with [the two evaluations of C1586](Yin_C_A1586_v1.md#statement).
It strengthens [C1583](Yin_C_A1583_v1.md#statement) and differs in quotient scope from [the approximation in C1475](Yin_C_A1475_v1.md#statement).

## Statement

### A finite list for all errors and depths

Use the [finite data of C1582](Yin_C_A1582_v1.md#finite-data).
In particular fix an expression \(X\) for a finite rectangular matrix, allowing arithmetic, adjoints and entries of matrix relative inverses, and a compact family \(\mathcal K\) of marked groups in [the class \(\mathcal H\)](Yin_C_A1580_v1.md#a-class-of-groups).
Fix a rational \(0<\delta\le1\).
Use the regular ranks \(r\) with sum traces and the [clipped integrals \(J^\pm_u\)](Yin_C_A1585_v1.md#two-evaluations-of-an-expression), omitting zero.

There are a neighborhood \(\mathcal V\) of \(\mathcal K\) given by finitely many word patterns, a finite list \(\mathcal T\) of word matrices with designated pairs \((D,B)\) obtained by adjoining rows to \(D\), a finite rule and an integer \(C\ge1\) as follows.
Take any discrete group \(G\), any \(N\lhd G\), a marking and arbitrary complex parameter values.
Require that the marked subgroup \(Q\) in \(G/N\) be locally indicable and belong to \(\mathcal V\).
Use exactly the tests with every displayed word in \(N\), calculating their ranks and integrals over \(N\).
Use a pair when both matrices are used.

Suppose \(e\ge0\) and on the used designated pairs
\[
                        r(B)-r(D)\in[0,e]\cup[\delta,\infty).         \tag{1}
\]
The rule selects an integer linear combination \(f\) of used ranks and the constant one.
It uses only word equalities in \(Q\) and comparisons of used rank differences to \(e\), together with a comparison of \(e\) to a fixed positive rational number.
Then
\[
 \boxed{\begin{split}
     |r(X)-f|&\le C e,\\
     J^+_u(X)+J^-_u(X)&\le
        C\left(1+\sum_{T\ {\rm used}} J^-_u(T)+ue\right)
                                   \qquad(0<u<\infty).
 \end{split}}                                                       \tag{2}
\]
Thus one can always use for \(e\) the largest difference strictly below \(\delta\) on the used designated pairs, or zero when there is none.
No estimate on ranks of unused matrices or of the target is assumed.

For \(\delta>1/2\) one can take \(f\) integer valued, independent of the numerical ranks after the comparisons.
The rule then also chooses formulas for the entries of a matrix \(Y\) using only the original letters, parameters and their conjugates, integers, arithmetic, adjoints and scalar relative inverses such that
\[
          r(X-Y)\le Ce,\qquad 1-r(a)\le Ce
                        \quad\text{for each input }a\text{ to inversion in }Y.
                                                                    \tag{3}
\]
In particular at \(e=0\) only inversions of units are needed, even for singular matrices \(X\).

All data are computable given an enumeration of forbidden patterns for \(\mathcal K\) and the stated promise about that family.
This applies in particular to [the series and products of C1584](Yin_C_A1584_v1.md#decision-reviewed-residual-series).

### Trimming and a rank grid

Write \(\mu\) for the trace law of \(|X|\) on \((0,\infty)\), and let \(g^*(s)\), \(0<s<r(X)\), be the decreasing rearrangement of \(g(x)=|\log x|\) for this measure, counting mass with multiplicity.
Then
\[
          \int_{\min(Ce,r(X))}^{r(X)}g^*(s)\,ds
                       \le C\left(1+\sum_{T\ {\rm used}}L_-(T)\right).
                                                                    \tag{4}
\]
Thus the discarded mass in the full integral bound depends linearly on the rank error and is zero for exact gaps.

For each positive integer \(d\) there is a choice of the same kind of finite data such that whenever
\[
                 \operatorname{dist}(r(T),d^{-1}\mathbb Z)\le\eta
                                           \quad(T\ {\rm used})
\]
with any \(\eta\ge0\), we have
\[
                 \operatorname{dist}(r(X),d^{-1}\mathbb Z)\le C\eta . \tag{5}
\]
The integral estimates of (2) and (4) hold with \(e\) replaced by \(\eta\) and this common enlarged constant.
There is no dependence of the tests or the constant on the accuracy.

## Argument

### Ranks and upper integrals in one ordered space

Use [conditions 1 through 4 of C1582](Yin_C_A1582_v1.md#tables-retaining-exact-comparisons), with only ordinary expressions and no auxiliary first coefficient symbols.
Write \(V\) for the ring of expressions modulo the imposed equality and \(A\) for its subring of kernel expressions.
Each nontrivial tuple subgroup of \(Q\) has a surjection to an ordered abelian group \(\Gamma\) generated by the tuple degrees.
The table imposes the finite compression inequalities and the lower rank comparisons for sums of terms at distinct labels or degrees.
In the same ordered rational vector space as the matrix ranks \(\rho\) and \(1>0\), record
\[
                 e\ge0,\qquad t>0,\qquad k(Z)\ge0
\]
for every matrix \(Z\) of ordinary expressions.
The coordinates are signs of all rational linear combinations as in C1582.
The intended values at a group are \(t=1/u,\ k(Z)=J^+_u(Z)/u\).

Require the following inequalities.

* Impose \(k(Z)\le\rho(Z)\), invariance under adjoint, and
  \(|k(Y)-k(Z)|\le\rho(Y-Z)\) in equal sizes.
  Impose the arithmetic bounds of [C1585](Yin_C_A1585_v1.md#elementary-estimates) for sums and products after replacing the trace of the scalar identity on the right by \(t\), and \(J^+_u\) by \(k\).
  Set the costs of group letters, coordinate matrices, the identity and the zero matrix to zero.
* For every scalar kernel expression \(a\), impose
  \[
                          k(a)\le k(T^\dagger)                       \tag{6}
  \]
  with the kernel word matrix \(T=B_x\) constructed from that expression in [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
  Indeed its second upper tail comparison at \(\exp(s)\) bounds the tail by the positive lower tail at \(\exp(-s)\) for \(s>0\).
  Integrating through \(u\) proves (6).
  The word presentations expand only kernel words used in the expression.
* For each nontrivial tuple, use any projection \(p=b b^\dagger\) with \(b\in A\).
  Take any calculation as in [C1585](Yin_C_A1585_v1.md#two-evaluations-of-an-expression), with degrees in the corresponding \(\Gamma\), shifts to strictly lower degrees, and leaves
  \[
                          p a w p,\qquad a\in A,
  \]
  where \(w\) is a tuple word giving the degree of the leaf.
  Compute step 4 by relative inverses in \(V\).
  With the notation of C1585 put \(d_p(x)=\rho(p)-\rho(x)\) for the nodes in this corner and \(D_p=\sum_{I_b}d_p(a)+\sum_{I_c}d_p(c)\).
  Impose
  \[
  \begin{split}
           d_p(y)&\le C' D_p,\\
           k(y^\dagger)&\le C'\left(t+
              \sum_{\rm leaves} k(p a w p)
                         +\sum_{c\in I_c} k(c^\dagger)+D_p\right),    \tag{7}
  \end{split}
  \]
  with the computable integer \(C'\) of that claim.
  Use integer combinations of the tuple degrees as representatives for all the degrees, checking equality and strict order by their sign coordinates.

These requirements are enumerable by finite conditions, including all validity tests on kernel words.
Every actual instance with locally indicable \(Q\) satisfies them, using the choices of epimorphisms onto the integers in [the realization of C1582](Yin_C_A1582_v1.md#filling-a-table-from-a-group).
Indeed the leaves in (7) are homogeneous in the corner of the preimage group for the tuple.
Its circle action fixes \(p\).
Relative inverses on that corner are the same in the larger ring, by the four equations and uniqueness.
The trace is restricted without renormalization and \(\rho(p)\le1\).
Thus C1585 applies with \(D_p\), dividing its logarithmic inequality by \(u\) and dropping the final nonnegative defect term on the left.
If \(p=0\) the inequalities are immediate.

Finally impose the following additional conditions separately,
\[
   Q\in\mathcal K,\qquad n e<1\quad(n=1,2,\ldots),\qquad
             \rho(a)\le e\ \text{or}\ \rho(a)\ge\delta
                            \quad (a\in A\text{ scalar}).            \tag{8}
\]
As in C1582, the entire space satisfying all requirements is compact by finite coordinates.
We call its elements allowed tables.
An actual instance will only need a finite subset of (8).

### Removing linear errors

For an allowed table let \(P_e\) be the convex subspace of the ordered space consisting of values bounded in absolute value by some positive integer times \(e\).
Write bars for the ordered quotient by \(P_e\).
In particular \(\bar 1>0\).
Pass from \(V\) to \(\bar V\) by quotienting out the elements with \(\bar\rho=0\).
This is a two-sided star ideal by the rank inequalities.
The matrix rank \(\bar\rho\) is well defined and faithful on the quotient by the entrywise argument of C1582, and \(\bar k\) is well defined by the difference bound.
All matrix relative inverse equations pass to the quotient.
The involution stays positive definite by the rank bound on sums of squares in condition 3 of C1582.
The quotient map thus respects relative inverses and gives the ordinary and kernel expression rings \(\bar V,\bar A\) there.
All inequalities, including the compression, separation and calculation inequalities, descend to the quotient.
For (7) every projection of \(\bar A\) has a lift \(bb^\dagger\) in \(A\), taking for \(b\) any kernel representative of the projection.
Thus every indicated calculation in the quotient has such a lift, including calculations that use actual inverses there.

By (8), every nonzero scalar of \(\bar A\) has \(\bar\rho\ge\delta\).
Here and below identify rationals in the ordered quotient using \(\bar 1\).
The comparisons \(\rho(a)\le e\) on kernel expressions therefore detect exactly their vanishing in \(\bar A\).
Indeed \(\rho(a)\ge\delta\) is incompatible with \(\rho(a)\in P_e\).

### Division rings and exact ranks after removing the errors

Use the real standard part \(s=\operatorname{st}\bar\rho\) of the bounded matrix ranks, and form \(V_0\) by quotienting \(\bar V\) by elements of \(s\)-rank zero.
We spell out the inputs to [the two ranks argument of C1582](Yin_C_A1582_v1.md#the-two-ranks-of-an-allowed-table).
The faithful ordered rank implies stable finiteness of \(\bar V\) and its nonzero corners.
The gap gives a semisimple Artinian \(\bar A\) by the bound on lengths of projection chains.
The separation at distinct labels embeds \(B=\bar A*Q\) in both \(\bar V\) and \(V_0\).
For each orbit of simple blocks of \(\bar A\) use a minimal projection \(p\) of one block and let \(L\) stabilize that block.
On its corner \(pBp=F*L\) where \(F=p\bar A p\).
Each homogeneous unit is \(p a w p\) with \(a\in\bar A\) and a word \(w\) of its label.
Given a tuple generating a subgroup containing that label, one may take \(w\) a tuple word by changing the kernel coefficient.
The orbit summand is a full matrix ring over this corner by [C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit).

For this corner the [box argument and rank comparison of C1582](Yin_C_A1582_v1.md#division-in-the-two-rings) use only its conditions 1 through 4 at this stage.
Indeed the compression bound for \(s/s(p)\) after passing to corner lifts has boundary error divided by \(s(p)>0\).
The two orders of compression give cyclic natural extension on each nontrivial finitely generated subgroup.
The division closure \(D\) in \(p V_0 p\) is therefore a division ring, with rank maximal on each subgroup by [C814](Yin_C_A0814_v1.md#statement).
Separation at distinct degrees gives left independence of homogeneous units at distinct tuple degrees over the division ring generated by the degree kernel.
For this use relative inverses of lifts to represent its coefficients, as in C1582.

Now replace the partial leading data of C1582 by (7).
In \(p\bar Vp\) any successful calculation with final center a unit has \(\bar D_p=0\), since all inputs to inversions on both sides are units.
Here \(\bar D_p\) denotes the image of the sum of defects.
Thus the first inequality of (7) gives zero defect for the final boundary, making it a unit by faithfulness on the two support complements.
Since \(L\in\mathcal H\) by subgroup closure, [C1586, consequence 2](Yin_C_A1586_v1.md#consequences) extends the map on \(F*L\) to an embedding of \(D\) in \(p\bar Vp\).
It is a section by agreement on the generating ring.

Reassemble the orbit matrices over these division rings.
Exactly as in C1582 the resulting semisimple star ring contains the generators, is closed under matrix relative inverses and equals \(\bar V\).
In particular
\[
                        \bar\rho(X)=\sum_j n_j\bar\rho(p_j),         \tag{9}
\]
with \(n_j\) nonnegative integer division ranks and \(p_j\) chosen from the kernel expressions as above, one per orbit.
The identity uses the ordered rank, without taking standard parts.

### The logarithmic estimate

In the ordered quotient let \(P\) consist of all quantities bounded in absolute value by some positive integer times
\[
                        \bar t+\sum_T\bar k(T^\dagger)
\]
for some finite list of valid kernel word matrices, allowed to depend on the quantity.
This is a convex subspace.
The elements \(x\) of \(\bar V\) with \(\bar k(x)\in P\) form a subring by the arithmetic bounds, containing \(\bar A\) by (6) and all group letters.
Thus it contains \(B\).
Its intersection with \(D\) in each of the embedded corners contains \(F*L\).

For every calculation in this division ring with nonzero final center and boundary, the sum of defects in (7) vanishes in the ordered quotient.
If the inverses of the inputs on both sides and the inverse of the final center belong to the subring then (7) puts the inverse of the boundary there too, since the leaves lie in \(B\).
Use [C1586, consequence 1](Yin_C_A1586_v1.md#consequences).
It follows that the entire division ring lies in the subring.
Matrix units in \(B\) now give all of \(\bar V\), and matrix assembly with coordinate matrices gives \(\bar k(X),\bar k(X^\dagger)\in P\).
Returning to the original ordered space thus gives
\[
         k(X)+k(X^\dagger)\le
               M\left(t+\sum_T k(T^\dagger)+e\right)               \tag{10}
\]
for a finite valid list and an integer \(M\), both so far allowed to depend on the table.
Indeed an inequality modulo \(P_e\) loses at most some integer times \(e\).

### Selection and uniform constants

Retain the word equalities in \(Q\) and for each valid scalar kernel expression the bit recording \(\rho(a)\le e\), using a third symbol for invalid words.
Two allowed tables with identical retained data have identical equality relations on their kernel expressions after the quotient, by applying the bit to differences.
As in [the identification in C1582](Yin_C_A1582_v1.md#finite-selection-using-the-kernel-alone), identify the coefficient rings and crossed products by these data.
Indeed word choices, conjugations and twist factors agree under the identification.
The uniqueness in [C1581](Yin_C_A1581_v1.md#extending-an-evaluation) identifies the division rings over the corresponding corners by subgroup maximality.
Their assembly identifies the rings \(\bar V\), including the involution since the corner embeddings and all rational operations respect adjoints.
Thus it preserves all relative inverse expressions.
The same projections and integers in (9) work on this entire fiber of retained data, giving
\[
          \left|\rho(X)-\sum_j n_j\rho(p_j)\right|\le M e           \tag{11}
\]
for some \(M\) at each table.

If \(\delta>1/2\), the two summands of any proper nonzero projection splitting the identity in \(\bar A\) would have total rank at least \(2\delta>1\).
Thus the support of any nonzero element of \(\bar A\) is the identity on both sides and there is a single division block also for \(\bar V\).
Use the integer division rank in (11).
As in [C1583](Yin_C_A1583_v1.md#removing-relative-inverses-outside-the-kernel), the division subring generated by the original data and their adjoints is closed under matrix relative inverses by matrix regularity and uniqueness.
Fixed expressions in the original data using ordinary scalar inversions therefore suffice for the entries of \(X\) in \(\bar V\).
Write relative inverses at these places before passing to the quotient.
By the same identification, they give (3) with some \(M\) at each table in the fiber.

All these bounds with specified \(M\), formulas and tests are finite conditions.
For (10) the conditions include validity of each word in its finite list.
Use compactness to take a finite subcover by instances of (10), then the union of their lists and the maximum constant.
For (11) and (3), first fix a fiber and the indicated formulas.
The bounds on the fiber hold with a common \(M\) by compactness, since each bound is open for fixed \(M\) and increasing \(M\) preserves it.
Their validity, including validity of the formulas' kernel expressions, holds on an entire neighborhood specified by finitely many retained coordinates.
Otherwise a sequence of failures agreeing on longer initial segments would give an allowed failure on the fiber by diagonal selection.
Take a finite cover by such neighborhoods and a common enlarged \(M\).
The resulting assertions and implications already hold on assignments satisfying a finite list of the requirements, by the same compactness argument.

Extract the finitely many marked exclusions in (8) as a neighborhood \(\mathcal V\).
Choose a positive rational \(\varepsilon_0<\delta\) so small that \(e\le\varepsilon_0\) implies every one of the finitely many strict bounds \(ne<1\) needed.
Convert each kernel expression \(a\) needed for (8), selection or rank formulas into a pair of word matrices \(D,B\) with \(r(a)=r(B)-r(D)\) by [the graph construction of C1582](Yin_C_A1582_v1.md#replacing-the-terms-by-word-matrices).
The original kernel word tests are recorded separately and ensure use of both matrices whenever the expression is valid.
Designate the pairs needed for the rank alternative in (8).
Use the union of all tests, including the matrices for (10).
For \(e\le\varepsilon_0\) at an actual instance satisfying (1), the required finite conditions now hold, for every \(u>0\).
Use the first matching neighborhood of retained data.
Its choice is independent of \(u\), since the retained data do not involve \(t,k\).
Substituting the actual values and multiplying (10) by \(u\) proves (2).
For \(e>\varepsilon_0\) take the zero formula and zero matrix in (3).
Increasing \(C\) to at least the sum of the dimensions of \(X\) divided by \(\varepsilon_0\) suffices by the rank and total mass bounds.

When the marked exclusions are enumerable, dovetail the enumeration of requirements with all candidate finite covers, constants, formulas and lists.
For each finite stage test by truth tables the cover and the implications on all finite coordinates involved, including the tests of validity.
The existence argument proves termination.
Even if there are no allowed tables, a finite inconsistency is detected in this way, allowing an empty cover.
The operations to construct the final lists and constants from a successful search are effective.

### Deducing the two variants

The integral of \(\min(u,g)\) is the sum of the two clipped integrals.
For a nonnegative function with decreasing rearrangement \(g^*\) on a finite mass interval of length \(r\), the supremum of
\[
                  \int_0^r\min(u,g^*)\,ds-\ell u
                                    \qquad(u>0)
\]
is \(\int_{\min(\ell,r)}^r g^*\,ds\) for \(\ell\ge0\).
The upper bound follows by estimating the first \(\ell\) units of mass by \(u\) per unit, or using all the mass when \(\ell\ge r\).
For \(0<\ell<r\) take a threshold separating the two parts, allowing a split atom.
If the threshold is zero take \(u\downarrow0\).
At \(\ell=0\) take \(u\to\infty\), and at \(\ell\ge r\) take \(u\downarrow0\).
Apply this identity with \(\ell=Ce\) to (2) to get (4).

Finally choose \(\delta=1/(2d)\) and \(e=2\eta\).
Every tested difference is within \(2\eta\) of the grid and thus satisfies (1), since below \(1/(2d)\) the nearest grid point is zero.
The finitely many integer linear combinations in the rule are within a fixed computable multiple of \(\eta\) of the grid by the sum of absolute coefficients.
This proves (5) and the two integral assertions after increasing \(C\).

## Current assessment

[Selected decision](#decision-reviewed-linear-loss)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:33 |
| status | open |
| reason | The linear losses in both comparisons and the effective uniformity await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests, rank and logarithmic errors (2), approximate scalar formulas (3), trimming (4), linear approximation to the grid (5) and effectiveness. |
| argument | [Argument](#argument) | An ordered quotient for rank errors, both circle inequalities in every corner, transfer of costs, compact selection, extraction and rearrangement. |
| dependency | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Both circle estimates in corners including singular inversions, the arithmetic and rank change inequalities and the uniform constants. |
| dependency | [C1586](Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) | Extension by the unit implications in the ordered quotient and calculation of the subring with bounded costs. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Tables, realization, two rank argument through the division ring at standard parts, matrix assembly, identification, finite extraction and graph tests. |
| dependency | [C1583](Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) | Rational formulas in a single division block. |
| dependency | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Class of marked groups and subgroup closure. |
| dependency | [C1581](Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) | Uniqueness over the crossed product for fixed kernel and quotient data. |
| dependency | [C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) | Corner lifts of homogeneous units and the orbit matrix units. |
| dependency | [C814](Yin_C_A0814_v1.md#statement) | Integrality and maximality from the cyclic rank identities. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Comparison of the upper tail of a kernel expression to the positive lower tail of a word matrix. |
| dependency | [C1584](Yin_C_A1584_v1.md#decision-reviewed-residual-series) | Effective marked families in the examples. |

### Decision reviewed-linear-loss

| Field | Value |
| --- | --- |
| date | 2026-12-24T05:37 |
| status | proved |
| reason | I accept the proof. Removing the convex subspace generated by the error preserves every needed rank and cost comparison, and compact selection makes the linear bounds and formulas uniform in error and depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite tests, rank and logarithmic errors (2), approximate scalar formulas (3), trimming (4), linear approximation to the grid (5) and effectiveness. |
| argument | [Argument](#argument) | An ordered quotient for rank errors, both circle inequalities in every corner, transfer of costs, compact selection, extraction and rearrangement. |
| dependency | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Both circle estimates in corners including singular inversions, the arithmetic and rank change inequalities and the uniform constants. |
| dependency | [C1586](Yin_C_A1586_v1.md#decision-reviewed-downward-shifts) | Extension by the unit implications in the ordered quotient and calculation of the subring with bounded costs. |
| dependency | [C1582](Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) | Tables, realization, two rank argument through the division ring at standard parts, matrix assembly, identification, finite extraction and graph tests. |
| dependency | [C1583](Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) | Rational formulas in a single division block. |
| dependency | [C1580](Yin_C_A1580_v1.md#decision-reviewed-tree-evaluations) | Class of marked groups and subgroup closure. |
| dependency | [C1581](Yin_C_A1581_v1.md#decision-reviewed-partial-leading-data) | Uniqueness over the crossed product for fixed kernel and quotient data. |
| dependency | [C1436](Yin_C_A1436_v1.md#matrix-units-on-an-orbit) | Corner lifts of homogeneous units and the orbit matrix units. |
| dependency | [C814](Yin_C_A0814_v1.md#statement) | Integrality and maximality from the cyclic rank identities. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Comparison of the upper tail of a kernel expression to the positive lower tail of a word matrix. |
| dependency | [C1584](Yin_C_A1584_v1.md#decision-reviewed-residual-series) | Effective marked families in the examples. |
| review | [R1547](../audits/reviews/Yin_R_A1547_v1.md#finding) | Independent inspection of (2) through (5), both quotients, rank and cost transfer, effectiveness and the cited interfaces. |
